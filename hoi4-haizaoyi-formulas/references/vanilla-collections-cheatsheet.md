# -*- coding: utf-8 -*-
# ============================================================================
#  原版 Scripted Collections 速查表（阵营目标/宣言直接用）
#  引用方式：ratio_progress 里写  total_amount_collection = collection:名字
#  作用域：ROOT = 阵营领袖
# ============================================================================


# ==================== 一、内置集合（game: / country:，不用定义） ====================
game:empty = 空集合
game:all_countries = 游戏里所有现存国家
game:all_possible_countries = 所有可能存在的国家（含未释放的tag）
game:all_states = 游戏里所有州
country:faction_members = 当前国家所在阵营的全部成员


# ==================== 二、大洲成对：左=该大洲全部，右=阵营已控制 ====================
# 用法：total_amount_collection = 左边，completed_amount_collection = 右边
states_in_europe = 欧洲的所有州
faction_states_in_europe = 阵营已控制的欧洲州

states_in_asia = 亚洲的所有州
faction_states_in_asia = 阵营已控制的亚洲州

states_in_africa = 非洲的所有州
faction_states_in_africa = 阵营已控制的非洲州

states_in_americas = 美洲（北美+南美）的所有州
faction_states_in_americas = 阵营已控制的美洲州

states_in_middle_east = 中东的所有州
faction_states_in_middle_east = 阵营已控制的中东州

states_in_the_baltics = 波罗的海的所有州
faction_states_in_the_baltics = 阵营已控制的波罗的海州

states_in_the_nordics = 北欧的所有州
faction_states_in_the_nordics = 阵营已控制的北欧州

states_on_my_continent = 与领袖同大洲的所有州
faction_states_on_my_continent = 同大洲、已被领袖或盟友控制的州


# ==================== 三、同大洲按意识形态分的州 ====================
fascist_controlled_states_my_continent = 同大洲法西斯控制的州
communist_controlled_states_my_continent = 同大洲共产主义控制的州
anti_communist_controlled_states_my_continent = 同大洲反共产（民主+法西斯）控制的州
anti_fascist_controlled_states_my_continent = 同大洲反法西斯（民主+共产）控制的州

non_fascist_controlled_states_on_my_continent = 同大洲非法西斯控制的州
non_communist_controlled_states_on_my_continent = 同大洲非共产主义控制的州
non_democratic_controlled_states_on_my_continent = 同大洲非民主控制的州


# ==================== 四、国家类集合 ====================
world_at_peace_countries = 世界上没在打仗的国家
world_democratic_countries = 世界所有民主制国家
world_uncapitulated_democratic_countries = 世界未投降的民主国家
world_uncapitulated_democratic_countries_and_dominions = 世界未投降的民主国家+自治领
world_communist_countries = 世界所有共产主义国家
world_non_communist_countries = 世界所有非共产主义国家
world_non_communist_states = 非共产主义者控制的州

democratic_faction_members = 阵营内民主制成员
uncapitulated_democratic_faction_members = 阵营内未投降的民主制成员

countries_my_continent = 与领袖同大洲的所有国家
communist_or_capitulated_countries_my_continent = 同大洲共产主义或已投降国家

europe_non_aligned_countries = 欧洲中立国
countries_asia = 亚洲国家
communist_countries_asia = 亚洲共产主义国家
non_communist_or_capitulated_countries_asia = 亚洲非共产或已投降国家
countries_china = 中国相关国家


# ==================== 五、核心/边境/邻接类州 ====================
faction_owned_core_states = 阵营成员拥有的核心州
faction_controlled_non_core_states = 阵营控制的非核心州
country_and_all_subjects_controlled_non_core_states = 国家及其附庸国控制的非核心州
states_controlled_by_faction_member_and_core_holder = 阵营成员控制、且该州是其核心的州
neighboring_states_to_leader = 与领袖相邻的州
puppet_controlled_border_states = 傀儡控制的边境州


# ==================== 六、DLC 特色地区成对（左=地区全部，右=阵营已控制） ====================
controllable_balkan_states = 巴尔干可控州
faction_controlled_balkan_states = 阵营已控制的巴尔干州

controllable_mare_nostrum_states = 我们的海（地中海）可控州
faction_controlled_mare_nostrum_states = 阵营已控制的我们的海州

controllable_pax_romana_states = 罗马和平可控州
faction_controlled_pax_romana_states = 阵营已控制的罗马和平州

comintern_controllable_border_states = 共产国际边境可控州
comintern_controlled_border_states = 阵营已控制的共产国际边境州

controllable_central_powers_border_states = 中欧列强边境可控州
central_powers_controlled_central_powers_border_states = 非中欧列强控制的边境州

african_states = 非洲所有州
non_colonial_power_controlled_african_states = 非殖民列强控制的非洲州

all_islamic_countries = 所有伊斯兰国家
islamic_faction_members = 阵营内伊斯兰国家

potential_habsburg_countries_total = 潜在哈布斯堡国家总数
habsburg_countries_in_our_faction = 阵营内的哈布斯堡国家


# ==================== 七、其他特定地区州 ====================
POL_between_the_seas_states = 波兰"海间联邦"地区州
faction_controlled_between_the_seas_states = 阵营已控制的海间联邦州

china_potential_core_states = 中国潜在核心州
china_potential_core_mainland_states = 中国潜在核心本土州（除台湾）
china_core_states_controlled_by_faction_leader_ideology = 阵营领袖意识形态控制的中国核心州

world_non_fascist_controlled_states = 非法西斯者控制的州

states_in_oceania = 大洋洲的州
states_in_asia_and_oceania = 亚洲+大洋洲的州

the_northern_mandate_states = 北方委任统治州
the_southern_mandate_states = 南方委任统治州
the_greater_game_states = 大博弈州


# ==================== 配套触发器/效果 ====================
# collection_size = { size > 数字 }   # 判断集合大小（集合里有几个元素）
# every_collection_element = { ... }  # 遍历集合里每个元素执行效果
