# Integrated Mods

Mods bundled into GORA UI+ and their versions. TBD = version not yet verified.

| Integrated mod | Version |
| --- | --- |
| Community Mod Framework | 1.67.1 |
| Expanded Topbar Framework | 1.20.0 |
| Better State Overview | TBD |
| Visible Pop Qualifications | TBD |
| Build All: Bulk Construction, One Click | TBD |
| Expanded Building Grid | TBD |
| CMF Expanded Building Grid Compatibility Patch | TBD |
| Collapsable Buildings List | TBD |
| Trade Partners | 0.1.4 |
| Colored Market Price Graph | TBD |
| Visible Pop Needs | TBD |
| State Assets and National Capital Tracking | TBD |
| Back to Top Button | TBD |
| Decree State Insights | TBD |
| Uboy.UI Capital and Strategic Region Indicator | TBD |
| Advanced Officer Info | TBD |
| Improved ParliamentGraph | 3.1.1 |
| Less Clicks Bulk Construction | TBD |
| Adjusted GDP / AGDP | TBD |
| Smart Treaties | 0.14 |
| Reorder Research Queue: drag & drop techs | 0.10 |
| Improved Ship Icons (ship silhouette sprites only) | TBD |
| Victorian Charts | 1.0.0 |
| Company Industry Coverage (dynamic re-implementation) | Built-in |

---

# Overridden Vanilla Files

Complete inventory of base-game files overridden by GORA UI+ (audited against Victoria 3 `1.15.3`). Use this list after every base-game patch to check for conflicts or newly added vanilla UI elements.

## 1. Direct Same-Path Overrides

Files with the exact same relative path as the base game (or engine `gfx/FX/`):

| Vanilla / Engine Path | Purpose in GORA UI+ |
| --- | --- |
| `gui/block_windows.gui` | Adds the Back to Top button (`back_to_top_button`) and increases popup scroll max height to `800`. |
| `gui/country_politics_panel.gui` | Lowest-priority foreign AI parliament viewer hook (IPG); yields cleanly to foreign-panel mods placed below GORA UI+. |
| `input_profile/default.profile` | Registers the `back_to_top_mod` input action for Back to Top Button. |
| `gfx/FX/pdxgui_piechart.shader` | Victorian Charts engine shader override (softer palette & 1px dark seams). |
| `gfx/FX/pdxgui_treemapchart.shader` | Victorian Charts engine shader override (softer palette & 1px dark seams). |
| `gfx/interface/icons/ships/ship_types/silhouette_*.dds` (22 files) | Improved Ship Icons tier-numbered ship silhouette sprites (`aircraft_carrier`, `armored_cruiser`, `battlecruiser`, `coastal_defense_ship`, `destroyer`, `dreadnought`, `early_ironclad`, `early_troop_ship`, `frigate`, `iron_frigate`, `light_cruiser`, `modern_ironclad`, `monitor`, `pre_dreadnought`, `protected_cruiser`, `seaplane_tender`, `ship_of_the_line`, `submarine`, `super_dreadnought`, `torpedo_boat`, `torpedo_boat_destroyer`, `troop_ship`). |

## 2. GUI Partial-Type & Template Overrides

Prefixed files (`000_`, `00_`, `0_`) load before vanilla `gui/*.gui` (first-load-wins) to override only specific `type` / `template` definitions while inheriting the rest of each vanilla file unchanged.

| Vanilla File | GORA UI+ File | Overridden `type` / `template` Definitions |
| --- | --- | --- |
| `gui/add_wargoal_panel.gui` | `gui/0_gora_add_wargoal_panel.gui` | `type add_wargoal_panel`, `type small_wargoal_item_with_checkmark`, `type small_wargoal_item_with_executed_checkmark` |
| `gui/budget_panel.gui` | `gui/0_gora_budget_panel.gui` | `type budget_panel` |
| `gui/building_browser_panel.gui` | `gui/0_gora_building_browser_panel.gui` | `type building_browser_panel`, `type compact_building_browser_panel` |
| `gui/companies_panel.gui` | `gui/0_gora_companies_panel.gui` | `type companies_panel`, `type company_filter`, `type company_type_building_item`, `type potential_company_item` |
| `gui/construction_panel.gui` | `gui/0_gora_construction_panel.gui` | `type construction_panel` |
| `gui/construction_queue.gui` | `gui/0_gora_construction_queue.gui` | `type construction_queue` |
| `gui/country_panel.gui` | `gui/0_gora_country_panel_capital_state.gui` | `type country_panel_information_content` |
| `gui/culture_panel.gui` | `gui/0_gora_society_panel.gui` | `type clickable_population_acceptance_status_chart`, `type society_panel` |
| `gui/custom_tooltip.gui` | `gui/00_trade_partners_custom_tooltip.gui` | `type FancyTooltip_Market` |
| `gui/generate_character.gui` | `gui/0_gora_generate_character.gui` | `type generate_character_type` |
| `gui/goods_panel.gui` | `gui/00_gora_goods_panel.gui` | `type goods_panel` |
| `gui/journal.gui` | `gui/0_gora_economic_dependence_journal.gui` | `type journal_panel` |
| `gui/map_list_panel.gui` | `gui/000_gora_map_list_panel.gui` | `type build_building_map_list_panel`, `type construction_filters`, `type construction_headers_condensed`, `type construction_headers_full`, `type construction_interaction_item_condensed` |
| `gui/map_list_panel.gui` | `gui/0_gora_decree_map_list_panel.gui` | `type decree_map_list_panel` |
| `gui/market_panel.gui` | `gui/00_gora_market_panel.gui` | `type market_panel`, `type market_panel_details_content`, `type goods_filters`, `type goods_entry_button`, `type state_goods_entry_button`, `type market_world_market_goods_list_item`, `template goods_list_item` |
| `gui/military_formation_panel.gui` | `gui/0_gora_military_formation_panel.gui` | `type military_formation_panel_default_footer` |
| `gui/military_panel_formations.gui` | `gui/0_gora_military_panel_formations.gui` | `type commander_and_formation_orders` |
| `gui/outliner.gui` | `gui/0_gora_economic_dependence_outliner.gui` | `type outliner` |
| `gui/outliner_pinnable_types.gui` | `gui/00_smart_trade.gui` | `type outliner_treaties`, `type outliner_compact_treaty_item` |
| `gui/outliner_pinnable_types.gui` | `gui/0_gora_outliner_pinnable_types.gui` | `type outliner_markets`, `type market_item` |
| `gui/politics_panel_reform_government.gui` | `gui/0_ipg_politics_panel_government_details.gui` | `type politics_panel_government_details` |
| `gui/politics_panel_types.gui` | `gui/0_gora_politics_panel_types.gui` | `type v3_plotline_gdp` |
| `gui/pop_details_panel.gui` | `gui/00_visible_pop_qualifications_pop_details_panel.gui` | `type pop_details_panel`, `type pop_details_side_stats_item`, `type consumption_goods_fancy`, `type consumption_goods_list_item` |
| `gui/pops_overview.gui` | `gui/0_gora_pops_overview.gui` | `type pop_list`, `type pop_strata_summary`, `type strata_pop_need_item` |
| `gui/right_click_menu.gui` | `gui/00_smart_trade.gui` | `type article_input_goods_list`, `type selected_goods_and_amount` |
| `gui/states_panel.gui` | `gui/00_mog_bso_ui_state_overview_panel.gui` | `type state_panel_overview_content` |
| `gui/states_panel.gui` | `gui/0_gora_states_panel.gui` | `type state_panel_population_content` |
| `gui/states_panel_buildings.gui` | `gui/000_gora_states_panel_buildings.gui` | `type state_panel_buildings_content`, `type state_panel_buildings_fixed_bottom` |
| `gui/sway_country_panel.gui` | `gui/0_gora_sway_country_panel.gui` | `type sway_country_panel` |
| `gui/tech_tree.gui` | `gui/00_gora_tech_tree_panel.gui` | `type tech_tree_panel`, `type queued_technology` |
| `gui/treaty_draft_panel.gui` | `gui/00_smart_trade.gui` | `type article_draft_influence_cost` |
| `gui/treaty_panel.gui` | `gui/00_smart_trade.gui` | `type goods_transfer_article`, `type total_influence_cost` |
| `gui/world_market_panel.gui` | `gui/0_gora_world_market_panel.gui` | `type world_market_panel`, `type world_market_panel_details_content`, `type world_market_goods_entry_button`, `template world_market_goods_list_item` |

> **Note:** `common/` contains zero direct same-path vanilla overrides (all defines, on_actions, script_values, scripted_effects, scripted_guis, game_rules, etc. use GORA/bundled-mod prefixed filenames).
