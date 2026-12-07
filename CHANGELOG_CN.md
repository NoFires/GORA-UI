# 更新日志

## [1.4.9] - 2026-12-07

- **公司控股模式筛选、阶层角标与性能优化**（`gui/0_gora_companies_panel.gui` 及全 11 国语言 `localization/*/gora_companies_filter_l_*.yml`）：
  - 在公司面板「过滤器」中新增全动态 **控股模式** 筛选行，支持按 5 种控股类型（资本家、贵族、官僚、店主、学者）一键筛选，采用原版阶层图标、暖金高亮框与可悬停的「公司类别」概念标题。
  - 全链路联动生效：同步作用于尚未成立的公司列表、3 套产业特许权筛选列表、全球公司排行页签、**产业覆盖总览**格栅以及产业悬浮提示候选清单（零硬编码公司名，原生兼容各类大修模组）。
  - 在紧凑列表行、完整公司卡片与实时详情卡片标题栏右侧新增阶层图标角标，排序浏览时一眼可区分资本家/贵族/官僚/店主/学者控股。
  - 为全部 5 枚筛选按钮与公司行右侧角标补齐 11 国语言结构化悬浮提示，清晰列出每级公司总部雇佣构成、股权份额、额外分红差异（官僚控股 `+25%` 政府分红直缴国库、店主/学者控股 `+25%` 劳动者分红、贵族控股在商业化农业下的雇佣变化）及计划经济/合作社法律接管规则。
  - 性能加固：角标压缩为单 `textbox` 文本图标控件（`max_update_rate = 64`）、在 `_show` 一次性缓存 5 类控股本地化名称（运行时零 `Localize()` 调用）、筛选时物理卸载隐藏公司摘要与卡片子树，并为 `gora_cci_indexer` 与 `gora_cci_filter_indexer` 补齐 `max_update_rate = 32` 空载降频。
- **PMR 兼容补丁同步更新（v1.0.2）**（`compatches/pmr`）：
  - 同步重建 **GORA UI+ × Production Method Rework Compat**（Steam 工坊 `3849636501`），纳入控股模式筛选行、列表与全球排行联动及索引器性能优化。

## [1.4.8] - 2026-12-03

- **《伦敦条约》日志条 1.15 本地化修复**（全 11 国语言 `localization/*/replace/00_gora_london_overrides_l_*.yml`、`common/scripted_effects/gora_london_effects.txt`）：
  - 将全部 11 国语言的 `je_conference_of_london_reason` 同步至 Victoria 3 1.15 全局国际局势日志条格式：6 个会议计数变量（参与列强数、4 项提案威望、剩余月数）从旧版 `GetGlobalVariable(...)` 迁移为 `JournalEntry.MakeScope.Var(...).GetValue`，修复数字恒显示为 `0` 的问题。
  - 将 `treaty_of_london_coutcome`、`treaty_of_london_acceptance_timer` 以及全部 44 条列强投票国旗明细的 `ROOT.GetCountry.GetCustom(...)` 替换为 `SCOPE.sCountry('belgium_scope').GetCustom(...)`，修复底部结果句缺失结尾与列强投票国旗不显示的问题（同时补全俄语缺失的 44 条国旗明细、修正简中旧版语病与原版西语 `proposal_1` 遗漏）。
  - 将 `gora_london_save_country_refs` 中的 `set_global_variable` 收入 `c:XXX ?=` 空值安全块内，避免 1836 年尚未建国国家（如 `ITA`）引用空作用域。

## [1.4.7] - 2026-12-03

- **公司面板视觉重构、筛选联动与帧率大幅优化**（`gui/0_gora_companies_panel.gui` 及全 11 国语言 `localization/*/gora_companies_filter_l_*.yml`）：
  - 修复产业覆盖总览原先使用 `MakeScopeFlag` 导致全行业误显示重复徽章的 Bug，改为纯 GUI 双相代数索引机制（`gora_cci_indexer` + `gora_cci_filter_indexer`），并彻底解决退出公司界面重进后产业格全暗的问题。
  - 将「产业覆盖总览」移至「尚未成立的公司」标题下、「过滤器」正上方，并与下方全部 4 行筛选条件（可见、历史/特色公司、名贵商品、产业权）实时联动。
  - 建立清晰的四级视觉区分：已设立覆盖为轻度压暗 + 右下角 14×14 微徽章（多公司叠覆显示 `+N` 角标）；未覆盖且可立即设立/命中筛选为原色高亮 + 暖古金边框；暂未达标候选为正常无框；当前筛选无匹配产业自动深暗收退。
  - 大幅精简垂直占位与去超游化：操作图例收进标题栏 `[i]` 悬浮提示，性能提示收进视图切换按钮悬浮框；将 `仅未覆盖`、`等级`、`X / Y` 覆盖统计、紧凑/完整视图切换与关闭详情按钮统一嵌入标题栏，默认收起重复的 58 建筑类型图标墙，提亮 5 行筛选标签并为筛选选中项统一加暖金高亮框。
  - 精修产业悬浮提示：修复已设立公司名称前双徽章重复、按可设立状态标注绿色勾号、同步产业权过滤，并为超过 300px 的长候选公司列表（如伐木营地）增加锁定后可滚动的垂直滑条。
  - 彻底修复停留在公司界面时的严重掉帧：无建筑筛选时彻底卸载 3 套隐形特许权嵌套列表、在默认页签时卸载全球公司排行页签、为公司摘要/完整卡片/覆盖格栅补齐 `max_update_rate` 与控件复用，并将建筑高亮框改为零动画静态边框。
- **地区建筑底部固定栏修复**（`gui/000_gora_states_panel_buildings.gui`）：
  - 将本土商品区由 `dynamicgridbox` 改为居中自动换行 `flowcontainer`（`wrap_count = 3`、`ignoreinvisible = yes`），修复服务/运输错位断两行的问题，同时微调左侧求职者对齐与中间基建/征税列间距。
- **PMR 兼容补丁同步更新（v1.0.1）**（`compatches/pmr`、`tools/compatch_recipes.json`）：
  - 同步重建 **GORA UI+ × Production Method Rework Compat**（Steam 工坊 `3849636501`），完整纳入上述公司面板修复、性能优化与产业格过滤联动。

## [1.4.6] - 2026-12-02

- **全动态公司产业覆盖总览**（`gui/0_gora_companies_panel.gui` 及全 11 国语言 `localization/*/gora_companies_filter_l_*.yml`）：
  - 在公司面板「已设立公司」下方集成可折叠的「产业覆盖总览」网格，通过按需挂载实现折叠或关闭面板时零性能开销。
  - 彻底摆脱原版硬编码建筑清单，基于 `CompaniesPanel.GetAllBuildingTypes` 与 `MakeScopeFlag`/`Scope.GetFlagName` 动态匹配所有产业、公司与特许权覆盖状态，原生支持 Tech & Res、BPM、E&F、PMR 等所有建筑/公司扩展模组。
  - 支持左键/Shift 筛选下方公司、右键建筑菜单、点击左上角徽章直达对应公司、悬停查看已设立/可设立公司明细，以及一键开关“显示已建等级”。
- **独立兼容补丁集中管理区（compatches/）与 Production Method Rework 兼容**：
  - 在仓库内新增 `compatches/` 目录集中管理各 `1.15.*` 独立兼容补丁（`pmr`、`bpm`、`tgr`、`psc`），打包上传 GORA UI+ 主体至 Steam 时自动排除该目录（`tools/publish_steam.py`）。
  - 在 `tools/compatch_recipes.json` 新增 `pmr` 配方并发布独立补丁 **GORA UI+ × Production Method Rework Compat**（Steam 工坊 `3849636501`），完整合并 9 个原版冲突类型与 3 个 GORA 扩展公司类型，同时保留 PMR 0.4.0 机制与 1.15.3 批量操作/筛选功能。
  - 扩展 `tools/compatch.py`（支持 `base: "gora"`、`replace_line`、`replace_substr`、`indent_delta` 及 `audit` 扫描 `compatches/`）并新增独立补丁发布脚本 `tools/publish_compatch_steam.py`。

## [1.4.5] - 2026-12-01

- 全面适配 Victoria 3 `1.15.3 (Ivan-Chai)` 更新：
  - 建筑浏览器（`gui/0_gora_building_browser_panel.gui`）：在标准与紧凑视图中补齐 1.15.3 新增的批量操作行（`building_browser_bulk_actions_line`，支持批量私有化/始终私有化/补贴/自动扩建），并保留 GORA 轻工业/重工业/军工行业筛选。
  - 建造队列（`gui/0_gora_construction_queue.gui`）：将筛选区同步为 1.15.3 新版 `building_browser_filter_line`（地区/建筑组/整合状态/资金来源）并接入清空已筛选队列按钮（`ClearFilteredConstructionQueue`），完整保留 GORA 一键补建与零级基建快捷栏。
  - 市场面板（`gui/00_gora_market_panel.gui`）：恢复原版第 5 页签「海峡」（`straits` / `market_panel_straits_content`）及世界市场贸易空状态提示。
  - 州概览、人口与州建筑面板（`gui/00_mog_bso_ui_state_overview_panel.gui`、`gui/0_gora_states_panel.gui`、`gui/000_gora_states_panel_buildings.gui`、`gui/gora_expanded_building_grid.gui`）：为快捷建造按钮补齐 1.15.3 右键建造数量菜单及提示避让，同步扩展建筑网格私有化按钮可见条件与 1.15.3 文化社区卡片排版。
- 清理冗余/已被原版整合的文件：移除 `gui/00_nuanced_charts_company_panel.gui`（原版已整合，直接继承 1.15.3 公司面板）与完全被 BSO 遮蔽的 `gui/0_gora_state_panel_overview.gui`。
- 在 `reference.md` 补充 GORA UI+ 覆写的全部原版文件清单，并新增 `.gitignore` 忽略本地工具与缓存目录。

## [1.4.4] - 2026-11-30

- 修复市场贸易页出口/进口图表中数量列过窄导致 `K`/`M` 单位被截断为 `...` 的问题：将 6 张市场图表右侧图例区统一由 `144px` 扩宽至 `150px`（单行 `128px` -> `134px`），出口/进口数量列由 `47px` 扩宽至 `62px`（`gui/00_gora_trade_value_chart.gui`、`gui/00_gora_balance_value_chart.gui`、`gui/00_trade_partners_charts.gui`）。
- 重构市场面板顶部摘要栏布局（`gui/00_gora_market_panel.gui`）：将原先挤在顶部拱门标题框内的 5 项统计（结余 / GDP / 贸易顺差 / 贸易能力 / 建造支出）移至分页签下方的独立通栏摘要条（`600px` 全宽 `hbox` + 均分留白 + 竖分隔线 + 硬性 `max_width` 与最小字号约束），恢复顶部国旗与市场名的居中标题，彻底消除后期大数字互相重叠与遮挡返回/星标按钮的问题。
- 补齐全部 11 种语言 `gora_better_market_l_*.yml` 中 `MARKET_GDP` 遗漏的闭合标签 `#!#!`。

## [1.4.3] - 2026-11-29

- 修复社会面板中人口接纳度与文化饼图/树状图（`gui/0_gora_society_panel.gui`）与铜质花边外框之间存在空缝的问题：改用原生 `blockoverride "piechartsize"`（`150×150`）缩放内层图表，实现图表与外框严丝合缝贴合。
- 重构人口列表折叠行与展开行布局（`gui/0_gora_pops_overview.gui`），采用 `hbox + fixedgridbox` 并按场景通过 `DataModelFirst` 精确限数（社会/人口总览完整展示 5 张、建筑劳动力页展示 4 张商品消费卡），彻底消除右边界截断及与激进/效忠派重叠的问题。
- 为市场、Smart Treaties 与 IPG 面板中仅触发回调/空占位的 GUI 动画 `state` 补齐 `alpha = 1`，消除 `error.log` 中的 `pdx_gui_animation_runtime_state.cpp:618` 警告。
- 优化 Trade Partners 世界市场估值缓冲公式（`common/script_values/trade_partners_script_values.txt`），以动态 `goods.base_price` 公式取代原版商品键硬编码，兼容新增或删除原版商品的各类大修且零警告，并恢复上游观察者模式更新节奏。

## [1.4.2] - 2026-11-29

- 内置 Improved ParliamentGraph 升级至 v3.1.1：统一执政/在野等外径哑光珐琅席位圆点并新增 16×16 小圆点专用贴图消除密集格局锯齿；统治者席升级王冠底座徽章；新增真 50 席点阵档位（如普鲁士 50 席直接渲染 50 颗舒展大点）；威斯敏斯特与阶梯大会堂改用分档位精确底图；阶梯大会堂左右 8+8 对称并垂直居中；马蹄形加大四周留白；两院分席拉近左右弧度、区分过半绿/未过半琥珀金语义并补左上标题。
- 精修 IPG 页签与提示框：本国/外国 6 个视图页签选中框统一换为暖古金色九宫格边框并紧贴画布；外国议会页改为打开自动刷新 + 标题栏右侧圆形刷新图标，下方三页签全宽等分；全套 Tooltip 底部增高避让中键锁定提示、提亮顶栏类别标签、修复洪特法英镑图标与全 11 语负号断行，并移除统治者提示框重复利益集团图标。
- 提升外邦面板 Mod 兼容性：外邦议会挂载移至最低优先级的原版同名文件 `gui/country_politics_panel.gui`（如 Improved Domestic Panel `3573737721` 等改外邦面板的 Mod 放在下方即可自动生效），并将 `gui/0_ipg_politics_panel_government_details.gui` 与独立版命名对齐。
- 整合 Victorian Charts（1.0.0）：为饼图与树状图着色器降低对比度、优化维多利亚风格配色质感。
- 内置 Trade Partners 升级至 v0.1.4：市场贸易页新增共享饼图/面积图切换按钮、优化进出口表头提示并补全 11 语本地化。
- 修复建筑劳动力界面（`gui/0_gora_pops_overview.gui`）中激进派/效忠派人数与 Visible Pop Needs 商品消费卡片在折叠行及展开行互相遮挡的问题。

## [1.4.1] - 2026-11-28

- 将军事编队底栏（`gui/0_gora_military_formation_panel.gui`）与军事编队列表（`gui/0_gora_military_panel_formations.gui`）同步至 Victoria 3 1.15.2 原版基线，并完整保留 GORA UI+ 原有性能优化。
- 补回 1.15.2 新增的舰队「自动替换损失舰船」勾选框（位于编队设置中）。
- 移除两个舰队界面中残留的 1.15.0 旧版“编辑任务海域”失效按钮（原版 1.15.2 已移除对应引擎绑定），并同步补回 1.15.2 新增的舰队状态图标、海军任务海域编辑提示条及征召/动员按钮文字边距。

## [1.4.0] - 2026-11-28

- 内置 Improved ParliamentGraph 升级至 3.1 版本：画布左下角新增「议席分配算法」交互选择器，支持 5 套实时算法（哈密顿法、洪特法、圣拉格法、5% 门槛制、多数制加成）以及按权力分配法律与文化传统自动匹配。
- 实现算法 ↔ 三视图席位分布与历史总席位规模全联动：切换算法即时重算「政党结构」「权力结构」「政治倾向」全部席位数、算法后占比与画布圆点，并按历史风味联动总席位规模（多数制 +25%、圣拉格 +10%、哈密顿基准、洪特 -5%、5% 门槛 -15%）及 100/200/300 点阵档位。
- 新增 20+ 国家/政体专属历史议院名称，并全面统一上下院与整体议会语义（权力结构显示上院如英国上议院/美国参议院/普鲁士贵族院/俄国国务会议/大清军机处，政党结构显示下院如英国下议院/众议院/帝国议会/国家杜马/资政院，政治倾向显示整体议会名），配自定义上下院徽章图标。
- 外交国家政治页新增按需计算的「外国议会」视图（支持政党结构、权力结构与政治倾向三页签，零后台 AI 性能开销）；新增单席位近 5 届席位趋势记录、3D 搪瓷圆点高光质感，并将全部法律与政治概念术语直接对齐维多利亚 3 原版官方本地化。
- 为本国与外国议会面板的全部视图页签按钮（政党结构、权力结构、政治倾向）及折叠/展开按钮补充全 11 国语言悬停提示。

## [1.3.0] - 2026-11-28

- 内置 Improved ParliamentGraph 全面升级至 3.0 大版本：新增 5 大历史议会形态（威斯敏斯特对座式、两院分席、马蹄形、阶梯大会堂、经典半圆），支持按政体法律与文化传统自动匹配（英国/英裔加拿大系 -> 威斯敏斯特、总统共和 -> 两院分席、委员会/一党制 -> 大会堂、澳大利亚与其余君主立宪 -> 马蹄形），画布右下角提供紧凑弹出选择器及全套原版徽章条件说明提示框。
- 新增 50–650 席动态议会规模（随权力分配法律、已整合州数与政治活跃人口比例演化），自动匹配 100/200/300 三档点阵密度，并采用哈密顿最大余数法精确分配席位。
- 全面重做 4 个议会主提示框：原版徽章标题栏、多色比例堆叠进度条（政党结构附带 50% 过半基准线）、执政/在野原生图标分组斑马纹对齐表格（权力结构含支持度、政治倾向含人口与政治中立底栏、政党结构含成员集团图标条）。
- 支持画布单席位圆点悬停提示、执政阵营金色外环与国家元首主位、无选举自动回退权力结构，以及政府改组即时刷新，完整覆盖全部 11 种官方语言。

## [1.2.2] - 2026-11-26

- 修复人口列表展开行中生活水平文字向上溢出并遮挡右侧工作场所按钮与建筑图标的问题（调整 `gui/0_gora_pops_overview.gui` 下半区容器高度以完整容纳生活水平行与商品消费图标，并补充商品图标间距）。

## [1.2.1] - 2026-11-26

- 内政镜头法令州列表新增列标题点击排序功能（支持人口、GDP、生活水平、农民数升降序切换与排序箭头显示）；基于每国独立变量列表排序，联机安全并完整保留原有筛选器与法令颁布/移除操作。
- 新增内建软兼容占位机制（gui/z_gora_compat_placeholders.gui），并在国家面板与州概览面板原生接入 Economic and Financial Mod (E&F) 货币面板挂载点（未装 E&F 时零报错、零界面残留）。
- 新增自动化大修兼容工具链（tools/compatch.py、tools/compatch_recipes.json）并完善 README.md，说明 GUI 文件优先级规则、软兼容写法以及扫描/自动构建/体检兼容补丁流程。

## [1.2.0] - 2026-11-26

- 整合 Reorder Research Queue: drag & drop techs（v0.10）：科技树面板支持拖拽调整研究队列顺序与队列溢出展开行，同时保留“最近完成科研”显示并附带 11 国语言本地化。
- 整合 Improved Ship Icons 的 22 张带阶数标识舰船剪影图标（仅纯贴图替换，不改动原版舰船分类与数值文件，确保与海军及大型模组兼容）。
- 将内置的 Smart Treaties 从 0.12 升级至 0.14：新增亏损商品贸易条约提醒，并在市场“贸易”页与商品详情面板加入可折叠的最佳贸易伙伴推荐栏。
- 提升市场面板与商品面板 GUI 文件优先级至 00_ 前缀，避免误同时订阅独立版 Smart Treaties、Trade Partners 等 00_ 模组时截胡市场外框导致商品图标被裁切。

## [1.1.1] - 2026-11-22

- 修复人口总览界面阶层卡片中的生活水平与 Victoria 3 1.15 新顶部插图错位的问题。
