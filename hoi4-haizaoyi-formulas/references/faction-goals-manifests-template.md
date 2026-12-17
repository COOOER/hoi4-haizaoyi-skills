every_faction_member = {
    limit = { is_faction_leader = yes }
    # 进到这里，THIS 就是当前阵营的领袖
    add_political_power = 100
}


#  阵营宣言模板（Manifest = 阵营核心纲领）
faction_manifest_XXX = {            # 宣言ID = 全游戏唯一标识 = 引擎用它区分每个宣言，目前用在阵营模板中
	is_manifest = yes                # is_manifest = 宣言标记 = 写yes才是纲领，不写就是普通目标
	name = XXX_manifest_name         # name = 名称本地化
	description = XXX_manifest_desc # description = 描述本地化


	# 【ratio_progress = 进度计算 = 决定宣言完成了百分之几】
	# 公式：进度 = 已完成数 ÷ 总数
	ratio_progress = {
		total_amount = 8             # total_amount = 总数 = 固定数字（和集合二选一）
		# total_amount_collection = 集合ID   # 换写法：总数 = 该集合元素个数

		# completed_amount = 变量名          # completed_amount = 已完成数（和集合二选一）
		completed_amount_collection = XXX_joined_tags  # 换写法：已完成数 = 满足条件的元素数

		# range = { min = 0.1 max = 0.8 }   # 进度映射：比值≤min→进度0%，≥max→进度100%

		# ==================================================
		# 【scale = 进度奖励 = 进度越高给越多，100%吃满，线性】
		# ==================================================
		scale = {
			stability_factor = 0.15            # stability_factor = 稳定度
			trade_opinion_factor = 0.25        # trade_opinion_factor = 贸易态度
		}

		# ==================================================
		# 【reversed = 进度惩罚 = 进度越低给越多，0%吃满，反向线性】
		# ==================================================
		reversed = {
			stability_factor = -0.15           # 进度0%时的惩罚
		}

		# ==================================================
		# 【progress_sections = 进度阶段 = 进度到某段额外触发】
		# ==================================================
		progress_sections = {
			fulfilled = {             # 阶段名 = 会做成本地化键
				min = 0.75            # min = 进度≥75%进入此段
				# max = 1.0           # max = 进度>此值离开此段（默认1.0）
				modifier = {
					drift_defence_factor = 0.15   # 该阶段生效时的修正
				}
				# rule = 阵营规则ID    # 该阶段可顺带启用一条阵营规则
			}
		}
	}
}


# ============================================================================
#  二、阵营目标模板（一次性完成型，最常用）
# ============================================================================
XXX_goal_stabilize = {             # 目标ID = 全游戏唯一标识
	name = XXX_goal_stabilize       # name = 名称本地化key
	description = XXX_goal_stabilize_desc  # description = 描述本地化key
	category = short_term           # category = 分类 = short_term短期 / medium_term中期 / long_term长期
	group = FOCUS_FILTER_POLITICAL # group = 筛选图标 = 写国策筛选名可白嫖现成图标
	# ==================================================
	# 【visible = 显示条件 = 是否出现在可选列表里】
	# ROOT=阵营领袖(国家)  FROM=打开UI的阵营成员(国家)
	# ==================================================
	visible = {
		tag = MYTAG                 # 例：只有领袖是MYTAG时才刷出此目标
	}

	# ==================================================
	# 【available = 可选条件 = 列表里能否被点选】
	# ROOT=阵营领袖  FROM=阵营成员
	# ==================================================
	available = {
		ROOT = { has_war = no }     # 例：没在打仗才能选
	}

	ai_will_do = {
		factor = 100               # factor = 基础权重
	}

	cancel = { }                    # cancel = 取消条件 = 满足则自动从目标列表移除
	cancel_effect = { }             # cancel_effect = 此目标被取消时执行一次效果
	select_effect = { }             # select_effect = 此目标被选中时执行一次效果
	remove_effect = { }             # remove_effect = 此目标被移除时执行一次效果
	auto_complete = yes             # auto_complete = 自动完成 = 条件达成自动打勾
	completed = {	#完成条件
		TAG = { has_country_flag = xxx_done }   # 例：打了某个flag就算完成
	}
	complete_effect = {	#完成效果
		TAG = { add_political_power = 150 }
	}

	completed = {
		collection_size = {
			collection = my_continent_puppets   # 查这个集合
			size = 5                            # 里面有5个元素就完成
		}
	}
}


# ============================================================================
#  三、阵营目标模板（持续进度型，带进度条）
#  把上面那个目标的 completed/complete_effect 换成下面两块即可
# ============================================================================
# XXX_goal_rebuild = {
# 	category = medium_term
#
# 	auto_complete = yes            # 进度到100%自动完成
#
# 	ratio_progress = {
# 		total_amount = 50          # total_amount = 要造50艘船
# 		completed_amount = my_built_var   # completed_amount = 用变量统计已造数
# 	}
#
# 	complete_effect = {
# 		MYTAG = { add_political_power = 100 }
# 	}
# }


# ============================================================================
#  四、阵营模板（把宣言+目标挂进阵营，放 common/faction_templates/）
# ============================================================================
xxx_league_template = {             # 模板ID = 创建阵营时用
	name = "XXX_league_name"       # name = 阵营名本地化key

	visible = { tag = MYTAG }      # visible = 这个模板何时在建国界面显示
	available = { has_war = no }   # available = 何时可被选

	manifest = faction_manifest_XXX   # manifest = 挂哪个宣言（填上面一的ID）

	goals = {                       # goals = 开局自带哪些目标（填上面二/三的ID）
		XXX_goal_stabilize
	}

	# default_rules = { my_rule }   # default_rules = 默认启用的阵营规则（可选）
}

#  【让阵营真正被创建】在事件/决议/国策效果里写：
#     MYTAG = { create_faction_from_template = xxx_league_template }
#  【中途加目标】 add_faction_goal = XXX_goal_rebuild
#  【中途换宣言】 set_faction_manifest = faction_manifest_XXX


# ============================================================================
#  附录：目标类型（直接白嫖原版图案）
# ============================================================================
#  FOCUS_FILTER_POLITICAL          # 政治
#  FOCUS_FILTER_ARMY               # 陆军
#  FOCUS_FILTER_NAVY               # 海军
#  FOCUS_FILTER_AIR                # 空军
#  FOCUS_FILTER_EXTERNAL           # 对外
#  FOCUS_FILTER_INDUSTRY           # 工业
#  FOCUS_FILTER_MANPOWER            # 人力


# ============================================================================
#  附录：专属触发器 / 效果
# ============================================================================
#  触发器：
#    faction_manifest_fulfillment   # 比较宣言完成度 vs 数值
#    has_faction_goal               # 是否有某条活跃/已完成的目标
#    has_completed_faction_goal     # 是否已完成某条目标
#    faction_goal_fulfillment       # 检查某条目标完成度
#  效果：
#    set_faction_manifest = ID       # 更换阵营纲领
#    add_faction_goal = ID           # 加一条目标
#    remove_faction_goal = ID        # 移除一条目标
