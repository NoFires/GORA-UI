"""Steam Workshop publisher for GORA UI+ standalone compatibility patches.

Reads a compatch directory under `compatches/<slug>`, stages ONLY pure mod
files (`.metadata/metadata.json`, `gui/*.gui`, `thumbnail.png`), creates a
new Workshop item if `.metadata/metadata.json` does not yet carry a numeric id,
and publishes bilingual English + Simplified Chinese descriptions/changelogs via
Victoria 3's local Steamworks C-API.

Default is a dry run; pass `--publish` to create/upload.
"""

from __future__ import annotations

import argparse
import ctypes
import json
import os
import shutil
import sys
import tempfile
import time
from ctypes import (
    POINTER,
    Structure,
    byref,
    c_bool,
    c_char_p,
    c_int32,
    c_uint32,
    c_uint64,
    c_void_p,
)
from pathlib import Path

APP_ID = 529340
UGC_INTERFACE_VERSION = b"STEAMUGC_INTERFACE_VERSION013"
UTILS_INTERFACE_VERSION = b"SteamUtils009"
K_EWORKSHOP_FILE_TYPE_COMMUNITY = 0
K_EREMOTE_STORAGE_VISIBILITY_PUBLIC = 0

MOD_DIR = Path(__file__).resolve().parent.parent
RECIPES_PATH = Path(__file__).resolve().parent / "compatch_recipes.json"
STEAM_DLL = Path(
    r"C:\Program Files (x86)\Steam\steamapps\common\Victoria 3\binaries\steam_api64_o.dll"
)

STATUS = {
    0: "Invalid",
    1: "PreparingConfig",
    2: "PreparingContent",
    3: "UploadingContent",
    4: "UploadingPreviewFile",
    5: "CommittingChanges",
}


class CreateItemResult_t(Structure):
    _fields_ = [
        ("m_eResult", c_int32),
        ("m_nPublishedFileId", c_uint64),
        ("m_bUserNeedsToAcceptWorkshopLegalAgreement", c_bool),
    ]


class SubmitItemUpdateResult_t(Structure):
    _fields_ = [
        ("m_eResult", c_int32),
        ("m_bUserNeedsToAcceptWorkshopLegalAgreement", c_bool),
        ("m_nPublishedFileId", c_uint64),
    ]


class SteamParamStringArray_t(Structure):
    _fields_ = [("m_ppStrings", POINTER(c_char_p)), ("m_nNumStrings", c_int32)]


def load_steam_api():
    if not STEAM_DLL.exists():
        raise FileNotFoundError(f"Steamworks DLL not found: {STEAM_DLL}")
    os.environ["SteamAppId"] = os.environ["SteamGameId"] = str(APP_ID)
    dll = ctypes.CDLL(str(STEAM_DLL))
    sig = {
        "SteamAPI_Init": ([], c_bool),
        "SteamAPI_Shutdown": ([], None),
        "SteamAPI_RunCallbacks": ([], None),
        "SteamAPI_GetHSteamUser": ([], c_int32),
        "SteamAPI_GetHSteamPipe": ([], c_int32),
        "SteamClient": ([], c_void_p),
        "SteamInternal_FindOrCreateUserInterface": ([c_int32, c_char_p], c_void_p),
        "SteamAPI_ISteamClient_GetISteamUtils": ([c_void_p, c_int32, c_char_p], c_void_p),
        "SteamAPI_ISteamUtils_IsAPICallCompleted": ([c_void_p, c_uint64, POINTER(c_bool)], c_bool),
        "SteamAPI_ISteamUtils_GetAPICallResult": ([c_void_p, c_uint64, c_void_p, c_int32, c_int32, POINTER(c_bool)], c_bool),
        "SteamAPI_ISteamUGC_CreateItem": ([c_void_p, c_uint32, c_int32], c_uint64),
        "SteamAPI_ISteamUGC_StartItemUpdate": ([c_void_p, c_uint32, c_uint64], c_uint64),
        "SteamAPI_ISteamUGC_SetItemUpdateLanguage": ([c_void_p, c_uint64, c_char_p], c_bool),
        "SteamAPI_ISteamUGC_SetItemTitle": ([c_void_p, c_uint64, c_char_p], c_bool),
        "SteamAPI_ISteamUGC_SetItemDescription": ([c_void_p, c_uint64, c_char_p], c_bool),
        "SteamAPI_ISteamUGC_SetItemVisibility": ([c_void_p, c_uint64, c_int32], c_bool),
        "SteamAPI_ISteamUGC_SetItemContent": ([c_void_p, c_uint64, c_char_p], c_bool),
        "SteamAPI_ISteamUGC_SetItemPreview": ([c_void_p, c_uint64, c_char_p], c_bool),
        "SteamAPI_ISteamUGC_SetItemTags": ([c_void_p, c_uint64, POINTER(SteamParamStringArray_t)], c_bool),
        "SteamAPI_ISteamUGC_SubmitItemUpdate": ([c_void_p, c_uint64, c_char_p], c_uint64),
        "SteamAPI_ISteamUGC_GetItemUpdateProgress": ([c_void_p, c_uint64, POINTER(c_uint64), POINTER(c_uint64)], c_int32),
    }
    for name, (args, res) in sig.items():
        fn = getattr(dll, name)
        fn.argtypes, fn.restype = args, res
    if not dll.SteamAPI_Init():
        raise RuntimeError("SteamAPI_Init() failed. Is Steam running and logged in?")
    ugc = dll.SteamInternal_FindOrCreateUserInterface(dll.SteamAPI_GetHSteamUser(), UGC_INTERFACE_VERSION)
    utils = dll.SteamAPI_ISteamClient_GetISteamUtils(dll.SteamClient(), dll.SteamAPI_GetHSteamPipe(), UTILS_INTERFACE_VERSION)
    if not ugc or not utils:
        dll.SteamAPI_Shutdown()
        raise RuntimeError("Failed to bind ISteamUGC v013 / ISteamUtils v009")
    return dll, ugc, utils


def create_workshop_item(dll, ugc, utils) -> int:
    call = dll.SteamAPI_ISteamUGC_CreateItem(ugc, APP_ID, K_EWORKSHOP_FILE_TYPE_COMMUNITY)
    failed = c_bool(False)
    t0 = time.monotonic()
    while not dll.SteamAPI_ISteamUtils_IsAPICallCompleted(utils, call, byref(failed)):
        dll.SteamAPI_RunCallbacks()
        if time.monotonic() - t0 > 60:
            raise TimeoutError("CreateItem timed out")
        time.sleep(0.05)
    if failed.value:
        raise RuntimeError("CreateItem Steam API call failed")
    res, iof = CreateItemResult_t(), c_bool(False)
    ok = dll.SteamAPI_ISteamUtils_GetAPICallResult(utils, call, byref(res), ctypes.sizeof(res), 3403, byref(iof))
    if not ok or iof.value or res.m_eResult != 1 or not res.m_nPublishedFileId:
        raise RuntimeError(
            f"CreateItem failed (ok={ok}, iof={iof.value}, EResult={res.m_eResult}, id={res.m_nPublishedFileId})"
        )
    print(f"    [CreateItem] Created Workshop ID={res.m_nPublishedFileId} (legal_needed={res.m_bUserNeedsToAcceptWorkshopLegalAgreement})")
    return int(res.m_nPublishedFileId)


def wait_submit(dll, ugc, utils, h: int, call: int, label: str) -> None:
    last, t0 = -1, time.monotonic()
    while True:
        dll.SteamAPI_RunCallbacks()
        done, total = c_uint64(), c_uint64()
        st = dll.SteamAPI_ISteamUGC_GetItemUpdateProgress(ugc, h, byref(done), byref(total))
        if st != last:
            print(f"    [{label}] {STATUS.get(st, st)} ({done.value}/{total.value} bytes)")
            last = st
        failed = c_bool(False)
        if dll.SteamAPI_ISteamUtils_IsAPICallCompleted(utils, call, byref(failed)):
            if failed.value:
                raise RuntimeError(f"[{label}] Steam API call failed")
            res, iof = SubmitItemUpdateResult_t(), c_bool(False)
            ok = dll.SteamAPI_ISteamUtils_GetAPICallResult(utils, call, byref(res), ctypes.sizeof(res), 3404, byref(iof))
            if not ok or iof.value or res.m_eResult != 1:
                raise RuntimeError(f"[{label}] Submit failed (ok={ok}, iof={iof.value}, EResult={res.m_eResult})")
            print(f"    [{label}] SUCCESS (id={res.m_nPublishedFileId}, legal_needed={res.m_bUserNeedsToAcceptWorkshopLegalAgreement})")
            return
        if time.monotonic() - t0 > 300:
            raise TimeoutError(f"[{label}] timed out after 300s")
        time.sleep(0.25)


def collect_pure_rel_files(comp_dir: Path) -> list[Path]:
    rels: list[Path] = []
    meta_rel = Path(".metadata/metadata.json")
    if not (comp_dir / meta_rel).is_file():
        raise FileNotFoundError(f"Missing {comp_dir / meta_rel}")
    rels.append(meta_rel)

    gui_files = sorted((comp_dir / "gui").glob("*.gui")) if (comp_dir / "gui").is_dir() else []
    if not gui_files:
        raise FileNotFoundError(f"No .gui files found under {comp_dir / 'gui'}")
    for gf in gui_files:
        rels.append(gf.relative_to(comp_dir))

    if (comp_dir / "thumbnail.png").is_file():
        rels.append(Path("thumbnail.png"))
    return rels


def stage_compatch(comp_dir: Path, rels: list[Path], dst: Path) -> int:
    total = 0
    for rel in rels:
        src = comp_dir / rel
        out = dst / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, out)
        total += out.stat().st_size
    return total


def sync_compatch_dir(comp_dir: Path, rels: list[Path], sync_dir: Path) -> None:
    sync_dir.mkdir(parents=True, exist_ok=True)
    for rel in rels:
        src = comp_dir / rel
        out = sync_dir / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, out)


def read_desc_checked(path: Path) -> str | None:
    if not path.is_file():
        return None
    text = path.read_text(encoding="utf-8").strip()
    b = len(text.encode("utf-8"))
    if b >= 8000:
        raise SystemExit(f"{path} is {b} UTF-8 bytes (Steam limit is 8000)")
    return text


def main() -> int:
    ap = argparse.ArgumentParser(description="Stage and publish a GORA UI+ standalone compatch to Steam Workshop.")
    ap.add_argument("slug", help="Compatch directory slug under compatches/ (e.g. pmr, bpm, tgr, psc)")
    ap.add_argument("--publish", action="store_true", help="Create/upload to Steam Workshop (omit for dry run)")
    ap.add_argument("--metadata-only", action="store_true", help="Update EN + ZH-CN titles/descriptions only")
    ap.add_argument("--sync-local", help="Optional local Victoria 3 mod folder to mirror pure mod files into")
    ap.add_argument("--note-en", help="English change note")
    ap.add_argument("--note-cn", help="Simplified Chinese change note")
    args = ap.parse_args()

    slug = args.slug.lower()
    comp_dir = MOD_DIR / "compatches" / slug
    if not comp_dir.is_dir():
        raise SystemExit(f"Compatch directory not found: {comp_dir}")

    meta_path = comp_dir / ".metadata" / "metadata.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8-sig"))
    raw_id = str(meta.get("id", ""))
    file_id = int(raw_id) if raw_id.isdigit() else 0
    title = meta["name"]
    version = meta.get("version", "1.0.0")
    game_ver = meta.get("supported_game_version", "1.15.*")
    tags = list(meta.get("tags", ["UI", "Compatibility", game_ver.rstrip(".*")]))

    rels = collect_pure_rel_files(comp_dir)
    desc_en = read_desc_checked(comp_dir / "steam_description.bbcode")
    desc_cn = read_desc_checked(comp_dir / "steam_description_cn.bbcode")
    note_en = args.note_en or f"v{version} — Initial release for Victoria 3 {game_ver} and GORA UI+."
    note_cn = args.note_cn or f"v{version} — 首次发布，适配 Victoria 3 {game_ver} 与 GORA UI+。"

    thumb_path = comp_dir / "thumbnail.png"
    if not args.metadata_only:
        if not thumb_path.is_file():
            raise SystemExit(f"Missing thumbnail.png in {comp_dir}")
        thumb_size = thumb_path.stat().st_size
        if thumb_size >= 1_000_000:
            raise SystemExit(f"Thumbnail exceeds 1 MB Steam limit: {thumb_size} bytes")

    print(f"[compat:{slug}] Title: {title}")
    print(f"[compat:{slug}] Workshop ID={file_id or '(NEW — will call CreateItem)'} | v{version} | tags={tags}")
    for lang, d in (("english", desc_en), ("schinese", desc_cn)):
        if d is not None:
            print(f"[compat:{slug}] Description [{lang}]: {len(d)} chars, {len(d.encode('utf-8'))}/8000 UTF-8 bytes")

    if args.sync_local:
        sync_compatch_dir(comp_dir, rels, Path(args.sync_local))
        print(f"[compat:{slug}] Synced pure mod files -> {args.sync_local}")

    with tempfile.TemporaryDirectory(prefix=f"gora_compat_{slug}_") as tmp:
        stage_dir = Path(tmp) / title
        stage_dir.mkdir()
        total_bytes = stage_compatch(comp_dir, rels, stage_dir)
        print(f"[compat:{slug}] Pure staged files ({len(rels)}, {total_bytes / 1024:.1f} KB): {[r.as_posix() for r in rels]}")
        print(f"[compat:{slug}] Note [english] : {note_en}")
        print(f"[compat:{slug}] Note [schinese]: {note_cn}")

        if not args.publish:
            print(f"[compat:{slug}] DRY-RUN complete. Re-run with --publish to create/upload.")
            return 0

        dll, ugc, utils = load_steam_api()
        try:
            if args.metadata_only:
                assert file_id > 0, "Cannot use --metadata-only before Workshop item is created"
                for lang, desc in (("english", desc_en), ("schinese", desc_cn)):
                    if desc is None:
                        continue
                    h_m = dll.SteamAPI_ISteamUGC_StartItemUpdate(ugc, APP_ID, file_id)
                    assert dll.SteamAPI_ISteamUGC_SetItemUpdateLanguage(ugc, h_m, lang.encode("utf-8"))
                    assert dll.SteamAPI_ISteamUGC_SetItemTitle(ugc, h_m, title.encode("utf-8"))
                    assert dll.SteamAPI_ISteamUGC_SetItemDescription(ugc, h_m, desc.encode("utf-8"))
                    call_m = dll.SteamAPI_ISteamUGC_SubmitItemUpdate(ugc, h_m, None)
                    wait_submit(dll, ugc, utils, h_m, call_m, f"{slug}-meta-{lang}")
                return 0

            if file_id == 0:
                file_id = create_workshop_item(dll, ugc, utils)
                meta["id"] = str(file_id)
                meta_text = json.dumps(meta, indent=2, ensure_ascii=False) + "\n"
                meta_path.write_text(meta_text, encoding="utf-8", newline="\n")
                (stage_dir / ".metadata" / "metadata.json").write_text(meta_text, encoding="utf-8", newline="\n")
                if RECIPES_PATH.is_file():
                    rec = json.loads(RECIPES_PATH.read_text(encoding="utf-8-sig"))
                    if slug in rec.get("recipes", {}):
                        rec["recipes"][slug]["compatch_workshop_id"] = str(file_id)
                        RECIPES_PATH.write_text(
                            json.dumps(rec, indent=2, ensure_ascii=False) + "\n",
                            encoding="utf-8",
                            newline="\n",
                        )
                if args.sync_local:
                    sync_compatch_dir(comp_dir, rels, Path(args.sync_local))

            h = dll.SteamAPI_ISteamUGC_StartItemUpdate(ugc, APP_ID, file_id)
            assert dll.SteamAPI_ISteamUGC_SetItemUpdateLanguage(ugc, h, b"english")
            assert dll.SteamAPI_ISteamUGC_SetItemTitle(ugc, h, title.encode("utf-8"))
            if desc_en is not None:
                assert dll.SteamAPI_ISteamUGC_SetItemDescription(ugc, h, desc_en.encode("utf-8"))
            assert dll.SteamAPI_ISteamUGC_SetItemVisibility(ugc, h, K_EREMOTE_STORAGE_VISIBILITY_PUBLIC)
            assert dll.SteamAPI_ISteamUGC_SetItemContent(ugc, h, str(stage_dir).encode("utf-8"))
            assert dll.SteamAPI_ISteamUGC_SetItemPreview(ugc, h, str(thumb_path).encode("utf-8"))
            arr = (c_char_p * len(tags))(*[t.encode("utf-8") for t in tags])
            assert dll.SteamAPI_ISteamUGC_SetItemTags(ugc, h, byref(SteamParamStringArray_t(arr, len(tags))))
            call = dll.SteamAPI_ISteamUGC_SubmitItemUpdate(ugc, h, note_en.encode("utf-8"))
            wait_submit(dll, ugc, utils, h, call, f"{slug}-english+content")

            if desc_cn is not None or note_cn:
                h_cn = dll.SteamAPI_ISteamUGC_StartItemUpdate(ugc, APP_ID, file_id)
                assert dll.SteamAPI_ISteamUGC_SetItemUpdateLanguage(ugc, h_cn, b"schinese")
                assert dll.SteamAPI_ISteamUGC_SetItemTitle(ugc, h_cn, title.encode("utf-8"))
                if desc_cn is not None:
                    assert dll.SteamAPI_ISteamUGC_SetItemDescription(ugc, h_cn, desc_cn.encode("utf-8"))
                call_cn = dll.SteamAPI_ISteamUGC_SubmitItemUpdate(ugc, h_cn, note_cn.encode("utf-8"))
                wait_submit(dll, ugc, utils, h_cn, call_cn, f"{slug}-schinese")

            print(f"\n[compat:{slug}] PUBLISHED: https://steamcommunity.com/sharedfiles/filedetails/?id={file_id}")
        finally:
            dll.SteamAPI_Shutdown()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
