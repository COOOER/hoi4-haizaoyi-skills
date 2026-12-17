#阵营模板

## 创建阵营的效果写法

在国策/决议/事件里用 `create_faction_from_template` 创建阵营：

```pdx
# 先允许创建阵营
set_rule = { can_create_factions = yes }

# 给阵营初始主动权
add_faction_initiative = 1

# 创建阵营并自动加入
create_faction_from_template = {
    template = faction_template_yyi_com       # 模板ID（在common/faction_templates/里定义的）
    name = YYI_faction_comrenmingzhenxian     # 阵营显示名（本地化key，覆盖模板默认名）
    icon = GFX_faction_logo_eu                # 阵营图标（可选，不写用模板默认图标）
    #color = rgb { 0 255 255 }               # 可选，自定义阵营颜色
}

# 也可以手动拉其他国家进来
add_to_faction = FROM
```

### 参数说明

| 参数 | 必需 | 说明 |
|------|------|------|
| `template` | 是 | 引用的阵营模板ID |
| `name` | 否 | 阵营名本地化key，不写用模板默认名 |
| `icon` | 否 | 图标GFX名，不写用模板默认图标 |
| `color` | 否 | 自定义阵营颜色，`rgb { R G B }` |

---

#阵营模板定义
阵营模板，以美联邦为例
faction_template_usa_commonwealth = {	#模板名，国策、决议、事件、国家文档创建阵营皆指定于此
	name = usa_commonwealth_faction	#阵营名字
	icon = GFX_faction_logo_generic_17	#阵营图标
	manifest = faction_manifest_defense_of_democracy #阵营宣言
	can_leader_join_other_factions = yes/no	#领导者可以加入其他派系吗
	visible = {
		always = no #此模板显示条件，也就是对玩家有用，能显示模板你才能创建此阵营。可通用模板、特定国策解锁、特定条件解锁等。
	}

	goals = {
		#短期目标
		faction_goal_building_up_guam  #扩建关岛海军基地。开始时不为空是可以接受的

		#中期目标
		faction_goal_industrial_expansion  #工业扩张
		
		#长期目标
		faction_goal_contain_japanese_expansion_asis   #橙色战争计划授予/解锁
	}

	default_rules = { #阵营规则
		#谁可以加入阵营？
		joining_rule_puppets_only #仅拥有附属国

		#我们何时可以宣战？
		war_declaration_generated_tension_25 #目标国家已产生至少25%全球紧张度
		war_declaration_threat_75 #全球紧张度至少75%

		#我们的领导者何时可以更换？
		change_leader_rule_industry	#成员国在工业上超过阵营领袖
		change_leader_rule_manpower	#成员国在兵力上超过阵营领袖
		change_leader_rule_manifest_below_35 #阵营章程履行进度低于35%
	}	
}





一、 阵营规则 (Faction Rules)
阵营规则决定了阵营的内部运作机制，涵盖了从成员准入、宣战限制到和谈分配的全套底层逻辑。
1. 开除成员规则 (Dismissal Rules)
dismissal_rule_world_tension = 有威胁的国家 - 自动开除增加世界紧张度的成员。
dismissal_rule_offensive_war = 自行发动战争的国家 - 自动开除无盟友支持的进攻战成员。
dismissal_rule_ideology_not_democratic = 非民主主义国家 - 民主阵营开除非民主成员。
dismissal_rule_ideology_not_communism = 非共产主义国家 - 共产阵营开除非共产成员。
dismissal_rule_ideology_communist = 共产主义国家 - 非共产阵营开除共产主义成员。
dismissal_rule_ideology_fascist = 法西斯国家 - 非法西斯阵营开除法西斯成员。
dismissal_rule_ideology_democratic = 民主国家 - 非民主阵营开除民主主义成员。
2. 更换领袖规则 (Change Leader Rules)
change_leader_rule_manifest_below_35 = 阵营章程履行进度低于35% - 章程完成度极低时触发更换领袖。
change_leader_rule_never = 不可更换领导者 - 阻止更换领袖（附带科研共享和投降界限惩罚）。
change_leader_rule_manpower = 成员国在兵力上超过阵营领袖 - 拥有庞大人力的成员可申请成为领袖。
change_leader_rule_industry = 成员国在工业上超过阵营领袖 - 拥有庞大工业的成员可申请成为领袖。
change_leader_rule_influence = 成员国在影响力上超过阵营领袖 - 拥有足够阵营影响力的成员可申请成为领袖。
3. 加入规则 (Joining Rules)
joining_rule_all_the_world = 全世界 - 无地域限制。
joining_rule_same_continent_only = 仅限同一大陆的国家 - 限制同洲国家加入。
joining_rule_africa_only = 仅限非洲国家
joining_rule_americas_only = 仅限美洲国家
joining_rule_asia_only = 亚洲国家
joining_rule_asia_pacific_ocenania_only = 亚洲及大洋洲国家
joining_rule_nordics_only = 北欧国家
joining_rule_baltics_only = 波罗的海国家
joining_rule_balkans_only = 巴尔干国家
joining_rule_hispanic_only = 西班牙裔国家
joining_rule_islamic_only = 伊斯兰国家
joining_rule_neighbors_only = 仅相邻国家
joining_rule_same_ideology = 仅与阵营领袖意识形态相同
joining_rule_support_percentage = 与阵营成员意识形态相同
joining_rule_fascist_only = 仅法西斯主义
joining_rule_communist_only = 仅限共产主义国家
joining_rule_non_fascist = 仅非法西斯国家
joining_rule_non_democratic = 仅非民主主义
joining_rule_non_communist = 仅非共产主义
joining_rule_democratic_non_aligned = 民主或非结盟国家
joining_rule_puppets_only = 仅拥有附属国
joining_rule_has_no_war = 处于和平状态的国家
joining_rule_has_no_offensive_war = 未参与进攻性战争的国家
joining_rule_no_war_restriction = 无战争限制
4. 宣战与正当化规则 (War Declaration & Wargoal Rules)
war_declaration_rule_any_country = 任意国家 - 无宣战限制。
war_declaration_rule_independent_countries_only = 发动战争的国家是独立的
war_declaration_rule_faction_leader_only = 发动战争的国家是阵营领导者
war_declaration_rule_major_only = 发动战争的国家被认为是主要国家
war_declaration_generated_tension_10 = 目标国家已产生至少10%全球紧张度
war_declaration_generated_tension_25 = 目标国家已产生至少25%全球紧张度
war_declaration_threat_25 = 全球紧张度至少25%
war_declaration_threat_50 = 全球紧张度至少50%
war_declaration_threat_75 = 全球紧张度至少75%
generate_wargoal_threat_reduction_20 = 正当化战争目标的紧张度减少20%
generate_wargoal_threat_reduction_40 = 正当化战争目标的紧张度减少40%
5. 召唤参战与保证规则 (Call to War & Guarantee Rules)
call_to_war_rule_faction_leader_only = 仅阵营领导者 - 仅领袖可召唤成员参战。
call_to_war_rule_major_only = 仅主要国家 - 仅主要强国可召唤成员参战。
call_to_war_rule_independent_only = 仅限独立国家 - 仅非附属国可召唤参战。
guarantee_threat_reduction_15 = 保障独立的紧张度减少15% - 降低保证他国的紧张度限制。
guarantee_threat_reduction_40 = 保障独立的紧张度减少40% - 大幅降低保证他国的紧张度限制。
6. 和谈行动规则 (Peace Conference Rules)
faction_peace_rule_conquest_focus = 扩大我国领土 - 和谈时优先夺取领土。
faction_peace_rule_liberation_focus = 解放他国 - 和谈时优先解放核心领土。
faction_peace_rule_puppeting_focus = 扶植傀儡 - 和谈时优先建立傀儡国。
faction_peace_rule_no_puppeting = 劝阻扶植傀儡 - 提高傀儡和谈行动花费。
faction_peace_take_claimed_focus = 收复我们的宣称 - 优先获取宣称地区。
faction_peace_rule_ideology_focus = 扩大我们的意识形态 - 优先强制改变政府。
7. 人力贡献与其他规则 (Manpower & Misc Rules)
manpower_contribution_disabled = 无驻军支援要求 - 不向阵营驻军池贡献人力。
manpower_contribution_small = 有限驻军要求 - 贡献少量每月人力增量。
manpower_contribution_medium = 中等驻军要求 - 贡献中等每月人力增量。
manpower_contribution_high = 高度驻军要求 - 贡献大量每月人力增量。
government_in_exile_allowed = 可接纳流亡政府 - 允许阵营成员接纳流亡政府。
government_in_exile_not_allowed = 禁止流亡政府 - 禁止接纳流亡政府。
goals_only_faction_leader = 阵营领袖决定目标 - 仅领袖有权设定和推进阵营目标。
二、 阵营宣言 / 纲领 (Faction Manifests)
faction_manifest_defense_of_democracy = 捍卫民主 - 提升民主漂移，允许保证他国意识形态。
faction_manifest_defense_of_democracy_allies = 捍卫民主（同盟国版） - 同上，额外降低保证他国的政治点数成本。
faction_manifest_containment_of_communism = 遏制全球共产主义 - 降低全球共产主义漂移，降低制造战争目标的紧张度限制。
faction_manifest_suppress_regional_fascism = 反法西斯主义 - 降低本大洲法西斯漂移，提升战争支持度。
faction_manifest_suppress_regional_communism = 在[ROOT.GetCountryContinent]打压共产主义 - 降低本大洲共产主义漂移，提升战争支持度。
faction_manifest_suppress_regional_democracy = 打压民主主义 - 降低本大洲民主主义漂移，提升战争支持度。
faction_manifest_regional_expansionism = 在[ROOT.GetCountryContinent]的扩张 - 提升稳定度，降低制造战争目标的紧张度限制，增加非核心人力。
faction_manifest_conquest_of_territory = 征服与统治 - 增加非核心人力，降低制造战争目标的紧张度限制。
faction_manifest_spread_of_communism = 世界革命 - 提升全球共产主义漂移，增加征兵和稳定度。
faction_manifest_strength_in_unity = 团结就是力量 - 提升政治点数获取和贸易好感度。
faction_manifest_protector_of_peace = 和平守护者 - 提升建设速度和贸易好感度。
faction_manifest_african_domination = 非洲主导权 - 提升稳定度和核心领土防御。
faction_manifest_pan_americanism = 泛美主义 - 提升稳定度、战争支持度和核心领土防御。
faction_manifest_european_dominance = 确立欧陆霸权 - 提升稳定度、战争支持度和核心领土防御。
faction_manifest_asian_dominance = 确立亚洲霸权 - 提升稳定度、战争支持度和核心领土防御。
faction_manifest_middle_east_dominance = 掌控中东 - 提升稳定度、战争支持度和核心领土防御。
faction_manifest_between_the_seas = 海间主义 - 提升稳定度、战争支持度和核心领土防御（波兰专属）。
faction_manifest_little_entente = 执行巴黎和会条约 - 提升稳定度、战争支持度和核心领土防御（小协约国）。
faction_manifest_suppress_asian_communism = 镇压亚洲共产主义 - 降低亚洲共产主义漂移，增加政治点数。
faction_manifest_strategic_resource_control = 战略资源控制 - 提升工厂与船坞产出，增加建设速度。
faction_manifest_balkan_control = 巴尔干安全 - 提升稳定度、战争支持度和核心领土防御。
faction_manifest_african_decolonization = 非洲去殖民化 - 提升政治点数和战争支持度。
faction_manifest_habsburg_hegemony = 哈布斯堡霸权 - 提升稳定度、战争支持度和核心领土防御。
faction_manifest_amerindian_liberation = 解放美洲原住民 - 提升战争支持度、征兵和核心领土攻防。
faction_manifest_islamic_brotherhood = 伊斯兰兄弟会 - 提升政治点数和核心领土攻防。
faction_manifest_baltic_security = 保护波罗的海 - 提升对主要国家的攻防突破，增加占领区顺从度。
faction_manifest_nordic_defence = 防御北欧 - 提升对主要国家的攻防突破，增加占领区顺从度。
faction_manifest_mare_nostrum = 我们的海 - 提升战争支持度和核心领土攻防（意大利专属）。
faction_manifest_pax_romana = 罗马治世 - 提升战争支持度和占领区顺从度。
faction_manifest_security_through_expansion = 通过扩张获得安全 - 提升战争稳定度、共产主义漂移和保证能力。
faction_manifest_an_iron_curtain = 一道铁幕 - 增加傀儡国资源/工厂上交比例，降低自治度，提升共产主义漂移。
三、 短期目标 (Short-term Goals)
阵营建设与内政
faction_goal_one_germany = 统一德意志各邦 - 吞并奥地利，提供稳定度和阵营主动权。
faction_goal_building_up_guam = 扩建关岛海军基地 - 提升关岛海军基地等级，提供战争支持度。
faction_goal_unlock_research = 制定联合研究计划 - 阵营成员研究一定数量科技后解锁阵营科研共享。
faction_goal_unlock_military = 建立联合指挥架构 - 阵营成员拥有一定数量部队后解锁阵营军事共享。
faction_goal_production_quotas = 达到生产配额 - 阵营储备大量步兵/火炮/支援装备，提供政治点数。
faction_goal_stall_the_fascist_threat = 遏制法西斯主义威胁 - 维持西班牙内战或确保共和军胜利，提供陆军经验。
faction_goal_growing_the_faction = 扩张阵营 - 阵营成员达到5个，提供阵营威望。
faction_goal_spy_master = 任命一名间谍主管 - 阵营成员建立情报机构并升级，提供情报网络加成。
faction_goal_convoy_sufficiency = 扩充船队 - 阵营拥有1000艘以上运输船，提供海军经验。
faction_goal_ensure_military_r_d = 建设军事研发设施 - 阵营控制拥有陆/海/空军试验场的地区，提供科学家经验。
faction_goal_military_infrastructure = 建设军事基础设施 - 减少阵营边境低基建（<4）省份数量，提供陆军经验。
faction_goal_a_great_fortress = 修筑更坚固的防御工事 - 阵营拥有大量堡垒或解锁高级堡垒科技，提供“威慑”国民精神。
faction_goal_preemptive_strike_on_fascism = 先发制人打击法西斯主义 - 阵营对法西斯国家发动进攻战，提供战争支持度。
faction_goal_war_on_communism = 对共产主义宣战 - 阵营与同大洲的共产主义国家交战，提供战争支持度。
faction_goal_war_on_democracy = 对民主主义宣战 - 阵营与同大洲的民主国家交战，提供战争支持度。
faction_goal_an_armored_fist = 扩充我们的装甲部队 - 阵营拥有50个以上装甲部队，提供装甲将领特质。
faction_goal_an_infantry_army = 扩充我们的步兵部队 - 阵营拥有250个以上步兵部队，提供步兵将领特质。
全球战略资源开发 (Develop)
faction_goal_develop_mexican_oil = 开发墨西哥石油
faction_goal_develop_curacao_oil = 开发库拉索石油
faction_goal_develop_venezuelan_oil = 开发委内瑞拉石油
faction_goal_develop_guyanan_bauxite = 开发圭亚那铝土矿
faction_goal_develop_suriname_bauxite = 开发苏里南铝土矿
faction_goal_develop_lappland_metals = 开发拉普兰金属资源
faction_goal_develop_ploiesti_oil_fields = 开发普洛耶什蒂油田
faction_goal_develop_baku_oil_fields = 开发巴库油田
faction_goal_develop_iraqi_oil = 开发伊拉克石油
faction_goal_develop_persian_oil = 开发波斯石油
faction_goal_develop_malayan_riches = 开发马来资源
faction_goal_develop_indonesian_riches = 开发印尼资源
全球战略基地扩建与设防 (Expand/Fortify)
faction_goal_expand_newfoundland_bases = 扩建纽芬兰基地
faction_goal_expand_bermuda_bases = 扩建百慕大基地
faction_goal_expand_bahamas_bases = 扩建巴哈马基地
faction_goal_fortify_panama_canal = 加强巴拿马运河
faction_goal_expand_trinidad_bases = 扩建特立尼达基地
faction_goal_expand_azores_bases = 扩建亚速尔基地
faction_goal_expand_iceland_bases = 扩建冰岛基地
faction_goal_expand_faroese_bases = 扩建法罗群岛基地
faction_goal_expand_narvik_bases = 扩建纳尔维克基地
faction_goal_fortify_danish_belts = 巩固丹属贝尔特海峡
faction_goal_fortify_gibraltar = 巩固直布罗陀海峡
faction_goal_expand_maltese_bases = 扩建马耳他基地
faction_goal_expand_cretan_bases = 扩建克里特基地
faction_goal_expand_cypriot_bases = 扩建塞浦路斯基地
faction_goal_fortify_bosporus = 巩固博斯普鲁斯海峡
faction_goal_fortify_dardanelles = 加固达达尼尔海峡
faction_goal_fortify_suez_canal = 巩固苏伊士运河
faction_goal_expand_gulf_of_aden_bases = 扩建亚丁湾基地
faction_goal_fortify_strait_of_hormuz = 巩固霍尔木兹海峡
faction_goal_expand_ceylonese_bases = 扩建锡兰基地
faction_goal_expand_singapore_naval_base = 扩建新加坡海军基地
faction_goal_fortify_manila_bay = 加固马尼拉湾
faction_goal_expand_caroline_islands_bases = 扩建加罗林群岛基地
faction_goal_expand_guadalcanal_bases = 扩建瓜达尔卡纳尔基地
faction_goal_expand_wake_island_bases = 扩建威克岛基地
faction_goal_expand_midway_island_bases = 扩建中途岛基地
四、 中期目标 (Medium-term Goals)
地缘与战略征服
faction_goal_undo_versailles = 为《凡尔赛条约》复仇 - 德国拥兵百万并控制莱茵兰/但泽等，解除非军事区。
faction_goal_secure_european_continent = 建立欧洲堡垒 - 击败或吞并欧洲大陆大部分国家。
faction_goal_secure_north_africa = 保障北非安全 - 控制苏伊士、的黎波里、马耳他及直布罗陀等。
faction_goal_high_seas_fleet = 扩充主力舰队 - 阵营拥有20艘以上主力舰并参与世界大战。
faction_goal_the_arteries_of_trade = 保护贸易命脉 - 控制全球10个以上关键海上贸易航线海域。
faction_goal_imperial_glory = 保卫帝国重要资产 - 控制新加坡、直布罗陀、马耳他等关键殖民据点。
faction_goal_guardians_of_peace = 维护全球和平 - 在1939年前保持阵营无战事（民主/中立）。
faction_goal_indifference_is_a_threat = 漠视即威胁 - 减少欧洲非结盟国家数量，提供政治点数。
faction_goal_undoing_brest_litowsk = 为《布列斯特-立托夫斯克条约》复仇 - 吞并或结盟波罗的海、波兰、芬兰。
faction_goal_the_two_seas = 在波罗的海与黑海建立影响 - 控制波罗的海和黑海制海权及海军基地。
faction_goal_a_large_faction = 邀请更多国家加入我们的阵营 - 阵营成员超过10个。
兵种与工业建设
faction_goal_marine_corps = 建立海军陆战队 - 阵营拥有30个以上两栖部队，提供【两栖突袭】将领特质。
faction_goal_airborne_corps = 组建空降部队 - 阵营拥有30个以上伞兵部队，提供【突击队】将领特质。
faction_goal_mountaineer_corps = 组建山地作战部队 - 阵营拥有30个以上山地部队，提供【山地专家】将领特质。
faction_goal_submarine_force = 扩大潜艇舰队 - 阵营拥有100艘以上潜艇，提供【海狼】将领特质。
faction_goal_convoy_escort_force = 护航跨洋商队 - 阵营拥有100艘以上护航舰，提供【舰队保护者】将领特质。
faction_goal_air_superiority = 维持制空权 - 阵营拥有1000架以上战斗机。
faction_goal_industrial_expansion = 工业扩张 - 阵营拥有150座以上民用工厂。
faction_goal_industrial_research = 研究高级建筑科技 - 阵营成员全部解锁4级建筑科技。
faction_goal_a_military_base = 扩建军事工业 - 阵营拥有150座以上军用工厂。
faction_goal_aggressive_defense = 对侵略者造成损害 - 阵营在防御战中造成25万以上敌军伤亡。
全球战略资源控制 (Control)
faction_goal_control_mexican_oil = 控制墨西哥石油
faction_goal_control_curacao_oil = 控制库拉索石油
faction_goal_control_venezuelan_oil = 控制委内瑞拉石油
faction_goal_control_guyanan_bauxite = 控制圭亚那铝土矿
faction_goal_control_suriname_bauxite = 控制苏里南铝土矿
faction_goal_control_lappland_metals = 控制拉普兰金属
faction_goal_control_ploiesti_oil_fields = 控制普洛耶什蒂油田
faction_goal_control_baku_oil_fields = 控制巴库油田
faction_goal_control_iraqi_oil = 控制伊拉克石油
faction_goal_control_persian_oil = 控制波斯石油
faction_goal_control_malayan_riches = 控制马来亚财富
faction_goal_control_indonesian_riches = 控制印度尼西亚财富
全球战略基地控制 (Control)
faction_goal_control_newfoundland_bases = 控制纽芬兰基地
faction_goal_control_bermuda = 控制百慕大
faction_goal_control_bahamas_bases = 控制巴哈马基地
faction_goal_control_panama_canal = 控制巴拿马运河
faction_goal_control_trinidad = 控制特立尼达
faction_goal_control_azores = 控制亚速尔
faction_goal_control_iceland = 控制冰岛
faction_goal_control_faroe_islands = 控制法罗群岛
faction_goal_control_narvik = 控制纳尔维克
faction_goal_control_danish_belts = 控制丹麦贝尔特海峡
faction_goal_control_brittany_bases = 控制布列塔尼基地
faction_goal_control_gibraltar = 控制直布罗陀
faction_goal_control_malta = 控制马耳他
faction_goal_control_crete = 控制克里特
faction_goal_control_cyprus = 控制塞浦路斯
faction_goal_control_bosporus = 控制博斯普鲁斯海峡
faction_goal_control_dardanelles = 控制达达尼尔海峡
faction_goal_control_suez_canal = 控制苏伊士运河
faction_goal_control_gulf_of_aden_bases = 控制亚丁湾基地
faction_goal_control_strait_of_hormuz = 控制霍尔木兹海峡
faction_goal_control_ceylon = 控制锡兰
faction_goal_control_singapore = 控制新加坡
faction_goal_control_manila = 控制马尼拉
faction_goal_control_caroline_islands = 控制加罗林群岛
faction_goal_control_guadalcanal = 控制瓜达尔卡纳尔
faction_goal_control_wake_island = 控制威克岛
faction_goal_control_midway_island = 控制中途岛
faction_goal_control_hawaii = 控制夏威夷
faction_goal_control_attu_island = 控制阿图岛
五、 长期目标 (Long-term Goals)
faction_goal_resource_control = 确保战略资源 - 阵营控制海量全球战略资源（油/煤/橡胶/铝/铬/钨），提供政治点数。
faction_goal_eastern_european_security = 东欧安保 - 吞并或结盟东欧诸国，提供大量政治点数。
faction_goal_eliminate_the_twin_threats = 避免两线作战 - 消灭或结盟苏德，提供大量政治点数。
faction_goal_disarm_aggression_central_powers = 削弱侵略国 - 民主化或消灭德奥匈保，提供大量政治点数。
faction_goal_rule_the_waves = 统治海洋 - 阵营拥有60艘以上主力舰且海军实力碾压，提供海军经验、科技加成及将领特质。
faction_goal_strategic_bombing_campaign = 持续战略轰炸战役 - 阵营拥有200架以上战略轰炸机并持续轰炸敌国核心，提供空军经验和战争支持度。
faction_goal_liberate_territory = 解放国土 - 收复阵营成员的所有核心领土，提供稳定度。
faction_goal_great_offensive = 发动大规模攻势 - 占领敌国核心领土，提供战争支持度。
faction_goal_defeating_our_enemies = 赢得战争 - 阵营成员赢得和平会议（成为胜利者），提供战争支持度。
faction_goal_industrial_domination = 扩建民用工业 - 阵营总工厂数突破1000座，提供阵营主动权。
faction_goal_the_atomic_race = 制造第一颗原子弹 - 阵营成员率先研发出核武器（特种科技），提供核物理突破进度。
faction_goal_defeat_of_communism = 击败共产主义 - 清除本大洲的共产主义势力，降低共产主义支持率。
faction_goal_defeat_of_fascism = 消灭法西斯势力 - 清除本大洲的法西斯势力，降低法西斯支持率。
faction_goal_defeat_of_anti_fascists = 在本大洲传播法西斯主义 - 清除本大洲的民主/共产势力，增加法西斯支持率。
faction_goal_defeat_of_anti_communists = 消灭反动势力 - 清除本大洲的民主/法西斯势力，增加共产主义支持率。
faction_goal_the_red_tide = 扩充红军 - 阵营部署庞大人力（300万以上），提供陆军经验和影响力。
