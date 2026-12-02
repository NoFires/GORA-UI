# GORA UI+ Standalone Compatches

This directory centralizes active **Victoria 3 `1.15.*`** standalone compatibility patches for **GORA UI+**.

> **Note:** `tools/publish_steam.py` excludes `compatches/` when packaging GORA UI+ itself (`3724865565`), so storing compatches here keeps GORA UI+'s Steam Workshop upload clean while managing every compatch in one Git repository.

## Active Compatches (`1.15.*`)

| Slug | Target Overhaul | Overhaul ID | Compatch Workshop ID | GUI File | Strategy |
| --- | --- | --- | --- | --- | --- |
| [`pmr`](pmr/) | Production Method Rework | [3819399957](https://steamcommunity.com/sharedfiles/filedetails/?id=3819399957) | [3849636501](https://steamcommunity.com/sharedfiles/filedetails/?id=3849636501) | `!gora_pmr.gui` | Declarative `splice` |
| [`bpm`](bpm/) | Better Politics Mod | [2932134122](https://steamcommunity.com/sharedfiles/filedetails/?id=2932134122) | [3726578545](https://steamcommunity.com/sharedfiles/filedetails/?id=3726578545) | `!gora_bpm.gui` | Hybrid `splice` + 3-way |
| [`tgr`](tgr/) | The Great Revision - 1.15.1 | [3215078236](https://steamcommunity.com/sharedfiles/filedetails/?id=3215078236) | [3725288683](https://steamcommunity.com/sharedfiles/filedetails/?id=3725288683) | `!gora_tgr.gui` | Declarative `splice` |
| [`psc`](psc/) | Private Sector Construction Continued | [3843134572](https://steamcommunity.com/sharedfiles/filedetails/?id=3843134572) | [3732705410](https://steamcommunity.com/sharedfiles/filedetails/?id=3732705410) | `!gora_psc.gui` | `auto` 3-way |

## Workflow

```bash
# Audit GORA UI+, all compatches/<slug>/ packages, local folders, and Workshop drift
python tools/compatch.py audit --check-steam

# Rebuild any compatch directly into compatches/<slug>/
python tools/compatch.py build pmr --clean

# Dry-run or publish a standalone compatch to Steam Workshop
python tools/publish_compatch_steam.py pmr
python tools/publish_compatch_steam.py pmr --publish
```
