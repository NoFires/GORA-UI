# Changelog

## [1.4.9] - 2026-12-07

- **Company Ownership Style Filter, Row Badges & Performance Tuning** (`gui/0_gora_companies_panel.gui`, 11-language `localization/*/gora_companies_filter_l_*.yml`):
  - Added a dynamic **Ownership** filter row inside Company Filters with all 5 Victoria 3 company ownership styles (Capitalist, Aristocrat, Bureaucrat, Shopkeeper, Academic) using Pop icons, warm-gold active frames, and a hoverable **Company Category** concept label.
  - Linked ownership filtering seamlessly across the Not Yet Established company list, all 3 Industry Charter lists, the Global Ranking tab, the **Industry Coverage** grid, and Industry Coverage hover tooltips (zero hardcoded company keys, fully compatible with overhaul mods).
  - Added a crisp ownership Pop icon badge on the right side of compact company rows, full company cards, and live detail cards so ownership styles are scannable at a glance while sorting.
  - Added structured 11-language tooltips on both the 5 filter buttons and company row badges detailing per-level Company HQ employment, ownership share ratios, special dividend rules (+25% Government Dividends to Treasury for Bureaucrat-owned, +25% worker dividends for Shopkeeper/Academic-owned, Commercialized Agriculture shift for Aristocrat-owned), and law override rules.
  - Performance-hardened implementation: single-widget `textbox` texticon badge (`max_update_rate = 64`), one-time `_show` caching of localized category strings (zero runtime `Localize()` calls), physical unmounting of filtered-out company summary/detail subtrees, and `max_update_rate = 32` backoff on `gora_cci_indexer` and `gora_cci_filter_indexer`.
- **PMR Compatch Sync (v1.0.2)** (`compatches/pmr`):
  - Rebuilt **GORA UI+ × Production Method Rework Compat** (Workshop `3849636501`) with the Ownership filter row, company list & Ranking linkage, and indexer performance upgrades.

## [1.4.8] - 2026-12-03

- **Treaty of London Journal Entry 1.15 Fix** (11-language `localization/*/replace/00_gora_london_overrides_l_*.yml`, `common/scripted_effects/gora_london_effects.txt`):
  - Updated `je_conference_of_london_reason` across all 11 languages to Victoria 3 1.15's Global International Situation schema: migrated all 6 conference counters (`participants_var`, `proposal_1`-`4`, `timer`) from obsolete `GetGlobalVariable(...)` calls to `JournalEntry.MakeScope.Var(...).GetValue`, fixing all counts showing permanently as `0`.
  - Replaced invalid `ROOT.GetCountry.GetCustom(...)` calls with `SCOPE.sCountry('belgium_scope').GetCustom(...)` for `treaty_of_london_coutcome`, `treaty_of_london_acceptance_timer`, and all 44 Great Power vote-flag breakdown entries, restoring both the bottom result sentence and per-proposal GP flag breakdowns (also restored missing Russian flag entries and fixed vanilla Spanish `proposal_1`).
  - Guarded `set_global_variable` inside `c:XXX ?=` blocks in `gora_london_save_country_refs` to prevent unset-scope assignments for not-yet-formed tags such as `ITA`.

## [1.4.7] - 2026-12-03

- **Companies Panel Visual Overhaul, Filter Linkage & Performance Fix** (`gui/0_gora_companies_panel.gui`, 11-language `localization/*/gora_companies_filter_l_*.yml`):
  - Fixed `MakeScopeFlag` context error in Industry Coverage by switching to a pure-GUI two-phase generation indexer (`gora_cci_indexer` + `gora_cci_filter_indexer`), resolving both incorrect badge display on all tiles and dark tiles after closing and reopening the panel.
  - Moved **Industry Coverage** directly above **Filters** under Not Yet Established Companies and linked it dynamically to all 4 filter rows (Visibility, Historical, Prestige Goods, Industry Rights) so toggling filters such as Historical Companies updates the grid immediately.
  - Introduced clear 4-tier tile visual coding: gently dimmed with a compact 14x14 bottom-right corner emblem (+N multi-company pill) for Established coverage, full-bright with a warm antique-gold border for Establishable Now / active filter matches, unframed medium tone for locked candidates, and darkened for industries with no matching companies.
  - Reclaimed vertical space and preserved Victorian immersion: moved the usage legend into a header `[i]` tooltip, embedded `Uncovered`, `Levels`, live `X / Y` ratio, compact/full view toggle (with responsiveness note in hover tooltip), and close-details button directly into section headers, collapsed the duplicate 58-icon Building Type filter grid by default, brightened all 5 filter labels, and added warm-gold active filter button frames.
  - Polished the Industry Coverage hover tooltip: removed duplicate inline company icons, highlighted ready-to-establish companies with green checkmarks, synced Industry Charter rows with the filter, and added a 300px max-height scrollable list so long company lists (e.g. Logging Camps) scroll cleanly when locked.
  - Fixed severe idle FPS drop on the Companies panel by unmounting the 3 nested charter-filter lists unless a specific building filter is active, unmounting the Global Ranking tab while on the default tab, adding `max_update_rate` backoff and `datamodel_reuse_widgets = yes`, and replacing rotating UV selection animations with static borders.
- **State Panel Buildings Bottom Bar Fix** (`gui/000_gora_states_panel_buildings.gui`):
  - Replaced the local-goods `dynamicgridbox` (which reserved blank cells for hidden non-local goods and broke Services/Transportation onto two misaligned rows) with a centered wrapping `flowcontainer` (`wrap_count = 3`, `ignoreinvisible = yes`), and tightened top labor row alignment and spacing.
- **PMR Compatch Sync (v1.0.1)** (`compatches/pmr`, `tools/compatch_recipes.json`):
  - Rebuilt **GORA UI+ × Production Method Rework Compat** (Workshop `3849636501`) with all Companies panel fixes, performance upgrades, and combined `gora_cci_industry_tile` visibility.

## [1.4.6] - 2026-12-02

- **Dynamic Company Industry Coverage** (`gui/0_gora_companies_panel.gui`, 11-language `localization/*/gora_companies_filter_l_*.yml`):
  - Integrated a collapsible, lazy-mounted **Industry Coverage** grid directly below Established Companies on the Companies panel (zero idle CPU cost when collapsed or closed).
  - Re-implemented cleanly with zero hardcoded building keys using `CompaniesPanel.GetAllBuildingTypes` + `MakeScopeFlag`/`Scope.GetFlagName`, so it works out of the box with **Tech & Res**, **Better Politics Mod**, **E&F**, **PMR**, and any overhaul that adds or edits buildings or companies.
  - Supports left-click / Shift+click company filtering, right-click building context menus, clickable corner badges to open covering companies, hover tooltips listing covering established & potential companies (including Industry Charters), and an optional built-levels counter toggle.
- **Standalone Compatch Hub (compatches/) & Production Method Rework Compatibility**:
  - Added `compatches/` to centralize active Victoria 3 `1.15.*` standalone compatibility patches (`pmr`, `bpm`, `tgr`, `psc`), excluded automatically from GORA UI+'s own Steam upload (`tools/publish_steam.py`).
  - Added the `pmr` recipe in `tools/compatch_recipes.json` and released **GORA UI+ × Production Method Rework Compat** (Steam Workshop `3849636501`), resolving all 9 conflicting vanilla types plus 3 GORA company sub-types cleanly while preserving PMR 0.4.0 systems and Victoria 3 1.15.3 bulk actions/filters.
  - Extended `tools/compatch.py` (`base: "gora"`, `replace_line`, `replace_substr`, `indent_delta`, `audit` scanning `compatches/`) and added `tools/publish_compatch_steam.py`.

## [1.4.5] - 2026-12-01

- Adapted GORA UI+ to Victoria 3 1.15.3 (Ivan-Chai):
  - Building Browser (`gui/0_gora_building_browser_panel.gui`): restored the 1.15.3 Bulk Actions row (`building_browser_bulk_actions_line` for bulk privatization / always-privatize / subsidies / auto-expand) in both standard and compact views while preserving GORA's Light/Heavy/Military sector filter.
  - Construction Queue (`gui/0_gora_construction_queue.gui`): synced filters to the 1.15.3 `building_browser_filter_line` layout (Location, Building Group, Incorporation, Funding) and added the 1.15.3 Clear Filtered Queue button (`ConstructionPanel.ClearFilteredConstructionQueue`) while keeping GORA's Less-Clicks quick-build actions.
  - Market Panel (`gui/00_gora_market_panel.gui`): restored the 5th **Straits** tab (`MARKET_PANEL_STRAITS_TAB_LABEL` / `market_panel_straits_content`) and the World Market Trade `empty_state` banner.
  - State Overview, Population & Buildings (`gui/00_mog_bso_ui_state_overview_panel.gui`, `gui/0_gora_states_panel.gui`, `gui/000_gora_states_panel_buildings.gui`, `gui/gora_expanded_building_grid.gui`): added 1.15.3 right-click Construction Amount Menu support & tooltip guards on state quick-build buttons, aligned grid privatization toggle visibility with Always Privatize, and updated Cultural Community cards to vanilla 1.15.3 `hbox` layout.
- Removed obsolete/shadowed files: dropped `gui/00_nuanced_charts_company_panel.gui` (Nuanced Charts+ is now integrated into the base game, restoring vanilla 1.15.3 company prosperity UI natively) and `gui/0_gora_state_panel_overview.gui` (fully shadowed by BSO's `00_mog_bso_ui_state_overview_panel.gui`).
- Documented the complete vanilla file override inventory in `reference.md` and added `.gitignore` to keep local agent/cache directories out of Git.

## [1.4.4] - 2026-11-30

- Fixed Market Trade tab Export & Import chart legend quantities truncating with `...` before the `K`/`M` suffix by widening the unified chart legend across all 6 market cards (`144px` -> `150px`, row `128px` -> `134px`) and expanding the Export/Import quantity column from `47px` to `62px` (`gui/00_gora_trade_value_chart.gui`, `gui/00_gora_balance_value_chart.gui`, `gui/00_trade_partners_charts.gui`).
- Moved the 5-metric Market header summary (Balance, GDP, Trade Surplus, Trade Capacity, Construction Expenses) out of the cramped arched title header into a dedicated full-width (`600px`) KPI bar directly below the tab strip in `fixed_top` (`gui/00_gora_market_panel.gui`), with proportional spacing, crisp vertical dividers, and hard `max_width` / `fontsize_min` guards so late-game figures never overlap each other or header buttons.
- Closed the missing `#!#!` formatting tags on `MARKET_GDP` across all 11 localization files (`localization/*/gora_better_market_l_*.yml`).

## [1.4.3] - 2026-11-29

- Fixed Pop Acceptance & Culture pie/treemap charts in the Society panel (`gui/0_gora_society_panel.gui`) leaving an inner gap around their decorative bronze frames by sizing the charts via `blockoverride "piechartsize"` (`150x150`) instead of stretching the outer container.
- Rebuilt `pop_list` collapsed & expanded rows (`gui/0_gora_pops_overview.gui`) with `hbox` + capped `fixedgridbox` (`5` goods tiles in Society/Overview, `4` tiles in Building Workforce) so Visible Pop Needs cards never clip off the right edge or overlap Radicals/Loyalists.
- Eliminated `pdx_gui_animation_runtime_state.cpp:618` warnings by adding `alpha = 1` to callback-only / no-op animation `state` blocks across Market, Smart Treaties, and IPG panels.
- Replaced hardcoded vanilla goods keys in Trade Partners' World Market demand-buffer valuation (`common/script_values/trade_partners_script_values.txt`) with a dynamic `goods.base_price` formula for zero warnings with goods-adding and total-conversion mods, and restored upstream's observer-mode refresh cadence.

## [1.4.2] - 2026-11-29

- Upgraded bundled Improved ParliamentGraph to v3.1.1: unified equal-outer-diameter matte-enamel seat dots (plus dedicated 16x16 small-dot textures eliminating aliasing on dense chambers), crowned Head of State medallion, true 50-seat visual tier (e.g. 50-seat Prussia renders 50 spaced dots), per-tier faded floorplan underlays for Westminster & Assembly Hall, vertically centered symmetric 8+8 Assembly Hall, roomier Horseshoe margins, and balanced Bicameral split with majority/minority seat colors and top-left title.
- Polished IPG chrome & tooltips: replaced cool-silver tab highlights with warm antique-gold active tab frames, gave the Foreign AI Parliament Viewer equal-thirds tabs with auto-refresh on open plus a compact round refresh button in the header, added tooltip bottom padding for middle-click lock clearance, brightened tooltip category tags, fixed D'Hondt icon & non-breaking minus line wraps across all 11 languages, and removed the duplicate Ruler IG icon.
- Improved foreign-panel mod compatibility: moved IPG's foreign parliament hook to lowest-priority `gui/country_politics_panel.gui` (yields cleanly to foreign-panel mods such as Improved Domestic Panel 3573737721 placed below GORA UI+) and aligned `gui/0_ipg_politics_panel_government_details.gui` with standalone IPG naming.
- Integrated Victorian Charts (1.0.0): softer, lower-contrast Victorian pie & treemap chart shaders (`gfx/FX/pdxgui_piechart.shader`, `gfx/FX/pdxgui_treemapchart.shader`).
- Updated bundled Trade Partners to v0.1.4: added a shared Pie/Treemap chart toggle on the Market Trade tab, refined export/import headers & tooltips, and updated 11-language localization.
- Fixed Building Workforce Radicals/Loyalists counts overlapping the Visible Pop Needs consumption tiles on both collapsed and expanded pop rows (`gui/0_gora_pops_overview.gui`).

## [1.4.1] - 2026-11-28

- Synced the military formation footer (`gui/0_gora_military_formation_panel.gui`) and military formations panel (`gui/0_gora_military_panel_formations.gui`) to Victoria 3 1.15.2 while keeping GORA UI+ performance optimizations intact.
- Restored the 1.15.2 "Automatically replace lost ships" checkbox (`AUTO_REPLACE_LOST_SHIPS_LABEL`) inside fleet Formation Settings.
- Removed the obsolete 1.15.0 "edit mission sea regions" button (whose engine bindings were removed in 1.15.2) from both fleet panels, and added vanilla 1.15.2 fleet status icons, the live naval mission sea-region edit summary banner, and button text margins.

## [1.4.0] - 2026-11-28

- Upgraded bundled Improved ParliamentGraph to v3.1: added an interactive bottom-left Seat Apportionment selector with 5 live formulas (Hare / Hamilton, D'Hondt, Sainte-Laguë, 5% Threshold PR, and Mild Plurality / FPTP) plus Smart Auto-Matching driven by Distribution of Power laws and cultural heritage.
- Linked active apportionment formulas to both real-time seat distribution across all 3 views (Party Structure, Power Structure, Political Alignment, including post-formula seat share percentages) and historically authentic chamber sizes (Plurality +25%, Sainte-Laguë +10%, Hare baseline, D'Hondt -5%, 5% Threshold -15%).
- Added 20+ country-specific historical chamber names with full Upper House / Lower House / Whole Parliament alignment across all views and tooltips (e.g., Great Britain House of Lords / House of Commons / Parliament, USA Senate / House of Representatives / Congress, Qing Grand Council / Advisory Council, Tsarist State Council / State Duma, German Bundesrat / Reichstag).
- Added on-demand Foreign AI Parliament Viewer on other countries' Diplomacy -> Politics tab (Party Structure, Power Structure, and Political Alignment with zero background AI overhead), 5-election rolling seat history on hover tooltips, 3D enameled dot sheen, custom Upper/Lower chamber badges, and full official vanilla terminology alignment.
- Added localized hover tooltips to all domestic and foreign parliament view tab buttons (Party Structure, Power Structure, Political Alignment) as well as Collapse/Expand controls across all 11 official languages.

## [1.3.0] - 2026-11-28

- Upgraded bundled Improved ParliamentGraph to v3.0: added 5 authentic chamber architectures (Westminster Opposing Benches, Bicameral Dual-Chamber Split, Commonwealth Horseshoe, Terraced Assembly Hall, and Classic Hemicycle) with automatic culture & law matching (British/Anglo-Canadian heritage -> Westminster, Presidential Republic -> Bicameral, Council/Single-Party -> Assembly Hall, Australian & Constitutional Monarchy -> Horseshoe) plus a sleek bottom-right dropdown selector with native explanation tooltips.
- Added dynamic parliamentary seat counts (50–650 seats) scaling with Distribution of Power law, incorporated states, and politically active population across 100/200/300 visual tiers using Hamilton (largest-remainder) apportionment.
- Redesigned all 4 parliament summary tooltips into Paradox-native FancyTooltips featuring ornate header emblems, multi-color proportional stacked bars (with a 50% majority line on Electoral view), and grouped In Government / In Opposition zebra-striped tables with native icons and party member IG icon strips.
- Added interactive per-seat hover tooltips on every seat dot, contiguous Government-first -> Opposition-second seating with gold coalition halos, Head of State focal seat, smart non-election fallback, and instant updates on government reform (`on_government_reformed`) across all 11 languages.

## [1.2.2] - 2026-11-26

- Fixed the Standard of Living label overlapping the workplace building button on expanded rows of the Population list (`gui/0_gora_pops_overview.gui`) by resizing the bottom info container to fit the 64px goods-consumption tiles alongside the SoL header, and added spacing between tiles.

## [1.2.1] - 2026-11-26

- Added clickable descending/ascending column sorting (Population, GDP, Standard of Living, Peasants) with sort-direction arrows to the Domestic Lens Decree state list; per-country scripted sorting is multiplayer-safe and preserves all existing filters and actions.
- Added built-in soft compatibility placeholders (`gui/z_gora_compat_placeholders.gui`) with native Economic and Financial Mod (E&F) currency panel hooks on the Country and State Overview panels (zero errors when E&F is disabled).
- Added the overhaul compatibility toolkit (`tools/compatch.py`, `tools/compatch_recipes.json`) and comprehensive `README.md` documentation for GUI override priorities, soft-compatibility hooks, and automated compatch building/auditing.

## [1.2.0] - 2026-11-26

- Integrated Reorder Research Queue: drag & drop techs (v0.10) into the tech tree panel alongside the Latest Research indicator, with drag-and-drop queue reordering, expandable overflow row, and 11-language localization.
- Integrated ship silhouette icons with tier numbers from Improved Ship Icons (pure DDS sprites only; vanilla ship types and groups remain untouched for overhaul compatibility).
- Updated bundled Smart Treaties from 0.12 to 0.14, adding losing goods-transfer alerts and collapsible best-partner recommendations on the Market Trade tab and Goods panel.
- Raised market and goods panel GUI filenames to the 00_ prefix so standalone 00_ partial-override mods (such as standalone Smart Treaties or Trade Partners) cannot hijack the outer 600px market window and clip goods icons.

## [1.1.1] - 2026-11-22

- Fixed the standard of living line on the Population overview's strata cards being misaligned with the new Victoria 3 1.15 header illustration.
