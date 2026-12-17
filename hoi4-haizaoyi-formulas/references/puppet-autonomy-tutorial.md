《钢铁雄心4》傀儡国（自治状态）代码全面整理与编写教程
本文档基于 Paradox Script 引擎底层逻辑，结合原版 21 种自治状态（傀儡国）代码及详细注释，为您提供最严谨、最全面的傀儡国代码整理与编写规范。所有代码均严格遵循大括号紧随键名、制表符长度 4（本地化 2）的排版标准。
一、 核心键值与执行效果深度解析
在编写 autonomy_state 时，必须深刻理解以下核心键值的底层执行效果。此处结合 nsb_personal_union 等原版代码的注释进行精准校正与扩充。
1. 基础属性控制
id：自治状态的唯一标识符（如 autonomy_puppet）。
default：布尔值。若为 yes，当释放傀儡国未指定具体状态时，引擎默认使用此状态。
is_puppet：布尔值。若为 yes，该国在底层被判定为“傀儡国”，外交被接管，无法加入阵营；若为 no（如 autonomy_wtt_imperial_subject），则保留部分独立外交权。
use_overlord_color：布尔值。若为 yes，该国在地图和 UI 上将使用宗主国的颜色渲染。
min_freedom_level：最低自由度阈值（0.0 到 1.0）。当附属国的自治度分数低于此值时，引擎会强制将其降级。
manpower_influence：人力影响系数（0.0 到 1.0）。决定宗主国对该附属国人力池的“渗透率”。1.0 时人力完全并入宗主国计算。
2. 底层规则限制 (rule)
直接修改附属国的底层行为逻辑，锁死或开放特定 UI 按钮。
rule = {
    desc = "RULE_DESC_IS_A_SUBJECT" # 规则描述的本地化键
    can_not_declare_war = yes        # 锁死宣战按钮
    can_decline_call_to_war = no     # 是否可拒绝宗主国的参战呼叫
    units_deployed_to_overlord = yes # 允许宗主国无需通行权直接在附属国领土部署部队
    can_be_spymaster = no            # 禁止成为阵营情报主管
    contributes_operatives = no      # 是否向阵营贡献特工
    can_create_collaboration_government = no # 禁止建立合作政府
}
3. 国家修正 (modifier)
在此块内添加的修正，将永久作用于处于该自治状态的附属国。以下为常见修正的精准执行效果：
modifier = {
    autonomy_manpower_share = 0.9              # 附属国人力转化为宗主国人力的比例（0.0-1.0）
    can_master_build_for_us = 1                # 允许宗主国在附属国领土上代为建造建筑（1为开启，0为关闭）
    extra_trade_to_overlord_factor = 1.0       # 向宗主国输出的贸易量额外增加比例（1.0即增加100%）
    overlord_trade_cost_factor = -0.9          # 宗主国向附属国采购资源的成本降低比例（-0.9即降低90%）
    cic_to_overlord_factor = 0.25              # 附属国民用工厂产出转移给宗主国的比例
    mic_to_overlord_factor = 0.75              # 附属国军用工厂产出转移给宗主国的比例
    peace_score_ratio_transferred_to_overlord = 0.2 # 和平会议中，附属国获得的分数转移给宗主国的比例
    lend_lease_tension_with_overlord = -0.40   # 与宗主国进行租借法案时，产生的战争紧张度降低值
    research_sharing_per_country_bonus_factor = -0.5 # 阵营内科研共享加成的修正系数
    faction_influence_contribution_factor = -0.75    # 对阵营领袖影响力的贡献系数修正
    license_subject_master_purchase_cost = -1  # 附属国向宗主国购买生产许可的成本修正（-1即免费）
    master_ideology_drift = 0.3                # 宗主国意识形态向附属国漂移的速度修正
    autonomy_gain_global_factor = -0.3         # 全局自治度获取速度的修正系数
}
4. AI 行为与允许条件
ai_subject_wants_higher / ai_overlord_wants_lower：AI 渴望升级/降级的权重因子。
ai_overlord_wants_garrison：AI 宗主国是否渴望在附属国驻扎卫戍部队。
allowed：决定哪些国家有资格被设置为该自治状态。通常用于限制 DLC、意识形态或特定国家标签。
can_take_level / can_lose_level：当自治度分数触及边界时，检查此条件。满足则允许升级/降级，不满足则锁死在当前等级。
二、 标准代码模板与排版规范
以下为符合 HOI4 引擎 1.14+ 标准的自治状态定义模板。请严格注意：大括号必须紧随等号之后，内部采用 4 个空格（制表符长度 4）缩进。
autonomy_state = {
    id = autonomy_custom_example
    default = no
    is_puppet = yes
    use_overlord_color = no
    min_freedom_level = 0.4
    manpower_influence = 0.5
    
    rule = {
        desc = "RULE_DESC_IS_A_SUBJECT"
        can_not_declare_war = yes
        can_decline_call_to_war = no
        units_deployed_to_overlord = no
        can_be_spymaster = no
        contributes_operatives = no
        can_create_collaboration_government = no
    }
    
    modifier = {
        autonomy_manpower_share = 0.5
        can_master_build_for_us = 1
        extra_trade_to_overlord_factor = 0.5
        overlord_trade_cost_factor = -0.5
        peace_score_ratio_transferred_to_overlord = 0.1
        lend_lease_tension_with_overlord = -0.3
    }
    
    ai_subject_wants_higher = {
        factor = 1.0
    }
    
    ai_overlord_wants_lower = {
        factor = 1.0
    }
    
    ai_overlord_wants_garrison = {
        always = no
    }
    
    allowed = {
        has_dlc = "Together for Victory"
        OVERLORD = { 
            has_government = fascism 
        }
    }
    
    can_take_level = {
        # 当自治度上升到此等级阈值时，检查此条件。满足则升级。
        has_autonomy_score > 50
    }
    
    can_lose_level = {
        # 当自治度下降到此等级阈值以下时，检查此条件。满足则降级。
        always = yes
    }
}
四、 动态控制傀儡国的效果代码
在决议、事件或国策中，您需要使用以下标准代码来实际改变国家的傀儡状态。
1. 释放并设置为特定傀儡国
# 释放某国为傀儡，并直接指定自治状态
release_puppet = {
	target = TAG
	autonomy_state = autonomy_corporate_vassal
}
2. 更改现有附属国的自治等级
# 将目标国家的自治状态更改为指定等级
set_autonomy = {
	target = TAG
	autonomy_state = autonomy_integrated_puppet
}
# 增加自治度分数。如果分数超过了 min_freedom_level 的阈值，
# 引擎会自动检测 can_take_level，满足则自动升级。
add_autonomy_score = {
	target = TAG
	value = 100
}
五、 本地化规范 (YML)
若需为自定义的傀儡国添加本地化文本，请严格遵循制表符长度:2的缩进规范，并确保键名与 id 对应。
l_simp_chinese:
	autonomy_corporate_vassal: "企业财阀附庸"
	autonomy_corporate_vassal_desc: "该国已被跨国财阀深度渗透，其经济命脉完全由宗主国的董事会控制。"
	RULE_DESC_IS_A_SUBJECT: "该国是一个附属国，其外交和军事政策受到宗主国的严格限制。"