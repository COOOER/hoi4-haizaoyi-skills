# 钢铁雄心 4 AI 策略大全（原版完整整理版）
截止1.17.*，基于原版ai_strategy文件整理
---

## 一、外交与国际关系类

### 联盟与阵营
```
alliance = 与指定国家结盟          # 若双方意识形态冲突，高正值可防止AI退出阵营
antagonize = 敌视指定国家          # 使外交AI对目标国更敌意，拒绝大多数外交行动
befriend = 友好指定国家            # 使外交AI对目标国更友好，接受大多数外交行动
protect = 保护指定国家            # 保证其独立或加入同一阵营，负值则拒绝保证
support = 支援指定国家            # 通过租借、志愿军、远征军等方式支援盟友
contain = 遏制指定国家            # AI将试图遏制目标国，保护任何其试图对抗或入侵的国家
```

### 战争与征服
```
conquer = 征服指定国家            # 鼓励军事AI征服目标国，常与avoid_starting_wars叠加
consider_weak = 轻视指定国家      # 使AI认为目标国较弱，减少宣战或结盟的犹豫
declare_war = 对指定国家宣战      # 若已存在战争目标，AI将对其宣战
prepare_for_war = 对指定国家备战    # 促使AI提前计划攻击，将部队调往目标国边境
invade = 海上入侵指定国家         # 影响AI对目标国发动海上入侵的行为，负值则完全避免
avoid_starting_wars = 避免主动开战  # 降低AI主动发动战争的意愿，常用于和平时期
```

### 外交行动控制
```
diplo_action_acceptance = 外交行动接受度  # 修改接受特定外交行动的倾向，用target定义目标行动
diplo_action_desire = 外交行动欲望        # 修改向特定国家发起外交行动的欲望，用target定义目标行动
dont_join_wars_with = 参战回避           # 使AI不太可能与特定国家一起对抗另一国家
ignore = 忽视指定国家                   # 使AI倾向于不太可能接受或希望该国采取任何外交行动
ignore_claim = 忽略对指定国家的领土主张   # 使AI忽略对目标国的任何领土主张
asking_foreign_garrison = 请求外国驻军     # 请求特定国家派遣人力完成驻军任务
influence = 影响力倾向                   # 修改对特定国家施加影响力的倾向
send_lend_lease_desire = 租借法案倾向     # 修改向指定国家发送租借法案的倾向
send_volunteers_desire = 志愿军派遣倾向   # 修改向指定国家发送志愿军的倾向
```

---

## 二、陆军与前线管理类

### 前线控制
```
front_control = 前线指令控制        # 修改AI向前线下达的命令，控制执行类型、激进度等
# 参数详解：
#   tag = GER                      # 目标国家，可写多个
#   state = 42                     # 目标省份，可写多个
#   strategic_region = 65          # 目标战略区域，可写多个
#   area = europe                  # 目标AI区域，可写多个
#   ratio = 0.25                   # 启用策略所需的前线覆盖比例
#   priority = 100                 # 优先级，高优先级覆盖低优先级
#   ordertype = front              # front（陆地前线）或 invasion（海上入侵）
#   execution_type = rush          # careful/balanced/rush/rush_weak（谨慎/均衡/激进/仓促）
#   execute_order = yes            # yes/no，是否强制执行前线命令
#   manual_attack = yes            # yes/no，是否允许手动小规模交战
```

### 兵力分配与请求
```
front_unit_request = 陆地前线兵力需求  # 使AI在指定陆地前线部署更多部队
invasion_unit_request = 入侵兵力需求   # 使AI为海上入侵投入更多部队
area_priority = 区域部署优先级        # 在指定AI区域内部署更多单位
theatre_distribution_demand_increase = 战区兵力需求  # 向指定国家的战区投放更多部队
spare_unit_factor = 备用兵力比例      # 使AI分出更多部队去保卫盟友
garrison = 驻军比例                  # 控制用于防守胜利点和港口而非前线的部队数量
garrison_reinforcement_priority = 驻军增援优先级  # 使AI以更高优先级增援驻军单位
```

### 预备队（put_unit_buffers）
```
put_unit_buffers = 预备队缓冲        # 使AI在指定地区保持一定比例的驻防师
# 参数详解：
#   ratio = 0.1                    # 缓冲部队占国家总军队的比例
#   order_id = 1                   # 相同ID的策略共享比例（取最大值，不叠加）
#   states = { 14 15 29 }          # 缓冲区所在省份列表
#   area = europe                  # 缓冲区所在AI区域
#   subtract_invasions_from_need = yes/no  # 区域内海军入侵是否计入比例
#   subtract_fronts_from_need = yes/no     # 区域内陆地前线是否计入比例
```

### 盟友边境控制
```
dont_defend_ally_borders = 盟友边界弃守  # 使AI永远不会在指定盟友与交战国的边界部署军队
force_defend_ally_borders = 强制防守盟友边界  # 使AI在指定盟友与交战国的边界部署军队
```

### 装甲与集中突破
```
front_armor_score = 装甲突破优先级  # 使AI投入更多坦克部队入侵指定国家
force_concentration_front_factor = 力量集中前线权重  # 增加/减少AI在指定前线的力量集中优先级
force_concentration_factor = 集中进攻比例  # 修改用于集中推进的"非必需"单位比例
force_concentration_target_weight = 集中进攻目标权重  # 影响AI力量集中进攻目标的评分
# "非必需"单位 = 分配到前线的单位 - 满足最低前线需求的单位
```

### 其他陆军策略
```
ignore_army_incompetence = 忽略陆军经验惩罚  # 使AI忽略部队经验不足带来的影响
occupation_policy = 占领政策设定    # 确定针对指定国家的占领策略（0-3）
scorched_earth_prio = 焦土战术优先级  # 使AI在指定状态下使用焦土战术
```

---

## 三、海军管理类

```
naval_avoid_region = 海域回避        # 使AI舰船避开特定战略区域
naval_convoy_raid_region = 护航袭击区域  # 使AI袭击指定战略区域内的运输船
naval_invasion_focus = 入侵海军聚焦    # 使AI更倾向发动海上入侵（不针对特定国家）
naval_invasion_dominance_weight = 入侵制海权重  # 使AI更关注入侵路径区域的制海权
naval_mission_threshold = 海军任务执行门槛  # 提高AI执行海军任务的门槛，值越大越不执行
strike_force_home_base = 打击舰队基地  # 使AI在指定战略区域执行打击舰队任务
naval_dominance = 海域制海权          # 设定AI区域的制海权目标百分比（0-100）
convoy_raiding_target = 护航袭击目标  # 设定护航袭击的目标重要性百分比（0-100）
naval_blockade = 海域封锁            # 设定战略区域的海军封锁百分比（0-100）
coast_defense = 海岸防御等级          # 设定战略区域的海岸防御百分比（0-100）
```

---

## 四、情报与间谍类

```
activate_crypto = 密码破译激活        # 激活密码破译相关策略
agency_ai_base_num_factories_factor = 情报机构基础工厂数  # 更改用于计算机构升级的基线工厂数
agency_ai_per_upgrade_factories_factor = 情报升级工厂需求  # 修改机构升级所需工厂数量的计算
decrypt_target = 解密目标指定        # 指定优先解密的国家
intelligence_agency_branch_desire_factor = 情报分支升级倾向  # 修改情报机构分支升级的倾向
intelligence_agency_usable_factories = 情报可用工厂数  # 修改AI用于情报机构的工厂数量
operation_equipment_priority = 行动装备优先级  # 使AI将装备优先用于情报任务
operative_mission = 特工任务优先级    # 使AI在目标上空执行指定任务
operative_operation = 特工行动优先级  # 使AI对目标执行指定操作
become_spymaster = 间谍大师倾向      # 设定阵营领袖成为间谍大师的权重
```

---

## 五、生产、建设与资源类

### 工厂比例控制
```
added_military_to_civilian_factory_ratio = 军民工厂比例  # 更改军用与民用工厂的比例，正值=更多军工厂
air_factory_balance = 空军工厂平衡    # 修改空军与工厂的比例，正值=更多空军
dockyard_to_military_factory_ratio = 船坞军厂比例  # 改变船坞与军工厂的比例，正值=更多船坞
railway_gun_divisions_ratio = 列车炮师比例  # 修改列车炮与师的比例（0-100范围）
```

### 建筑建造
```
build_building = 建筑建造指令        # 命令AI在特定位置建造特定建筑
# 参数详解：
#   id = industrial_complex         # 建筑类型
#   target = 90                     # 目标省份ID（可选）
#   value = 2000                    # 权重，AI加权随机选择时使用
building_target = 建筑数量目标      # 使AI对指定建筑物保持更高的期望目标数量
factory_build_score_factor = 工厂建造评分  # 使AI在指定状态下建造建筑物
```

### 装备生产
```
equipment_production_factor = 装备生产权重  # 修改分配给特定装备类别的工厂数量比例
equipment_production_min_factories = 装备最低工厂数  # 强制分配指定数量工厂生产指定设备类型
equipment_production_min_factories_archetype = 装备原型最低工厂数  # 强制分配工厂生产指定原型设备
equipment_variant_production_factor = 装备变体生产权重  # 使AI生产更多指定装备原型
equipment_stockpile_surplus_ratio = 装备库存盈余比  # 改变储备而非立即使用的装备比例
equipment_production_surplus_management = 盈余生产管理  # 控制所有需求满足后AI生产什么
```

### 装备市场
```
equipment_market_spend_factories = 市场购买工厂数  # 修改AI想用于购买装备的最大民用工厂数
equipment_market_for_sale_threshold = 市场出售阈值  # AI需要多少盈余才考虑出售（绝对数量）
equipment_market_for_sale_factor = 市场出售比例  # 修改放入市场的装备盈余比例
equipment_market_max_for_sale = 市场出售上限  # 限制放入市场的装备数量
equipment_market_min_for_sale = 市场出售下限  # 设定放入市场的最低装备数量（保持倍数）
equipment_market_buying_threshold = 市场购买阈值  # 影响AI对装备购买的需求感知
equipment_market_buy = 市场购买倾向  # 影响AI对可用装备的购买评分
equipment_market_trade_desire = 市场贸易倾向  # 增加与特定国家贸易的欲望
```

### 部队建造
```
build_army = 陆军建造倾向            # 命令AI建造属于指定部队角色的师
build_airplane = 飞机建造倾向        # 命令AI建造飞机
build_ship = 舰船建造倾向            # 命令AI建造舰船
force_build_armies = 强制造兵指令    # 强制AI构建军队（即使装备不足）
```

### 兵种与模板比例
```
role_ratio = 兵种角色比例            # 修改AI为指定角色制作的模板数量
# 基础值+value，例：基础装甲比例为3，value = -5 则结果为-2（极低）
unit_ratio = 装备生产比例            # 修改AI使用指定单位制作模板的数量
template_prio = 模板训练倾向          # 某种兵种模板的训练倾向
template_xp_reserve = 模板更改保留经验  # 设置AI考虑模板更改所需的保留XP
```

### 科技研究
```
research_tech = 科技研究指令        # 命令AI研究特定技术（只要值为正，尽快研究）
research_weight_factor = 科技研究权重  # 修改特定科技的AI研究权重（百分比增减）
production_upgrade_desire_offset = 生产线升级倾向  # 命令AI将生产线升级为指定设备类型
```

### 资源与后勤
```
fuel_buffer = 燃料储备缓冲            # 修改AI希望保留的燃料缓冲量
min_convoy_efficiency_factor_for_war_support_hit = 战争支持运输船效率  # 修改因运输船效率低而打击战争支持的阈值
convoy_efficiency_to_cancel_trades = 贸易取消效率  # 修改取消贸易所需的运输船效率阈值
min_wanted_supply_trucks = 最低卡车需求  # 覆盖AI所需的最低补给卡车数量
wanted_supply_trucks = 卡车需求覆盖  # 覆盖AI所需的补给卡车数量
min_wanted_supply_trains = 最低火车需求  # 覆盖AI所需的最低补给火车数量
wanted_supply_trains = 火车需求覆盖  # 覆盖AI所需的补给火车数量
save_equipment = 装备储备指令        # 使AI将指定类型的装备保存为设定值
ai_wanted_divisions_factor = 师团需求因子  # 修改AI想要的师团总数比例
```

### 经验与政治点数
```
land_xp_spend_priority = 陆军经验花费优先级  # 修改AI花费陆军经验的优先级
air_xp_spend_priority = 空军经验花费优先级  # 修改AI花费空军经验的优先级
navy_xp_spend_priority = 海军经验花费优先级  # 修改AI花费海军经验的优先级
# id参数可选：division_template（更新模板）、unlock_doctrine（解锁学说）
# equipment_variant（升级装备）、upgrade_xp_cutoff（XP阈值）、army/air/navy_spirit（解锁精神）
pp_spend_amount = 政治点数保留量      # 修改AI应为指定目的保留的政治点数
pp_spend_priority = 政治点数花费优先级  # 修改AI应在哪些方面优先使用政治点数
# id参数可选：admiral（保独）、guarantee（保独）、relation（关系）、decision（决议）、idea（国策）
```

---

## 六、空军管理类

```
strategic_air_importance = 战略区域空军优先级  # 影响AI在特定战略区域的空军优先级
# 活跃战斗前线的值通常在35,000左右，可根据需要调整
```

---

## 七、突袭类策略

```
raid_target_country = 袭击目标国家  # 使AI更可能针对特定国家进行突袭
# value = 200 表示+200%，value = -50 表示-50%
```

---

## 八、策略块基础结构

```
strategy_name = {
    allowed = { ... }          # 允许条件，第一层过滤器，通常检查original_tag
    enable = { ... }           # 启用条件，动态检查，满足条件时激活
    abort = { ... }            # 终止条件，动态检查，满足条件时终止
    abort_when_not_enabled = yes  # 启用条件失效时自动终止（推荐）

    ai_strategy = { ... }       # 第一条策略
    ai_strategy = { ... }       # 第二条策略（可以写多条）
}
```

### 常用触发器
```
# 时间与状态
date > YYYY.MM.DD              # 检查当前游戏日期
always = yes/no                # 始终为真/假
has_war = yes/no               # 是否处于任何战争状态
has_war_with = TAG             # 是否与指定国家交战
country_exists = TAG           # 指定国家是否仍存在
has_capitulated = yes/no       # 是否已投降
surrender_progress > 0.0       # 投降进度（0.0-1.0）

# 国家标识
original_tag = TAG             # 检查原始国家代码（即使被占领或流亡）
tag = TAG                      # 检查当前国家代码
is_subject_of = TAG            # 是否为指定国家的傀儡
is_in_faction_with = TAG       # 是否与指定国家在同一阵营
is_in_faction = yes/no         # 是否在阵营中
has_government = ideology      # 检查当前意识形态

# 国策与科技
has_completed_focus = focus_id # 是否完成特定国策
has_tech = tech_id             # 是否已研究特定科技
has_idea = idea_id             # 是否拥有特定国策/精神

# 领土控制
controls_state = state_id       # 是否控制特定省份
owns_state = state_id          # 是否拥有特定省份
is_controlled_by = TAG         # 省份是否被指定国家控制

# 军事与经济
num_of_military_factories > 0   # 军工厂数量
num_of_civilian_factories > 0  # 民用工厂数量
manpower > 0                   # 人力数量
has_navy_size = { type = ship_type size > 0 }  # 海军规模
divisions_in_state = { state = state_id size > 0 }  # 省份驻军数量

# 其他
has_dlc = "DLC名称"            # 是否拥有特定DLC
is_historical_focus_on = yes/no  # 是否开启历史国策路线
is_ai = yes/no                 # 是否为AI控制
exists = yes/no                # 国家是否存在
has_country_flag = flag_name    # 是否拥有国家flag
has_global_flag = flag_name    # 是否拥有全局flag
```

### 逻辑运算符
```
AND = { ... }                  # 与运算，所有条件必须同时为真
OR = { ... }                   # 或运算，任意一个条件为真
NOT = { ... }                  # 非运算，反转结果
NOR = { ... }                  # 或非运算，所有条件都为假时结果为真
NAND = { ... }                 # 与非运算，任意一个条件为假时结果为真
```

---

## 九、常用参数说明

```
type = strategy_type           # 策略类型，必需参数
id = identifier                # 标识符，根据策略类型而定（国家标签/科技ID/建筑ID等）
target = target_id             # 目标，主要用于build_building等指定地理位置的策略
tag = country_tag              # 国家标签，主要用于军事策略指定前线敌人
value = number                 # 数值，定义策略的强度、权重或数量
state = state_id               # 省份，指定具体的州/省份ID
states = { 16 17 18 }          # 多个省份列表
area = ai_area                 # AI区域，指定AI逻辑区域
ratio = 0.0-1.0                # 比例，用于front_control等策略
priority = number              # 优先级，当多个策略冲突时决定哪个生效
```

---

*本指南基于原版游戏ai_strategy文件整理，所有策略类型与参数均已校验。*

---

## 特殊：反向AI策略（reversed = yes）

### 什么是反向策略？
普通策略是"我自己决定我要做什么"，反向策略是"我写个规则，让全世界都不要对我做什么"。
相当于：**给本国加一个"外交屏蔽"，阻止其他国家对你发起某些行动。**

### 核心用法对比
```
# 普通策略：我（YYI）不要向GER派志愿军
YYI_dont_send_to_GER = {
    allowed = { original_tag = YYI }
    ai_strategy = { type = send_volunteers_desire id = "GER" value = -500 }
}

# 反向策略：我（YYI）让全世界都不要向YYI派志愿军
YYI_no_volunteers_to_me = {
    reversed = yes                  # 【关键】反向标记，作用对象反过来
    allowed = { always = yes }       # 所有国家都能加载这条策略
    enable = { NOT = { tag = YYI } } # 除了YYI自己，其他国家才生效

    ai_strategy = {
        type = send_volunteers_desire
        id = "YYI"                   # 注意：这里是自己的TAG！
        value = -500                 # 负值=不要做
    }
}
```

### 原版常见反向策略模板
```
# 1. 不让其他国家向我派志愿军
YYI_no_foreign_volunteers = {
    reversed = yes
    allowed = { always = yes }
    enable = { NOT = { tag = YYI } }

    ai_strategy = {
        type = send_volunteers_desire
        id = "YYI"
        value = -500
    }
}

# 2. 不让其他国家召唤我进战争
YYI_no_call_to_war = {
    reversed = yes
    allowed = { always = yes }
    enable = { NOT = { tag = YYI } }

    ai_strategy = {
        type = diplo_action_desire
        target = call_allies
        id = "YYI"
        value = -1000
    }
}

# 3. 不让其他国家主动加入我的阵营
YYI_no_join_faction = {
    reversed = yes
    allowed = { always = yes }
    enable = { NOT = { tag = YYI } }

    ai_strategy = {
        type = diplo_action_desire
        target = join_allies
        id = "YYI"
        value = -1000
    }
}

# 4. 不让其他国家向我宣战
YYI_no_declare_war = {
    reversed = yes
    allowed = { always = yes }
    enable = { NOT = { tag = YYI } }

    ai_strategy = {
        type = declare_war
        id = "YYI"
        value = -1000
    }
}
```

### 反向策略三条铁律
1. 必须写 `reversed = yes`，这是反向的开关
2. enable里必须加 `NOT = { tag = 自己的TAG }`，不然自己也会被规则影响
3. ai_strategy里的id必须是自己的TAG，因为是"针对我的这个行为"

---


---

# 第二部分：完整使用模板（107种策略）

```
YYI_alliance_with_GER = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = alliance
        id = "GER"                  # 目标国家TAG
        value = 100                 # 权重，越高越想结盟
    }
}
```

### 2. antagonize（敌视）
```
YYI_antagonize_SOV = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = antagonize
        id = "SOV"                  # 目标国家TAG
        value = 100                 # 权重，越高越敌视
    }
}
```

### 3. befriend（友好）
```
YYI_befriend_ENG = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = befriend
        id = "ENG"                  # 目标国家TAG
        value = 100                 # 权重，越高越友好
    }
}
```

### 4. protect（保护/保独）
```
YYI_protect_POL = {
    allowed = { original_tag = YYI }
    enable = { date > 1939.1.1 }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = protect
        id = "POL"                  # 目标国家TAG
        value = 200                 # 正值=想保独，负值=拒绝保独
    }
}
```

### 5. support（支援盟友）
```
YYI_support_GER = {
    allowed = { original_tag = YYI }
    enable = { is_in_faction_with = GER }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = support
        id = "GER"                  # 目标国家TAG
        value = 100                 # 权重，越高越愿意支援
    }
}
```

### 6. contain（遏制）
```
YYI_contain_SOV = {
    allowed = { original_tag = YYI }
    enable = { date > 1940.1.1 }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = contain
        id = "SOV"                  # 目标国家TAG
        value = 100                 # 权重，越高越想遏制
    }
}
```

### 7. conquer（征服）
```
YYI_conquer_POL = {
    allowed = { original_tag = YYI }
    enable = { has_war_with = GER }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = conquer
        id = "POL"                  # 目标国家TAG
        value = 200                 # 权重，越高越想征服
    }
}
```

### 8. consider_weak（轻视）
```
YYI_consider_weak_FIN = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = consider_weak
        id = "FIN"                  # 目标国家TAG
        value = 100                 # 权重，越高越觉得对方弱
    }
}
```

### 9. declare_war（宣战）
```
YYI_declare_war_HOL = {
    allowed = { original_tag = YYI }
    enable = { has_war_goal = HOL }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = declare_war
        id = "HOL"                  # 目标国家TAG
        value = 100                 # 权重，越高越想尽快宣战
    }
}
```

### 10. prepare_for_war（备战）
```
YYI_prepare_for_war_SOV = {
    allowed = { original_tag = YYI }
    enable = { date > 1940.1.1 }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = prepare_for_war
        id = "SOV"                  # 目标国家TAG
        value = 100                 # 权重，越高越积极备战
    }
}
```

### 11. invade（海上入侵）
```
YYI_invade_ENG = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = invade
        id = "ENG"                  # 目标国家TAG
        value = 60                  # 正值=想入侵，负值=避免入侵
    }
}
```

### 12. avoid_starting_wars（避免主动开战）
```
YYI_avoid_wars = {
    allowed = { original_tag = YYI }
    enable = { has_war = no }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = avoid_starting_wars
        value = -200                # 负值=避免主动开战
    }
}
```

### 13. diplo_action_acceptance（外交行动接受度）
```
YYI_accept_guarantee = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = diplo_action_acceptance
        target = guarantee          # 外交行动类型
        value = 100                 # 正值=更容易接受
    }
}
```

### 14. diplo_action_desire（外交行动欲望）
```
YYI_desire_embargo = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = diplo_action_desire
        target = embargo            # 外交行动类型
        value = 100                 # 正值=更想发起
    }
}
```

### 15. dont_join_wars_with（参战回避）
```
YYI_dont_join_against_SOV = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = dont_join_wars_with
        target_country = "SOV"       # 目标国家TAG
        value = 100                 # 权重，越高越回避
    }
}
```

### 16. ignore（忽视）
```
YYI_ignore_SWI = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = ignore
        id = "SWI"                  # 目标国家TAG
        value = 100                 # 权重，越高越忽视
    }
}
```

### 17. ignore_claim（忽略领土主张）
```
YYI_ignore_claim_on_YYI = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = ignore_claim
        id = "YYI"                  # 目标国家TAG
        value = 100                 # 权重，越高越忽略
    }
}
```

### 18. asking_foreign_garrison（请求外国驻军）
```
YYI_ask_GER_garrison = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = asking_foreign_garrison
        id = "GER"                  # 请求哪个国家驻军
        value = 100                 # 权重，越高越想请求
    }
}
```

### 19. influence（影响力倾向）
```
YYI_influence_SCO = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = influence
        id = "SCO"                  # 目标国家TAG
        value = 100                 # 权重，越高越想施加影响
    }
}
```

### 20. send_lend_lease_desire（租借法案倾向）
```
YYI_send_ll_to_GER = {
    allowed = { original_tag = YYI }
    enable = { is_in_faction_with = GER }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = send_lend_lease_desire
        id = "GER"                  # 目标国家TAG
        value = 100                 # 正值=想送，负值=不想送
    }
}
```

### 21. send_volunteers_desire（志愿军派遣倾向）
```
YYI_send_volunteers_to_SPA = {
    allowed = { original_tag = YYI }
    enable = { has_war = no }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = send_volunteers_desire
        id = "SPR"                  # 目标国家TAG
        value = 100                 # 正值=想派，负值=不想派
    }
}
```

---

## 二、陆军与前线管理类

### 22. front_control（前线指令控制）
```
YYI_front_control_vs_GER = {
    allowed = { original_tag = YYI }
    enable = { has_war_with = GER }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = front_control
        tag = GER                   # 目标国家
        ratio = 0.25                # 至少25%前线覆盖才生效
        priority = 100              # 优先级
        ordertype = front           # front陆地前线 / invasion海上入侵
        execution_type = rush        # careful谨慎 / balanced均衡 / rush激进 / rush_weak弱点突击
        execute_order = yes         # 是否强制执行
        manual_attack = yes         # 是否允许手动小规模交战
    }
}
```

### 23. front_unit_request（陆地前线兵力需求）
```
YYI_more_units_vs_GER = {
    allowed = { original_tag = YYI }
    enable = { has_war_with = GER }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = front_unit_request
        tag = GER                   # 目标国家
        area = europe               # 目标AI区域
        value = 40                  # 增加40%兵力需求
    }
}
```

### 24. invasion_unit_request（入侵兵力需求）
```
YYI_more_invasion_units = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = invasion_unit_request
        id = "ENG"                  # 入侵目标国家
        value = 60                  # 增加60%入侵兵力需求
    }
}
```

### 25. area_priority（区域部署优先级）
```
YYI_priority_europe = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = area_priority
        area = europe               # 目标AI区域
        value = 100                 # 优先级权重
    }
}
```

### 26. theatre_distribution_demand_increase（战区兵力需求）
```
YYI_more_units_in_europe = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = theatre_distribution_demand_increase
        id = 447                    # 包含目标省份的ID
        value = 10                  # 增加10个师的需求
    }
}
```

### 27. spare_unit_factor（备用兵力比例）
```
YYI_more_spare_units = {
    allowed = { original_tag = YYI }
    enable = { is_in_faction = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = spare_unit_factor
        value = 20                  # 多留20%备用兵力支援盟友
    }
}
```

### 28. garrison（驻军比例）
```
YYI_more_garrison = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = garrison
        value = 50                  # 驻军比例（100分制）
    }
}
```

### 29. garrison_reinforcement_priority（驻军增援优先级）
```
YYI_priority_garrison = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = garrison_reinforcement_priority
        value = 100                 # 优先级权重
    }
}
```

### 30. put_unit_buffers（预备队缓冲）
```
YYI_main_reserve = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = put_unit_buffers
        ratio = 0.1                 # 预留10%陆军当预备队
        order_id = 1                # 分组ID（同组取最大值，不叠加）
        states = { 101 102 103 }    # 预备队驻扎省份
        area = europe               # 负责增援的AI区域
        subtract_fronts_from_need = yes  # 前线已有兵可抵扣配额
        subtract_invasions_from_need = no # 反登陆兵是否抵扣
    }
}
```

### 31. dont_defend_ally_borders（盟友边界弃守）
```
YYI_dont_defend_ITA_borders = {
    allowed = { original_tag = YYI }
    enable = { is_in_faction_with = ITA }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = dont_defend_ally_borders
        id = "ITA"                  # 哪个盟友的边界不守
        value = 100                 # 大于0就生效
    }
}
```

### 32. force_defend_ally_borders（强制防守盟友边界）
```
YYI_force_defend_GER_borders = {
    allowed = { original_tag = YYI }
    enable = { is_in_faction_with = GER }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = force_defend_ally_borders
        id = "GER"                  # 哪个盟友的边界要守
        value = 100                 # 大于0就生效
    }
}
```

### 33. front_armor_score（装甲突破优先级）
```
YYI_more_armor_vs_FIN = {
    allowed = { original_tag = YYI }
    enable = { has_war_with = FIN }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = front_armor_score
        id = "FIN"                  # 目标国家
        value = 200                 # 装甲部队权重
    }
}
```

### 34. force_concentration_front_factor（力量集中前线权重）
```
YYI_concentrate_vs_GER = {
    allowed = { original_tag = YYI }
    enable = { has_war_with = GER }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = force_concentration_front_factor
        tag = GER                   # 目标国家
        area = europe               # 目标AI区域
        value = 40                  # 增加40%集中进攻优先级
    }
}
```

### 35. force_concentration_factor（集中进攻比例）
```
YYI_more_concentration = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = force_concentration_factor
        value = 20                  # 额外20%兵力用于集中突破
    }
}
```

### 36. force_concentration_target_weight（集中进攻目标权重）
```
YYI_concentrate_on_SOV = {
    allowed = { original_tag = YYI }
    enable = { has_war_with = SOV }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = force_concentration_target_weight
        tag = SOV                   # 目标国家
        value = 60                  # 增加60%进攻目标权重
    }
}
```

### 37. ignore_army_incompetence（忽略陆军经验惩罚）
```
YYI_ignore_incompetence = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = ignore_army_incompetence
        value = 100                 # 大于0就生效
    }
}
```

### 38. occupation_policy（占领政策）
```
YYI_occupation_policy_SOV = {
    allowed = { original_tag = YYI }
    enable = { has_war_with = SOV }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = occupation_policy
        id = "SOV"                  # 目标国家
        value = 2                    # 占领政策等级（0-3）
    }
}
```

### 39. scorched_earth_prio（焦土战术优先级）
```
YYI_scorched_earth = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = scorched_earth_prio
        area = europe               # 目标AI区域
        value = 100                 # 优先级权重
    }
}
```

---

## 三、海军管理类

### 40. naval_avoid_region（海域回避）
```
YYI_avoid_north_sea = {
    allowed = { original_tag = YYI }
    enable = { has_war_with = ENG }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = naval_avoid_region
        id = 271                    # 战略区域ID
        value = 100                 # 权重，越高越回避
    }
}
```

### 41. naval_convoy_raid_region（护航袭击区域）
```
YYI_raid_english_channel = {
    allowed = { original_tag = YYI }
    enable = { has_war_with = ENG }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = naval_convoy_raid_region
        id = 35                     # 战略区域ID
        value = 100                 # 权重，越高越想袭击
    }
}
```

### 42. naval_invasion_focus（入侵海军聚焦）
```
YYI_focus_naval_invasion = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = naval_invasion_focus
        value = 100                 # 权重，越高越聚焦入侵
    }
}
```

### 43. naval_invasion_dominance_weight（入侵制海权重）
```
YYI_focus_dominance = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = naval_invasion_dominance_weight
        value = 30                  # 增加30%制海优先级
    }
}
```

### 44. naval_mission_threshold（海军任务执行门槛）
```
YYI_harder_naval_missions = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = naval_mission_threshold
        value = 50                  # 门槛值，越高越不执行任务
    }
}
```

### 45. strike_force_home_base（打击舰队基地）
```
YYI_strike_force_base = {
    allowed = { original_tag = YYI }
    enable = { has_navy_size = { size > 0 } }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = strike_force_home_base
        area = baltic               # 基地所在AI区域
        value = 100                 # 权重
    }
}
```

### 46. naval_dominance（海域制海权）
```
YYI_control_baltic = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = naval_dominance
        id = baltic                 # AI区域key
        value = 90                  # 制海权目标百分比（0-100）
    }
}
```

### 47. convoy_raiding_target（护航袭击目标）
```
YYI_raid_ENG_convoys = {
    allowed = { original_tag = YYI }
    enable = { has_war_with = ENG }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = convoy_raiding_target
        id = "ENG"                  # 目标国家
        value = 80                  # 袭击重要性百分比（0-100）
    }
}
```

### 48. naval_blockade（海域封锁）
```
YYI_blockade_ENG = {
    allowed = { original_tag = YYI }
    enable = { has_war_with = ENG }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = naval_blockade
        target_country = "ENG"       # 封锁哪个国家
        id = 35                     # 战略区域ID
        value = 100                 # 封锁百分比（0-100）
    }
}
```

### 49. coast_defense（海岸防御等级）
```
YYI_defend_coast = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = coast_defense
        id = 12                     # 战略区域ID
        value = 100                 # 海岸防御百分比（0-100）
    }
}
```

---

## 四、情报与间谍类

### 50. activate_crypto（密码破译激活）
```
YYI_activate_crypto = {
    allowed = { original_tag = YYI }
    enable = { has_dlc = "La Resistance" }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = activate_crypto
        value = 100                 # 权重
    }
}
```

### 51. agency_ai_base_num_factories_factor（情报机构基础工厂数）
```
YYI_agency_base_factories = {
    allowed = { original_tag = YYI }
    enable = { has_dlc = "La Resistance" }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = agency_ai_base_num_factories_factor
        value = 20                  # 百分比调整
    }
}
```

### 52. agency_ai_per_upgrade_factories_factor（情报升级工厂需求）
```
YYI_agency_upgrade_factories = {
    allowed = { original_tag = YYI }
    enable = { has_dlc = "La Resistance" }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = agency_ai_per_upgrade_factories_factor
        value = -20                 # 百分比调整，负值=少要工厂
    }
}
```

### 53. decrypt_target（解密目标指定）
```
YYI_decrypt_GER = {
    allowed = { original_tag = YYI }
    enable = { has_dlc = "La Resistance" }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = decrypt_target
        id = "GER"                  # 优先解密哪个国家
        value = 100                 # 优先级
    }
}
```

### 54. intelligence_agency_branch_desire_factor（情报分支升级倾向）
```
YYI_branch_breakthrough = {
    allowed = { original_tag = YYI }
    enable = { has_dlc = "La Resistance" }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = intelligence_agency_branch_desire_factor
        id = branch_breakthrough     # 分支ID
        value = -50                 # -50%升级权重
    }
}
```

### 55. intelligence_agency_usable_factories（情报可用工厂数）
```
YYI_agency_factories = {
    allowed = { original_tag = YYI }
    enable = { has_dlc = "La Resistance" }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = intelligence_agency_usable_factories
        value = 10                  # 可用工厂数
    }
}
```

### 56. operation_equipment_priority（行动装备优先级）
```
YYI_priority_operations_equipment = {
    allowed = { original_tag = YYI }
    enable = { has_dlc = "La Resistance" }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = operation_equipment_priority
        value = 100                 # 优先级权重
    }
}
```

### 57. operative_mission（特工任务优先级）
```
YYI_mission_build_intel = {
    allowed = { original_tag = YYI }
    enable = { has_dlc = "La Resistance" }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = operative_mission
        mission = build_intel_network  # 任务类型
        value = 800                 # 优先级评分
        mission_target = GER        # 目标国家
        state = 1                   # 优先省份（可写多个）
        priority = 100              # 优先级
    }
}
```

### 58. operative_operation（特工行动优先级）
```
YYI_operation_resistance = {
    allowed = { original_tag = YYI }
    enable = { has_dlc = "La Resistance" }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = operative_operation
        operation = operation_resistance  # 行动ID
        value = 900                 # 优先级评分
        operation_target = GER      # 目标国家
        state = 1                   # 优先省份（可写多个）
        region = 2                  # 优先战略区域（可写多个）
        priority = 100              # 优先级
    }
}
```

### 59. become_spymaster（间谍大师倾向）
```
YYI_become_spymaster = {
    allowed = { original_tag = YYI }
    enable = { is_major = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = become_spymaster
        value = 30                  # 权重
    }
}
```

---

## 五、生产、建设与资源类

### 60. added_military_to_civilian_factory_ratio（军民工厂比例）
```
YYI_more_military_factories = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = added_military_to_civilian_factory_ratio
        value = 20                  # 正值=多建军工厂
    }
}
```

### 61. air_factory_balance（空军工厂平衡）
```
YYI_more_air_factories = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = air_factory_balance
        value = 30                  # 正值=多建空军工厂
    }
}
```

### 62. dockyard_to_military_factory_ratio（船坞军厂比例）
```
YYI_more_dockyards = {
    allowed = { original_tag = YYI }
    enable = { has_navy_size = { size > 0 } }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = dockyard_to_military_factory_ratio
        value = 25                  # 正值=多建船坞
    }
}
```

### 63. railway_gun_divisions_ratio（列车炮师比例）
```
YYI_more_railway_guns = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = railway_gun_divisions_ratio
        value = 50                  # 比例（0-100）
    }
}
```

### 64. build_building（建筑建造指令）
```
YYI_build_radar = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = build_building
        id = radar_station           # 建筑类型
        target = 90                 # 目标省份（可选）
        value = 200                 # 权重
    }
}
```

### 65. building_target（建筑数量目标）
```
YYI_target_civilian_factories = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = building_target
        id = industrial_complex     # 建筑类型
        value = 85                  # 目标数量
    }
}
```

### 66. factory_build_score_factor（工厂建造评分）
```
YYI_priority_factories = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = factory_build_score_factor
        value = 50                  # 建造评分加成
    }
}
```

### 67. equipment_production_factor（装备生产权重）
```
YYI_more_tac_bombers = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = equipment_production_factor
        id = tactical_bomber         # 装备类别
        value = 50                  # 增加50%感知需求工厂
    }
}
```

### 68. equipment_production_min_factories（装备最低工厂数）
```
YYI_min_trucks = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = equipment_production_min_factories
        id = motorized               # 装备类型
        value = 3                   # 最少3个工厂
    }
}
```

### 69. equipment_production_min_factories_archetype（装备原型最低工厂数）
```
YYI_min_trucks_archetype = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = equipment_production_min_factories_archetype
        id = motorized_equipment     # 装备原型
        value = 3                   # 最少3个工厂
    }
}
```

### 70. equipment_variant_production_factor（装备变体生产权重）
```
YYI_more_tank_variants = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = equipment_variant_production_factor
        id = medium_tank             # 装备原型
        value = 30                  # 生产权重加成
    }
}
```

### 71. equipment_stockpile_surplus_ratio（装备库存盈余比）
```
YYI_more_stockpile = {
    allowed = { original_tag = YYI }
    enable = { has_war = no }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = equipment_stockpile_surplus_ratio
        id = infantry_equipment      # 装备类型
        value = 0.5                  # 盈余比例
    }
}
```

### 72. equipment_production_surplus_management（盈余生产管理）
```
YYI_surplus_infantry_equipment = {
    allowed = { original_tag = YYI }
    enable = { has_war = no }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = equipment_production_surplus_management
        id = infantry_equipment      # 装备类型
        value = 10                  # 盈余时生产权重
    }
}
```

### 73. equipment_market_spend_factories（市场购买工厂数）
```
YYI_more_purchase_civs = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = equipment_market_spend_factories
        value = 20                  # 20%加成
    }
}
```

### 74. equipment_market_for_sale_threshold（市场出售阈值）
```
YYI_sell_trains_threshold = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = equipment_market_for_sale_threshold
        id = train                  # 装备类型
        value = 200                 # 盈余超过200才卖
    }
}
```

### 75. equipment_market_for_sale_factor（市场出售比例）
```
YYI_sell_more_trains = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = equipment_market_for_sale_factor
        id = train                  # 装备类型
        value = 50                  # 50%出售比例加成
    }
}
```

### 76. equipment_market_max_for_sale（市场出售上限）
```
YYI_max_sell_trains = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = equipment_market_max_for_sale
        id = train                  # 装备类型
        value = 30                  # 最多卖30个
    }
}
```

### 77. equipment_market_min_for_sale（市场出售下限）
```
YYI_min_sell_trains = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = equipment_market_min_for_sale
        id = train                  # 装备类型
        value = 20                  # 最少卖20个
    }
}
```

### 78. equipment_market_buying_threshold（市场购买阈值）
```
YYI_buy_cas_threshold = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = equipment_market_buying_threshold
        id = small_plane_cas_airframe  # 装备原型
        value = 100                 # 多买100个
    }
}
```

### 79. equipment_market_buy（市场购买倾向）
```
YYI_buy_tanks_from_GER = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = equipment_market_buy
        equipment_type = light_tank_chassis  # 装备类型
        seller = GER                # 从哪个国家买
        value = 200                 # 购买评分
    }
}
```

### 80. equipment_market_trade_desire（市场贸易倾向）
```
YYI_trade_with_ENG = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = equipment_market_trade_desire
        id = "ENG"                  # 贸易伙伴
        value = 30                  # 贸易欲望加成
    }
}
```

### 81. build_army（陆军建造倾向）
```
YYI_build_infantry = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = build_army
        id = infantry               # 兵种角色
        value = 100                 # 建造权重
    }
}
```

### 82. build_airplane（飞机建造倾向）
```
YYI_build_fighters = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = build_airplane
        id = fighter                # 飞机类型
        value = 100                 # 建造权重
    }
}
```

### 83. build_ship（舰船建造倾向）
```
YYI_build_destroyers = {
    allowed = { original_tag = YYI }
    enable = { has_navy_size = { size > 0 } }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = build_ship
        id = destroyer              # 舰船类型
        value = 100                 # 建造权重
    }
}
```

### 84. force_build_armies（强制造兵指令）
```
YYI_force_build_divisions = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = force_build_armies
        value = 100                 # 权重
    }
}
```

### 85. role_ratio（兵种角色比例）
```
YYI_more_armor = {
    allowed = { original_tag = YYI }
    enable = { has_doctrine = new_mobile_warfare }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = role_ratio
        id = armor                  # 兵种角色
        value = 10                  # +10%比例
    }
}
```

### 86. unit_ratio（装备生产比例）
```
YYI_more_naval_bombers = {
    allowed = { original_tag = YYI }
    enable = { has_navy_size = { size > 0 } }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = unit_ratio
        id = naval_bomber          # 装备类型
        value = 15                  # +15%比例
    }
}
```

### 87. template_prio（模板训练倾向）
```
YYI_priority_armor_template = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = template_prio
        id = medium_tank            # 模板类型
        value = 100                 # 训练优先级
    }
}
```

### 88. template_xp_reserve（模板更改保留经验）
```
YYI_reserve_xp_for_templates = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = template_xp_reserve
        value = 25                  # 保留25XP改模板
    }
}
```

### 89. research_tech（科技研究指令）
```
YYI_review_radar = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = research_tech
        id = radio_detection        # 科技ID
        value = 100                 # 正值就尽快研究
    }
}
```

### 90. research_weight_factor（科技研究权重）
```
YYI_priority_radar = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = research_weight_factor
        id = radio_detection        # 科技ID
        value = 100                 # +100%研究权重
    }
}
```

### 91. production_upgrade_desire_offset（生产线升级倾向）
```
YYI_upgrade_infantry_equipment = {
    allowed = { original_tag = YYI }
    enable = { has_war = no }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = production_upgrade_desire_offset
        id = infantry_equipment      # 装备类型
        value = 50                  # 升级倾向加成
    }
}
```

### 92. fuel_buffer（燃料储备缓冲）
```
YYI_more_fuel_buffer = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = fuel_buffer
        value = 0.3                  # 保留30%燃料
    }
}
```

### 93. min_convoy_efficiency_factor_for_war_support_hit（战争支持运输船效率）
```
YYI_harder_war_support_hit = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = min_convoy_efficiency_factor_for_war_support_hit
        value = 50                  # 阈值
    }
}
```

### 94. convoy_efficiency_to_cancel_trades（贸易取消效率）
```
YYI_easier_cancel_trades = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = convoy_efficiency_to_cancel_trades
        value = 0.5                  # 效率低于50%就取消贸易
    }
}
```

### 95. min_wanted_supply_trucks（最低卡车需求）
```
YYI_min_trucks = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = min_wanted_supply_trucks
        value = 100                  # 最少100辆卡车
    }
}
```

### 96. wanted_supply_trucks（卡车需求覆盖）
```
YYI_want_more_trucks = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = wanted_supply_trucks
        value = 200                  # 需要200辆卡车
    }
}
```

### 97. min_wanted_supply_trains（最低火车需求）
```
YYI_min_trains = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = min_wanted_supply_trains
        value = 50                   # 最少50辆火车
    }
}
```

### 98. wanted_supply_trains（火车需求覆盖）
```
YYI_want_more_trains = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = wanted_supply_trains
        value = 100                  # 需要100辆火车
    }
}
```

### 99. save_equipment（装备储备指令）
```
YYI_save_tanks = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = save_equipment
        id = medium_tank             # 装备类型
        value = 100                  # 储备数量
    }
}
```

### 100. ai_wanted_divisions_factor（师团需求因子）
```
YYI_more_divisions = {
    allowed = { original_tag = YYI }
    enable = { has_war = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = ai_wanted_divisions_factor
        value = 20                  # 多要20%师
    }
}
```

### 101. land_xp_spend_priority（陆军经验花费优先级）
```
YYI_priority_division_template = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = land_xp_spend_priority
        id = division_template       # 花费方向
        value = 100                 # 优先级
    }
}
```

### 102. air_xp_spend_priority（空军经验花费优先级）
```
YYI_priority_air_doctrine = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = air_xp_spend_priority
        id = unlock_doctrine         # 花费方向
        value = 100                 # 优先级
    }
}
```

### 103. navy_xp_spend_priority（海军经验花费优先级）
```
YYI_priority_navy_variant = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = navy_xp_spend_priority
        id = equipment_variant       # 花费方向
        value = 100                 # 优先级
    }
}
```

### 104. pp_spend_amount（政治点数保留量）
```
YYI_reserve_pp = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = pp_spend_amount
        id = decision                # 保留目的
        value = 150                  # 保留150点政治点
    }
}
```

### 105. pp_spend_priority（政治点数花费优先级）
```
YYI_priority_ideas = {
    allowed = { original_tag = YYI }
    enable = { always = yes }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = pp_spend_priority
        id = idea                    # 花费方向
        value = 100                 # 优先级
    }
}
```

---

## 六、空军管理类

### 106. strategic_air_importance（战略区域空军优先级）
```
YYI_priority_air_superiority = {
    allowed = { original_tag = YYI }
    enable = { has_war_with = GER }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = strategic_air_importance
        id = 1                       # 战略区域ID
        value = 10000                # 优先级值（前线通常35000）
    }
}
```

---

## 七、突袭类策略

### 107. raid_target_country（袭击目标国家）
```
YYI_raid_GER = {
    allowed = { original_tag = YYI }
    enable = { has_war_with = GER }
    abort_when_not_enabled = yes

    ai_strategy = {
        type = raid_target_country
        id = "GER"                  # 目标国家
        value = 200                 # +200%袭击概率
    }
}
```

---

*本指南基于原版游戏ai_strategy文件整理，共107种策略类型，每个都带完整可复制模板。*
