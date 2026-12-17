子学说模板
XXXX = {                       # 子学说 ID = 全游戏唯一标识 = 引擎用它区分每个子学说
    track = infantry           # track = 挂载轨道 = 决定子学说出现在哪个栏目
    name = XXXX                # name = 名称本地化 key = 界面上显示的名字
    description = XXXX    	   # description = 描述本地化 key = 界面悬停显示的说明文字
    icon = GFX_XXX     		   # icon = 图标名 = 界面图标；需在 interface/*.gfx 注册贴图

    xp_cost = XXX              # xp_cost = 解锁消耗 = 花多少点经验才能激活本学说
    xp_type = army             # xp_type = 经验类型 = army=陆军经验（navy/air 同理）

    #子学说精通度获取，哪些单位类型可以获取此学说精通度
    mastery = {
        categories = {
            category_army #列如所有陆军
        }
    }

    # ======================================================
    # 【available = 子学说解锁条件
    # ======================================================
    available = {
        has_dlc = "No Compromise, No Surrender"   # 拥有不妥协dlc
		#可写很多条件判定，如tag = GER
        tag = TAG
    }

    # ======================================================
    # 【visible = 子学说显示条件
    # ======================================================
    visible = {
        tag = TAG
    }

    # ======================================================
    # 【ai_will_do = AI 选择倾向 = 权重越大AI越想选
    # ======================================================
    ai_will_do = {
        base = 1                    # 【base = 基础权重 = 1】AI选择此学说权重为1
        modifier = {                # 【modifier = 加权条件 = 满足下方条件时按 factor 放大权重】
            factor = 95             # 【factor = 倍率 = 权重 ×95】
            tag = TAG               # 条件：什么国家的AI
        }
    }

    # ======================================================
    # 【激活效果 = 解锁子学说后【立刻】生效的加成】
	# 代码为师修饰符
    # 官方写法：单位修正写在 category key 块里；国家级修正直接写顶层。
    # 每个 category key 都来自 common/unit_tags/00_categories.txt。
    # ======================================================

	#以下是示例，可写多个单位修正
    category_all_infantry = {                   # category_all_infantry = 类别"所有步兵" = 加成作用于所有步兵单位
        soft_attack = 0.30                      # soft_attack = 软攻
        hard_attack = 0.30                      # hard_attack = 硬攻
        defense = 0.30                          # defense = 防御
        breakthrough = 0.10                     # breakthrough = 突破
    }

    #也可写其他修正类修饰符
    experience_gain_army_unit_factor = 0.05


    # ======================================================
    # 【rewards = 掌握度奖励 = 解锁后随掌握度增长逐层生效的追加加成】
    # 结构：rewards = { 条目名 = { mastery = 阈值 ...加成 } }（命名条目，解析器要求）
    # mastery 是【累计】掌握度阈值：100/200/300/400/500 → 对应第 1~5 层
	# rewards为精通度奖励，建议5个阶段，所有阶段内mastery = 100就是与原版子学说一样精通度解锁对应阶段

    # 任意条目名 = 本地化必须加上此学说id为前缀，如阶段1为NB_1，那么本地化需要加上 子学说id_NB_1
    # ======================================================
    rewards = {

		#若阶段名内直接写修饰符，则与解锁子学说后立刻生效的加成同理，也就是完成此阶段立刻给予的没有“单位类型限制”的全局效果，也可写除师修饰符外的修饰符，如稳定度等。
		#第一阶段
        TAG_army_doctrine_reward_1 = {
            mastery = 100

			#可写支持的单位类型，category_XXX={}
            category_all_infantry = { #所有步兵
            }

			#可写单独修饰符，当此阶段完成时立即给予的效果
            experience_gain_army_unit_factor = 0.05
        }

		#第二阶段
        TAG_army_doctrine_reward_2 = {
            mastery = 100
        }

		#第三阶段
        TAG_army_doctrine_reward_3 = {
            mastery = 100
        }

		#第四阶段
        TAG_army_doctrine_reward_4 = {
            mastery = 100
        }

		#第五阶段
        TAG_army_doctrine_reward_5 = {
            mastery = 100
        }
    }
}


子学说类型定义
#陆军
infantry = 步兵子学说
combat_support = 战场支援子学说
armor = 装甲子学说
operations = 作战子学说
#海军
submarines = 潜艇子学说
screens = 屏卫舰子学说
carriers = 航母子学说
capital_ships = 主力舰子学说
#空军
fighter_aircraft = 战斗机子学说
strike_aircraft = 攻击机子学说
medium_aircraft = 中型飞机子学说
heavy_aircraft = 重型飞机子学说


子学说单位定义
# ================================================================
# 00_categories.txt —— 全注释参考版（HOI4 单位类别白名单）
#
# 【重要】本文件是【参考资料】，不要放进 mod 的 common/unit_tags/！
# 放进 mod 会覆盖原版类别定义，可能引发严重问题。
# 正确用途：子学说/科技/国策里写 category key 时，从这里查合法 key。
#
# 注释格式：【key = 中文名 = 包含哪些单位/作用】
# 标注"待确认"的条目为推测，请以游戏内实际效果为准。
# ================================================================
sub_unit_categories = {
	category_tanks                          # 【坦克 = 所有坦克单位（轻/中/重/超重坦克）】
	category_light_infantry                 # 【轻步兵 = 轻步兵营】
	category_front_line                     # 【前线营 = 一线作战营（步兵、骑兵等主战营）】
	category_all_infantry                   # 【所有步兵 = 全体步兵类单位（含摩托化/机械化步兵）】
	category_support_battalions             # 【支援营 = 支援连/营（炮兵连、工兵连、侦察连等）】
	category_militia                        # 【民兵 = 民兵/国民军】
	category_all_armor                      # 【所有装甲 = 全体装甲车辆单位（坦克+坦克歼击车+突击炮等）】
	category_army                           # 【陆军通用 = 所有陆军单位的通用标签】
	category_line_artillery                 # 【线列炮兵 = 主力炮兵营】
	category_artillery                      # 【炮兵 = 炮兵类单位（含线列/支援炮兵）】
	category_fighter                        # 【战斗机 = 制空战斗机】
	category_heavy_fighter                  # 【重型战斗机 = 重型/截击战斗机】
	category_cas                            # 【对地攻击机 = CAS 俯冲轰炸/攻击机】
	category_special_forces                 # 【特种部队 = 山地师/伞兵/海军陆战队/游骑兵等】
	category_nav_bomber                     # 【海军轰炸机 = 鱼雷/俯冲轰炸机的海军型】
	category_tac_bomber                     # 【战术轰炸机 = 中型战术轰炸机】
	category_strat_bomber                   # 【战略轰炸机 = 重型战略轰炸机】
	category_scout_plane                    # 【侦察机 = 空中侦察机】
	category_recon                          # 【侦察 = 侦察连/侦察单位】
	category_mountaineers                   # 【山地师 = 山地步兵】
	category_paratroopers                   # 【伞兵 = 空降部队】
	category_marines                        # 【海军陆战队 = 两栖登陆步兵】
	category_anti_air                       # 【防空 = 防空炮营/高射炮单位】
	category_amphibious_tanks               # 【两栖坦克 = 水陆两用坦克】
	category_support_artillery              # 【支援炮兵 = 炮兵支援连】
	category_cavalry                        # 【骑兵 = 骑马部队】
	category_bus                            # 【巴士？= 用途待确认（可能是运输/客车类单位）】
	category_vehicle_infantry               # 【车辆化步兵 = 乘坐车辆的步兵（摩托化/机械化步兵）】
	category_special_forces_leg_infantry    # 【特种部队徒步步兵 = 特种部队中的徒步步兵类别】
	category_mobile_and_mobile_combat_sup   # 【机动与机动战斗支援 = 摩托化/机械化单位及其机动支援连】
	category_infantry_and_bicycle           # 【步兵与自行车 = 步兵及自行车单位】
	category_self_propelled_artillery       # 【自行火炮 = SPG 自行火炮】
	category_self_propelled_anti_air        # 【自行防空炮 = SPAA 自行高炮】
	category_tank_destroyers                # 【坦克歼击车 = TD 反坦克装甲车辆】
	category_helicopter_support_companies   # 【直升机支援连 = 直升机运输/攻击支援连】
	category_rangers                        # 【游骑兵 = 精英侦察/突击步兵】
	category_anti_tank                      # 【反坦克 = 反坦克炮单位】
	category_mobile_anti_tank               # 【机动反坦克 = 自行/机动反坦克炮】
	category_rocket_artillery               # 【火箭炮 = 火箭炮单位】
	category_carrier_fighter                # 【舰载战斗机 = 航母搭载的战斗机】
	category_carrier_cas                    # 【舰载对地攻击机 = 航母搭载的 CAS】
	category_carrier_nav_bomber             # 【舰载海军轰炸机 = 航母搭载的海军轰炸机】
	category_maritime_patrol_bomber         # 【海上巡逻轰炸机 = 反潜巡逻机】
	category_marines_and_amphibious         # 【海军陆战队与两栖 = 两栖作战单位合集】
	category_divisional_support_battalions  # 【师属支援营 = 师级支援单位】
	category_regimental_support_battalions  # 【团属支援营 = 团级支援单位】
	category_tank_destroyer_regimental_support # 【团属坦克歼击支援 = 团级 TD 支援单位】
	category_self_propelled_anti_air_regimental_support # 【团属自行防空支援 = 团级 SPAA 支援单位】
	category_regimental_support_artillery   # 【团属炮兵支援 = 团级炮兵支援单位】
}
