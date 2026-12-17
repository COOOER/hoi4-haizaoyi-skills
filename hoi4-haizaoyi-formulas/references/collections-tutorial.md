# -*- coding: utf-8 -*-
# ============================================================================
#  HOI4 脚本集合（Collections）编写教程
#  作用：定义一张"实时符合条件的东西清单"，给阵营目标/宣言的进度条数个数
#  文件位置：common/collections/  下新建 .txt
#  引用方式：ratio_progress 里写  total_amount_collection = collection:名字
# ============================================================================


# ==================== 一、集合到底是什么 ====================
#  集合 = 一张动态清单，里面装着"现在游戏世界里满足某条件的所有东西"
#  东西要么是 国家，要么是 州。
#  游戏每天自动数这张清单有多长（size），不用你手动加。
#
#  打比方：集合就是个漏斗
#    input     = 倒进去一堆东西（起点）
#    operators = 一步步转换/筛选（漏斗里的筛子）
#    流出来的  = 最终清单，size 就是个数
# ============================================================================


# ==================== 二、最小骨架 ====================
集合名 = {
	input = game:all_countries    # 起点：从哪堆东西开始
	operators = {                 # 流水线：转换 + 筛选
		limit = {
			# 条件触发器，留下满足的
		}
	}
}


# ==================== 三、input（起点）写法 ====================
input = game:empty               # 空集合
input = game:all_countries       # 起点：全世界所有国家
input = game:all_possible_countries  # 起点：所有可能存在的国家（含未释放tag）
input = game:all_states          # 起点：全世界所有州
input = game:scope               # 起点：当前正在跑这个集合的那个国家（比如阵营领袖）
input = collection:别的集合名      # 起点：拿另一个集合的结果继续加工


# ==================== 四、operators（流水线） ====================
#  operators 里写两种东西：
#  (A) 转换操作：把桶里的东西换一批/换类型
#  (B) limit = { }：按条件筛选
#  按从上到下顺序执行，像流水线一样一步步收窄。


# ---------- (A) 转换操作：国家 → 国家 ----------
# 作用：还是国家，只是换了一批
faction_members                = 当前国家所在阵营的所有成员
subjects                       = 当前国家的所有附庸国
country_and_all_subjects       = 当前国家 + 它的所有附庸国
allies                         = 所有盟友
enemies                        = 所有敌人
neighbors                      = 陆地相邻的国家
occupied_countries              = 被当前国家占领的国家
majors                         = 所有主要国家（列强）


# ---------- (A) 转换操作：国家 → 州 ----------
# 作用：把国家拆成它的州（类型从"国家"变"州"）
owned_states                   = 它拥有的州
controlled_states              = 它控制的州（含占领的）
owned_controlled_states        = 它拥有并控制的州
core_states                    = 它的核心州
neighbors_owned                = 与它相邻的州


# ---------- (A) 转换操作：州 → 国家 ----------
core_countries                 = 对这个州宣称为核心的国家


# ---------- (B) limit = { } 筛选 ----------
#  limit 里写任何普通触发器，留下满足条件的，扔掉不满足的。
#  桶里是国家就筛国家属性，桶里是州就筛州属性。
#
#  常用条件：
#    has_government = democratic     # 民主制 / fascism / communism / neutrality
#    has_capitulated = no             # 没投降
#    is_subject_of = ROOT             # 是ROOT的附庸
#    is_puppet = no                   # 不是附庸（独立）
#    has_war = no                     # 没在打仗
#    is_on_continent = europe         # 在欧洲（asia/africa/north_america/south_america/oceania）
#    is_core_of = PREV                # 是PREV的核心
#    original_tag = SOV               # 原始tag是某个国家
#    controller = { has_war = no }    # 控制者没在打仗（嵌套判断）
#
#  作用域：limit 里 SCOPE = 当前被筛的那个元素
#          ROOT  = 打开集合的那个国家（阵营领袖）
#          PREV  = 上一层作用域


# ---------- 跳转操作 ----------
capital_scope = { ... }        # 跳到国家的首都州，在里面写条件
# 例子：
#  capital_scope = {
#      is_on_same_continent_as = ROOT   # 首都和ROOT同大洲
#  }


# ==================== 五、完整例子 ====================

# ---------- 例子1：阵营内没投降的民主成员 ----------
# 用途：数"阵营里有几个没投降的民主国家"
uncapitulated_democratic_faction_members = {
	input = game:scope              # 起点：阵营领袖自己
	operators = {
		faction_members             # 转换：领袖 → 阵营所有成员
		limit = {
			has_government = democratic   # 只要民主制
			has_capitulated = no          # 只要没投降
		}
	}
}
# 流水线：[领袖] → [阵营所有成员] → 筛掉非民主/已投降的 → 最终清单


# ---------- 例子2：阵营控制的欧洲州 ----------
# 用途：数"阵营在欧洲控制了几个州"
faction_controlled_europe_states = {
	input = game:scope              # 起点：阵营领袖
	operators = {
		faction_members             # 转换：领袖 → 阵营成员（还是国家）
		controlled_states           # 转换：每个国家 → 它控制的州（变成州了）
		limit = {
			is_on_continent = europe    # 只要在欧洲的州
		}
	}
}
# 流水线：[领袖] → [成员们] → [每人控制的州] → 筛欧洲的 → 最终清单


# ---------- 例子3：本大洲的附庸国（你要的傀儡国） ----------
# 用途：数"我有几个同大洲的傀儡国"
my_continent_puppets = {
	input = game:all_countries      # 起点：全世界所有国家
	operators = {
		limit = {
			is_subject_of = ROOT            # 是我的附庸
			capital_scope = {
				is_on_same_continent_as = ROOT   # 首都和我同大洲
			}
		}
	}
}
# 注意：从头到尾都是国家，所以不需要任何转换操作，一个 limit 搞定


# ---------- 例子4：某片地区总共有几个州（当 total 用） ----------
# 用途：给 total_amount_collection 当"总数"
my_continent_all_states = {
	input = game:all_states         # 起点：全世界所有州
	operators = {
		limit = {
			is_on_same_continent_as = ROOT   # 和领袖同大洲的州
		}
	}
}
# 搭配例子5一起用：
#   total_amount_collection     = my_continent_all_states     （本大洲总共几个州）
#   completed_amount_collection = faction_controlled_my_continent （阵营控制了几个）


# ==================== 六、在阵营目标里怎么用 ====================
#
# 情况A：总数写死，已完成数自动数集合
#
#  faction_goal_x = {
#      ratio_progress = {
#          total_amount = 5                          # 目标：5个
#          completed_amount_collection = my_continent_puppets  # 自动数集合
#      }
#  }
#
# 情况B：总数和完成数都用集合（占领地区类）
#
#  faction_goal_y = {
#      ratio_progress = {
#          total_amount_collection = my_continent_all_states        # 本大洲总州数
#          completed_amount_collection = faction_controlled_my_continent  # 阵营控制数
#      }
#  }
#
# 情况C：做到几成就算完成（range）
#
#  ratio_progress = {
#      total_amount = 10
#      completed_amount_collection = my_settled
#      range = { max = 0.5 }     # 做5个(50%)就算满，不用做满10个
#  }


# ==================== 七、name 字段（UI 显示名） ====================
#  name = COLLECTION_XXX 是个本地化键，写在集合定义最后一行。
#  作用：阵营目标进度条旁边显示这个名字，告诉玩家"在数什么"。
#  不写也能工作，但 UI 上会显示原始 ID，玩家看不懂。
#
#  例子：
#
#  my_continent_puppets = {
#      input = game:all_countries
#      operators = {
#          limit = {
#              is_subject_of = ROOT
#              capital_scope = {
#                  is_on_same_continent_as = ROOT
#              }
#          }
#      }
#      name = COLLECTION_MY_PUPPETS    # ← 加这行
#  }
#
#  然后在 localisation/ 下新建 yml 文件配中文：
#
#  l_simp_chinese:
#   COLLECTION_MY_PUPPETS:0 "本大洲傀儡国"
#
#  游戏里进度条就会显示：
#      3 / 5
#      本大洲傀儡国
#
#  注意：yml 文件必须是 UTF-8 BOM 编码，否则游戏读不到。


# ==================== 八、原版 name 键名参考（直接抄） ====================
#  这些是原版已经配好中文的 name 键，你定义集合时可以直接用：
#
#  COLLECTION_ALL_COUNTRIES = 所有国家
#  COLLECTION_ALL_STATES = 所有地区
#  COLLECTION_FACTION_MEMBERS = 阵营成员
#  COLLECTION_DEMOCRATIC_FACTION_MEMBERS = 民主阵营成员
#  COLLECTION_WORLD_DEMOCRATIC_COUNTRIES = 民主国家
#  COLLECTION_WORLD_COMMUNIST_COUNTRIES = 所有共产主义国家
#  COLLECTION_STATES_IN_EUROPE = 所有欧洲地区
#  COLLECTION_FACTION_CONTROLLED_STATES_IN_EUROPE = 我们控制的欧洲地区
#  COLLECTION_STATES_IN_ASIA = 亚洲所有地区
#  COLLECTION_FACTION_CONTROLLED_STATES_IN_ASIA = 我们控制的亚洲地区
#  COLLECTION_STATES_IN_AFRICA = 所有非洲地区
#  COLLECTION_FACTION_CONTROLLED_STATES_IN_AFRICA = 我们控制的非洲地区
#  COLLECTION_STATES_IN_AMERICAS = 所有北美洲与南美洲地区
#  COLLECTION_FACTION_CONTROLLED_STATES_IN_AMERICAS = 我们控制的北美洲与南美洲地区
#  COLLECTION_STATES_MY_CONTINENT = [ROOT.GetCountryContinent]的地区
#  COLLECTION_FACTION_STATES_MY_CONTINENT = 阵营控制的[ROOT.GetCountryContinent]地区
#  COLLECTION_NEIGHBORING_STATES = 阵营领导者接壤的地区
#  COLLECTION_ISLAMIC_FACTION_MEMBERS = 我们阵营中的伊斯兰国家
#
#  你自己写新集合时，name 键名自己起，记得在 yml 里配中文。


# ==================== 九、常见坑 ====================
#
# 1. 桶里是国家，就不能筛州属性；是州就不能筛国家属性。
#    想换类型就加一行转换（controlled_states 等）。
#
# 2. limit 是"筛选"不是"转换"，它不改变桶里东西的类型。
#
# 3. ROOT = 打开集合的那个国家（阵营领袖）。
#    PREV  = 上一层作用域。
#
# 4. 集合是实时算的，每天游戏自动更新，不用手动 add/remove。
#
# 5. 引用自己写的集合要写  collection:集合名；
#    内置的才写 game:xxx 或 country:xxx。
#
# 6. 改完集合后，阵营目标里引用时别漏了 collection: 前缀。
