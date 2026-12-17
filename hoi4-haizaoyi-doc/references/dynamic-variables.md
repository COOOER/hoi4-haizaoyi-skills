# HOI4 动态变量 Dynamic Variable 速查（含代码示例，384 条）

> 来源: https://hoi4doc.dev/  （官方脚本语法库，英文原文描述 + 代码示例）
> 用法: 关键字搜索 `grep -n "关键字" 本文件`；条目含**作用域 / 目标 / 代码示例 / 相关条目**。
> 中文含义速查另见技能内同主题简表（如 effects-list.md、modifiers-list-full.md、triggers-list.md）。

---

## agency_upgrade_number

> 路径: Dynamic Variables
> **作用域**: Country

Checks the number of upgrade done in the intelligence agency.

Source: Dynamic Variables Documentation

**相关条目**: agency_upgrade_number（Trigger）；agency_upgrade_time（Modifier）；has_done_agency_upgrade（Trigger）；upgrade_intelligence_agency（Effect）；set_faction_upgrade（Effect）；faction_upgrade_level（Trigger）；has_intelligence_agency（Trigger）；equipment_upgrade_xp_cost（Modifier）

---

## ai_attitude_allied_weight

> 路径: Dynamic Variables
> **作用域**: Country

weight for an ai attitude attitude_alliedagainst country. Example: GER.ai_attitude_allied_weight@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_attitude_hostile_weight（Dynamic Variable）；ai_attitude_neutral_weight（Dynamic Variable）；ai_attitude_friendly_weight（Dynamic Variable）；ai_attitude_outraged_weight（Dynamic Variable）；ai_attitude_protective_weight（Dynamic Variable）；ai_attitude_threatened_weight（Dynamic Variable）；all_allied_country（Trigger）；any_allied_country（Trigger）

---

## ai_attitude_friendly_weight

> 路径: Dynamic Variables
> **作用域**: Country

weight for an ai attitude attitude_friendlyagainst country. Example: GER.ai_attitude_friendly_weight@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_attitude_allied_weight（Dynamic Variable）；ai_attitude_hostile_weight（Dynamic Variable）；ai_attitude_neutral_weight（Dynamic Variable）；ai_attitude_outraged_weight（Dynamic Variable）；ai_attitude_protective_weight（Dynamic Variable）；ai_attitude_threatened_weight（Dynamic Variable）；ai_attitude_wants_ally（Dynamic Variable）；ai_attitude_wants_ignore（Dynamic Variable）

---

## ai_attitude_hostile_weight

> 路径: Dynamic Variables
> **作用域**: Country

weight for an ai attitude attitude_hostileagainst country. Example: GER.ai_attitude_hostile_weight@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_attitude_allied_weight（Dynamic Variable）；ai_attitude_neutral_weight（Dynamic Variable）；ai_attitude_friendly_weight（Dynamic Variable）；ai_attitude_outraged_weight（Dynamic Variable）；ai_attitude_protective_weight（Dynamic Variable）；ai_attitude_threatened_weight（Dynamic Variable）；ai_attitude_wants_ally（Dynamic Variable）；ai_attitude_wants_ignore（Dynamic Variable）

---

## ai_attitude_is_threatened

> 路径: Dynamic Variables
> **作用域**: Country

returns 1 if ai is threatened

Source: Dynamic Variables Documentation

**相关条目**: ai_attitude_threatened_weight（Dynamic Variable）；ai_attitude_wants_ally（Dynamic Variable）；ai_attitude_wants_ignore（Dynamic Variable）；ai_attitude_wants_weaken（Dynamic Variable）；ai_attitude_allied_weight（Dynamic Variable）；ai_attitude_wants_protect（Dynamic Variable）；ai_attitude_hostile_weight（Dynamic Variable）；ai_attitude_neutral_weight（Dynamic Variable）

---

## ai_attitude_neutral_weight

> 路径: Dynamic Variables
> **作用域**: Country

weight for an ai attitude attitude_neutralagainst country. Example: GER.ai_attitude_neutral_weight@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_attitude_allied_weight（Dynamic Variable）；ai_attitude_hostile_weight（Dynamic Variable）；ai_attitude_friendly_weight（Dynamic Variable）；ai_attitude_outraged_weight（Dynamic Variable）；ai_attitude_protective_weight（Dynamic Variable）；ai_attitude_threatened_weight（Dynamic Variable）；ai_attitude_wants_ally（Dynamic Variable）；ai_attitude_wants_ignore（Dynamic Variable）

---

## ai_attitude_outraged_weight

> 路径: Dynamic Variables
> **作用域**: Country

weight for an ai attitude attitude_outragedagainst country. Example: GER.ai_attitude_outraged_weight@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_attitude_allied_weight（Dynamic Variable）；ai_attitude_hostile_weight（Dynamic Variable）；ai_attitude_neutral_weight（Dynamic Variable）；ai_attitude_friendly_weight（Dynamic Variable）；ai_attitude_protective_weight（Dynamic Variable）；ai_attitude_threatened_weight（Dynamic Variable）；ai_attitude_wants_ally（Dynamic Variable）；ai_attitude_wants_ignore（Dynamic Variable）

---

## ai_attitude_protective_weight

> 路径: Dynamic Variables
> **作用域**: Country

weight for an ai attitude attitude_protectiveagainst country. Example: GER.ai_attitude_protective_weight@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_attitude_allied_weight（Dynamic Variable）；ai_attitude_hostile_weight（Dynamic Variable）；ai_attitude_neutral_weight（Dynamic Variable）；ai_attitude_friendly_weight（Dynamic Variable）；ai_attitude_outraged_weight（Dynamic Variable）；ai_attitude_threatened_weight（Dynamic Variable）；ai_attitude_wants_ally（Dynamic Variable）；ai_attitude_wants_ignore（Dynamic Variable）

---

## ai_attitude_threatened_weight

> 路径: Dynamic Variables
> **作用域**: Country

weight for an ai attitude attitude_threatenedagainst country. Example: GER.ai_attitude_threatened_weight@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_attitude_is_threatened（Dynamic Variable）；ai_attitude_allied_weight（Dynamic Variable）；ai_attitude_hostile_weight（Dynamic Variable）；ai_attitude_neutral_weight（Dynamic Variable）；ai_attitude_friendly_weight（Dynamic Variable）；ai_attitude_outraged_weight（Dynamic Variable）；ai_attitude_protective_weight（Dynamic Variable）；ai_attitude_wants_ally（Dynamic Variable）

---

## ai_attitude_wants_ally

> 路径: Dynamic Variables
> **作用域**: Country

returns 1 if ai wants ally

Source: Dynamic Variables Documentation

**相关条目**: ai_attitude_wants_ignore（Dynamic Variable）；ai_attitude_wants_weaken（Dynamic Variable）；ai_attitude_wants_protect（Dynamic Variable）；ai_attitude_wants_antagonize（Dynamic Variable）；ai_wants_divisions（Dynamic Variable）；ai_strategy_dont_defend_ally_borders（Dynamic Variable）；ai_strategy_force_defend_ally_borders（Dynamic Variable）；is_ally_with（Trigger）

---

## ai_attitude_wants_antagonize

> 路径: Dynamic Variables
> **作用域**: Country

returns 1 if ai wants antagonize

Source: Dynamic Variables Documentation

**相关条目**: ai_attitude_wants_ally（Dynamic Variable）；ai_attitude_wants_ignore（Dynamic Variable）；ai_attitude_wants_weaken（Dynamic Variable）；ai_attitude_wants_protect（Dynamic Variable）；ai_strategy_antagonize（Dynamic Variable）；ai_wants_divisions（Dynamic Variable）；ai_attitude_allied_weight（Dynamic Variable）

---

## ai_attitude_wants_ignore

> 路径: Dynamic Variables
> **作用域**: Country

returns 1 if ai wants ignore

Source: Dynamic Variables Documentation

**相关条目**: ai_attitude_wants_ally（Dynamic Variable）；ai_attitude_wants_weaken（Dynamic Variable）；ai_attitude_wants_protect（Dynamic Variable）；ai_attitude_wants_antagonize（Dynamic Variable）；ai_strategy_ignore（Dynamic Variable）；ai_strategy_ignore_claim（Dynamic Variable）；ai_wants_divisions（Dynamic Variable）

---

## ai_attitude_wants_protect

> 路径: Dynamic Variables
> **作用域**: Country

returns 1 if ai wants protect

Source: Dynamic Variables Documentation

**相关条目**: ai_attitude_wants_ally（Dynamic Variable）；ai_attitude_wants_ignore（Dynamic Variable）；ai_attitude_wants_weaken（Dynamic Variable）；ai_attitude_wants_antagonize（Dynamic Variable）；ai_strategy_protect（Dynamic Variable）；ai_wants_divisions（Dynamic Variable）；ai_attitude_allied_weight（Dynamic Variable）

---

## ai_attitude_wants_weaken

> 路径: Dynamic Variables
> **作用域**: Country

returns 1 if ai wants weaken

Source: Dynamic Variables Documentation

**相关条目**: ai_attitude_wants_ally（Dynamic Variable）；ai_attitude_wants_ignore（Dynamic Variable）；ai_attitude_wants_protect（Dynamic Variable）；ai_attitude_wants_antagonize（Dynamic Variable）；ai_wants_divisions（Dynamic Variable）；ai_attitude_allied_weight（Dynamic Variable）；ai_attitude_is_threatened（Dynamic Variable）

---

## ai_irrationality

> 路径: Dynamic Variables
> **作用域**: Country

check the ai irrationality value

Source: Dynamic Variables Documentation

**相关条目**: ai_irrationality（Trigger）

---

## ai_strategy_activate_crypto

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value activate_crypto against country. Example: GER.ai_strategy_activate_crypto@ENG

Source: Dynamic Variables Documentation

**相关条目**: crypto_strength（Modifier）；crypto_department_enabled（Modifier）；activate_advisor（Effect）；activate_mission（Effect）；activate_decision（Effect）；activate_shine_on_focus（Effect）；activate_mission_tooltip（Effect）；activate_targeted_decision（Effect）

---

## ai_strategy_alliance

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value alliance against country. Example: GER.ai_strategy_alliance@ENG

Source: Dynamic Variables Documentation

**相关条目**: alliance_strength_ratio（Dynamic Variable）；alliance_naval_strength_ratio（Dynamic Variable）；ai_strategy_ignore（Dynamic Variable）；ai_strategy_invade（Dynamic Variable）；ai_strategy_conquer（Dynamic Variable）；ai_strategy_contain（Dynamic Variable）

---

## ai_strategy_antagonize

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value antagonize against country. Example: GER.ai_strategy_antagonize@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_attitude_wants_antagonize（Dynamic Variable）；ai_strategy_ignore（Dynamic Variable）；ai_strategy_invade（Dynamic Variable）；ai_strategy_conquer（Dynamic Variable）；ai_strategy_contain（Dynamic Variable）；ai_strategy_protect（Dynamic Variable）；ai_strategy_support（Dynamic Variable）；ai_strategy_alliance（Dynamic Variable）

---

## ai_strategy_befriend

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value befriend against country. Example: GER.ai_strategy_befriend@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_strategy_ignore（Dynamic Variable）；ai_strategy_invade（Dynamic Variable）；ai_strategy_conquer（Dynamic Variable）；ai_strategy_contain（Dynamic Variable）；ai_strategy_protect（Dynamic Variable）；ai_strategy_support（Dynamic Variable）；ai_strategy_alliance（Dynamic Variable）；ai_strategy_influence（Dynamic Variable）

---

## ai_strategy_conquer

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value conquer against country. Example: GER.ai_strategy_conquer@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_strategy_ignore（Dynamic Variable）；ai_strategy_invade（Dynamic Variable）；ai_strategy_contain（Dynamic Variable）；ai_strategy_protect（Dynamic Variable）；ai_strategy_support（Dynamic Variable）；ai_strategy_alliance（Dynamic Variable）；ai_strategy_befriend（Dynamic Variable）；ai_strategy_influence（Dynamic Variable）

---

## ai_strategy_consider_weak

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value consider_weak against country. Example: GER.ai_strategy_consider_weak@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_strategy_ignore（Dynamic Variable）；ai_strategy_invade（Dynamic Variable）；ai_strategy_conquer（Dynamic Variable）；ai_strategy_contain（Dynamic Variable）；ai_strategy_protect（Dynamic Variable）；ai_strategy_support（Dynamic Variable）；ai_strategy_alliance（Dynamic Variable）；ai_strategy_befriend（Dynamic Variable）

---

## ai_strategy_contain

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value contain against country. Example: GER.ai_strategy_contain@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_strategy_ignore（Dynamic Variable）；ai_strategy_invade（Dynamic Variable）；ai_strategy_conquer（Dynamic Variable）；ai_strategy_protect（Dynamic Variable）；ai_strategy_support（Dynamic Variable）；ai_strategy_alliance（Dynamic Variable）；ai_strategy_befriend（Dynamic Variable）；ai_strategy_influence（Dynamic Variable）

---

## ai_strategy_declare_war

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value declare_war against country. Example: GER.ai_strategy_declare_war@ENG

Source: Dynamic Variables Documentation

**相关条目**: declare_war_on（Effect）；can_declare_war_on（Trigger）；enemy_declare_war_tension（Modifier）；ai_strategy_prepare_for_war（Dynamic Variable）；ai_strategy_ignore（Dynamic Variable）；ai_strategy_invade（Dynamic Variable）；ai_strategy_conquer（Dynamic Variable）；ai_strategy_contain（Dynamic Variable）

---

## ai_strategy_decrypt_target

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value decrypt_target against country. Example: GER.ai_strategy_decrypt_target@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_strategy_ignore（Dynamic Variable）；ai_strategy_invade（Dynamic Variable）；ai_strategy_conquer（Dynamic Variable）；ai_strategy_contain（Dynamic Variable）；ai_strategy_protect（Dynamic Variable）；ai_strategy_support（Dynamic Variable）；ai_strategy_alliance（Dynamic Variable）；ai_strategy_befriend（Dynamic Variable）

---

## ai_strategy_dont_defend_ally_borders

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value dont_defend_ally_borders against country. Example: GER.ai_strategy_dont_defend_ally_borders@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_strategy_force_defend_ally_borders（Dynamic Variable）；dont_lose_dig_in_on_attack（Modifier）；ai_attitude_wants_ally（Dynamic Variable）；is_ally_with（Trigger）；ai_get_ally_desire_factor（Modifier）；ai_call_ally_desire_factor（Modifier）；ai_join_ally_desire_factor（Modifier）；ai_strategy_ignore（Dynamic Variable）

---

## ai_strategy_force_defend_ally_borders

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value force_defend_ally_borders against country. Example: GER.ai_strategy_force_defend_ally_borders@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_strategy_dont_defend_ally_borders（Dynamic Variable）；ai_attitude_wants_ally（Dynamic Variable）；is_ally_with（Trigger）；ai_get_ally_desire_factor（Modifier）；ai_call_ally_desire_factor（Modifier）；ai_join_ally_desire_factor（Modifier）；ai_strategy_ignore（Dynamic Variable）；ai_strategy_invade（Dynamic Variable）

---

## ai_strategy_ignore

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value ignore against country. Example: GER.ai_strategy_ignore@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_strategy_ignore_claim（Dynamic Variable）；ai_attitude_wants_ignore（Dynamic Variable）；ai_strategy_invade（Dynamic Variable）；ai_strategy_conquer（Dynamic Variable）；ai_strategy_contain（Dynamic Variable）；ai_strategy_protect（Dynamic Variable）；ai_strategy_support（Dynamic Variable）；ai_strategy_alliance（Dynamic Variable）

---

## ai_strategy_ignore_claim

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value ignore_claim against country. Example: GER.ai_strategy_ignore_claim@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_strategy_ignore（Dynamic Variable）；ai_attitude_wants_ignore（Dynamic Variable）；any_claim（Trigger）；add_claim_by（Effect）；add_state_claim（Effect）；remove_claim_by（Effect）；remove_state_claim（Effect）；army_claim_attack_factor（Modifier）

---

## ai_strategy_influence

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value influence against country. Example: GER.ai_strategy_influence@ENG

Source: Dynamic Variables Documentation

**相关条目**: faction_influence_rank（Dynamic Variable）；faction_influence_ratio（Dynamic Variable）；faction_influence_score（Dynamic Variable）；ai_strategy_ignore（Dynamic Variable）；ai_strategy_invade（Dynamic Variable）；ai_strategy_conquer（Dynamic Variable）；ai_strategy_contain（Dynamic Variable）；ai_strategy_protect（Dynamic Variable）

---

## ai_strategy_invade

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value invade against country. Example: GER.ai_strategy_invade@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_strategy_ignore（Dynamic Variable）；ai_strategy_conquer（Dynamic Variable）；ai_strategy_contain（Dynamic Variable）；ai_strategy_protect（Dynamic Variable）；ai_strategy_support（Dynamic Variable）；ai_strategy_alliance（Dynamic Variable）；ai_strategy_befriend（Dynamic Variable）；ai_strategy_influence（Dynamic Variable）

---

## ai_strategy_occupation_policy

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value occupation_policy against country. Example: GER.ai_strategy_occupation_policy@ENG

Source: Dynamic Variables Documentation

**相关条目**: occupation_law（Trigger）；set_occupation_law（Effect）；has_occupation_modifier（Trigger）；has_core_occupation_modifier（Trigger）；set_occupation_law_where_available（Effect）；has_mio_policy（Trigger）；add_mio_policy_cost（Effect）；set_mio_policy_cost（Effect）

---

## ai_strategy_prepare_for_war

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value prepare_for_war against country. Example: GER.ai_strategy_prepare_for_war@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_strategy_declare_war（Dynamic Variable）；ai_strategy_ignore（Dynamic Variable）；ai_strategy_invade（Dynamic Variable）；ai_strategy_conquer（Dynamic Variable）；ai_strategy_contain（Dynamic Variable）；ai_strategy_protect（Dynamic Variable）；ai_strategy_support（Dynamic Variable）；ai_strategy_alliance（Dynamic Variable）

---

## ai_strategy_protect

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value protect against country. Example: GER.ai_strategy_protect@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_attitude_wants_protect（Dynamic Variable）；ai_strategy_ignore（Dynamic Variable）；ai_strategy_invade（Dynamic Variable）；ai_strategy_conquer（Dynamic Variable）；ai_strategy_contain（Dynamic Variable）；ai_strategy_support（Dynamic Variable）；ai_strategy_alliance（Dynamic Variable）；ai_strategy_befriend（Dynamic Variable）

---

## ai_strategy_send_volunteers_desire

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value send_volunteers_desire against country. Example: GER.ai_strategy_send_volunteers_desire@ENG

Source: Dynamic Variables Documentation

**相关条目**: send_volunteers_tension（Modifier）；recall_volunteers_from（Effect）；has_volunteers_amount_from（Trigger）；army_experience_from_volunteers（Modifier）；ai_liberate_desire（Trigger）；ai_get_ally_desire_factor（Modifier）；ai_call_ally_desire_factor（Modifier）；ai_join_ally_desire_factor（Modifier）

---

## ai_strategy_support

> 路径: Dynamic Variables
> **作用域**: Country

ai strategy value support against country. Example: GER.ai_strategy_support@ENG

Source: Dynamic Variables Documentation

**相关条目**: ai_strategy_ignore（Dynamic Variable）；ai_strategy_invade（Dynamic Variable）；ai_strategy_conquer（Dynamic Variable）；ai_strategy_contain（Dynamic Variable）；ai_strategy_protect（Dynamic Variable）；ai_strategy_alliance（Dynamic Variable）；ai_strategy_befriend（Dynamic Variable）；ai_strategy_influence（Dynamic Variable）

---

## ai_wants_divisions

> 路径: Dynamic Variables
> **作用域**: Country

Will compare towards the amount of divisions an ai wants to have.

Source: Dynamic Variables Documentation

**相关条目**: ai_wants_divisions（Trigger）；ai_attitude_wants_ally（Dynamic Variable）；ai_attitude_wants_ignore（Dynamic Variable）；ai_attitude_wants_weaken（Dynamic Variable）；ai_attitude_wants_protect（Dynamic Variable）；ai_attitude_wants_antagonize（Dynamic Variable）；num_divisions（Dynamic Variable）；num_fake_intel_divisions（Dynamic Variable）

---

## air_chief

> 路径: Dynamic Variables
> **作用域**: Country

returns the currently hired air chief of the country

Source: Dynamic Variables Documentation

**相关条目**: is_air_chief（Trigger）；army_chief（Dynamic Variable）；navy_chief（Dynamic Variable）；is_army_chief（Trigger）；is_navy_chief（Trigger）；air_intel（Dynamic Variable）；air_experience（Dynamic Variable）；total_constructed_air_base（Dynamic Variable）

---

## air_experience

> 路径: Dynamic Variables
> **作用域**: Country

air experience of a country

Source: Dynamic Variables Documentation

**相关条目**: air_experience（Effect）；has_air_experience（Trigger）；experience_gain_air（Modifier）；experience_gain_air_factor（Modifier）；army_experience（Dynamic Variable）；navy_experience（Dynamic Variable）

---

## air_intel

> 路径: Dynamic Variables
> **作用域**: Country

air intel against a target country. example GER.air_intel@ENG

Source: Dynamic Variables Documentation

**相关条目**: army_intel（Dynamic Variable）；navy_intel（Dynamic Variable）；civilian_intel（Dynamic Variable）；num_fake_intel_divisions（Dynamic Variable）；intel_yield_factor_on_capture（Dynamic Variable）；add_intel（Effect）；intel_level_over（Trigger）；army_intel_factor（Modifier）

---

## alliance_naval_strength_ratio

> 路径: Dynamic Variables
> **作用域**: Country

Compares the estimated naval strength between the scope country, his allies and his enemies.

Source: Dynamic Variables Documentation

**相关条目**: alliance_naval_strength_ratio（Trigger）；alliance_strength_ratio（Dynamic Variable）；enemies_naval_strength_ratio（Dynamic Variable）；naval_strength_ratio（Trigger）；enemies_strength_ratio（Dynamic Variable）；strength_ratio（Trigger）

---

## alliance_strength_ratio

> 路径: Dynamic Variables
> **作用域**: Country

Compares the estimated army strength between the scope country, his allies and his enemies.

Source: Dynamic Variables Documentation

**相关条目**: alliance_strength_ratio（Trigger）；alliance_naval_strength_ratio（Dynamic Variable）；enemies_strength_ratio（Dynamic Variable）；enemies_naval_strength_ratio（Dynamic Variable）；strength_ratio（Trigger）；naval_strength_ratio（Trigger）

---

## allies

> 路径: Dynamic Variables
> **作用域**: Country

array of allies (faction members). prefer using faction_members instead

Source: Dynamic Variables Documentation

**相关条目**: enemies_of_allies（Dynamic Variable）

---

## amount_manpower_in_deployment_queue

> 路径: Dynamic Variables
> **作用域**: Country

Checks for amount manpower currently in deploymentview. amount_manpower_in_training > 10

Source: Dynamic Variables Documentation

**相关条目**: amount_manpower_in_deployment_queue（Trigger）；manpower（Dynamic Variable）；manpower_k（Dynamic Variable）；has_manpower（Dynamic Variable）；max_manpower（Dynamic Variable）；max_manpower_k（Dynamic Variable）；foreign_manpower（Dynamic Variable）；garrison_manpower_need（Dynamic Variable）

---

## amount_research_slots

> 路径: Dynamic Variables
> **作用域**: Country

check number of research current research slots

Source: Dynamic Variables Documentation

**相关条目**: amount_research_slots（Trigger）；original_research_slots（Dynamic Variable）；set_research_slots（Effect）；num_operative_slots（Dynamic Variable）；num_free_operative_slots（Dynamic Variable）；research_bonus（Dynamic Variable）；free_building_slots（Trigger）

---

## any_war_score

> 路径: Dynamic Variables
> **作用域**: Country

compares the warscore of all wars in a country to see if any fullfills the comparison condition 0-100 - Example: any_war_score > 40

Source: Dynamic Variables Documentation

**相关条目**: any_war_score（Trigger）；faction_influence_war_score_factor（Modifier）；pc_total_score（Dynamic Variable）；pc_current_score（Dynamic Variable）；faction_influence_score（Dynamic Variable）；add_autonomy_score（Effect）

---

## army_chief

> 路径: Dynamic Variables
> **作用域**: Country

returns the currently hired army chief of the country

Source: Dynamic Variables Documentation

**相关条目**: is_army_chief（Trigger）；air_chief（Dynamic Variable）；navy_chief（Dynamic Variable）；is_air_chief（Trigger）；is_navy_chief（Trigger）；army_intel（Dynamic Variable）；army_leaders（Dynamic Variable）；army_experience（Dynamic Variable）

---

## army_experience

> 路径: Dynamic Variables
> **作用域**: Country

army experience of a country

Source: Dynamic Variables Documentation

**相关条目**: army_experience（Effect）；has_army_experience（Trigger）；experience_gain_army（Modifier）；experience_gain_army_unit（Modifier）；experience_gain_army_factor（Modifier）；army_experience_from_volunteers（Modifier）；experience_gain_army_unit_factor（Modifier）；air_experience（Dynamic Variable）

---

## army_intel

> 路径: Dynamic Variables
> **作用域**: Country

army intel against a target country. example GER.army_intel@ENG

Source: Dynamic Variables Documentation

**相关条目**: army_intel_factor（Modifier）；army_intel_to_others（Modifier）；army_intel_decryption_bonus（Modifier）；air_intel（Dynamic Variable）；navy_intel（Dynamic Variable）；civilian_intel（Dynamic Variable）；num_fake_intel_divisions（Dynamic Variable）；intel_yield_factor_on_capture（Dynamic Variable）

---

## army_leaders

> 路径: Dynamic Variables
> **作用域**: Country

all army leaders of a country

Source: Dynamic Variables Documentation

**相关条目**: navy_leaders（Dynamic Variable）；show_unit_leaders_tooltip（Effect）；army_chief（Dynamic Variable）；army_intel（Dynamic Variable）；army_experience（Dynamic Variable）；army_attack_level（Dynamic Variable）；army_defense_level（Dynamic Variable）；deployed_army_manpower_k（Dynamic Variable）

---

## autonomy_ratio

> 路径: Dynamic Variables
> **作用域**: Country

autonomy of scope country. -1 if not a subject

Source: Dynamic Variables Documentation

**相关条目**: compare_autonomy_progress_ratio（Dynamic Variable）；add_autonomy_ratio（Effect）；fuel_ratio（Dynamic Variable）；energy_ratio（Dynamic Variable）；enemies_strength_ratio（Dynamic Variable）；alliance_strength_ratio（Dynamic Variable）；avg_unit_planning_ratio（Dynamic Variable）

---

## capital

> 路径: Dynamic Variables
> **作用域**: Country

capital state of the country

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_capital_ship（Dynamic Variable）；is_capital（Trigger）；set_capital（Effect）；navy_capital_ship_attack_factor（Modifier）；navy_capital_ship_defence_factor（Modifier）；navy_capital_ship_attack_factor_against（Modifier）；navy_capital_ship_defence_factor_against（Modifier）

---

## casualties

> 路径: Dynamic Variables
> **作用域**: Country

Check the amount of casualties a country has suffered in all of it's wars

Source: Dynamic Variables Documentation

**相关条目**: casualties（Trigger）；casualties_k（Dynamic Variable）；has_casualties_war_support（Dynamic Variable）；casualties_inflicted_by（Trigger）；weekly_casualties_war_support（Modifier）

---

## casualties_k

> 路径: Dynamic Variables
> **作用域**: Country

Check the amount of casualties in thousands a country has suffered in all of it's wars

Source: Dynamic Variables Documentation

**相关条目**: casualties_k（Trigger）；casualties（Dynamic Variable）；has_casualties_war_support（Dynamic Variable）；casualties_inflicted_by（Trigger）；weekly_casualties_war_support（Modifier）

---

## civilian_intel

> 路径: Dynamic Variables
> **作用域**: Country

civilian intel against a target country. example GER.civilian_intel@ENG

Source: Dynamic Variables Documentation

**相关条目**: civilian_intel_factor（Modifier）；civilian_intel_to_others（Modifier）；civilian_intel_decryption_bonus（Modifier）；num_of_civilian_factories（Dynamic Variable）；num_of_civilian_factories_in_cores（Dynamic Variable）；total_constructed_civilian_factory（Dynamic Variable）；num_of_available_civilian_factories（Dynamic Variable）；num_of_civilian_factories_available_for_projects（Dynamic Variable）

---

## command_power

> 路径: Dynamic Variables
> **作用域**: Country

total command power of country

Source: Dynamic Variables Documentation

**相关条目**: command_power（Trigger）；command_power_daily（Dynamic Variable）；add_command_power（Effect）；max_command_power（Modifier）；command_power_gain（Modifier）；max_command_power_mult（Modifier）；command_power_gain_mult（Modifier）

---

## command_power_daily

> 路径: Dynamic Variables
> **作用域**: Country

Checks if daily command power increase is more or less that specified value

Source: Dynamic Variables Documentation

**相关条目**: command_power_daily（Trigger）；command_power（Dynamic Variable）；add_command_power（Effect）；max_command_power（Modifier）；command_power_gain（Modifier）；max_command_power_mult（Modifier）；command_power_gain_mult（Modifier）

---

## compare_autonomy_progress_ratio

> 路径: Dynamic Variables
> **作用域**: Country

check if autonomy progress ratio is higher than value, example:

Source: Dynamic Variables Documentation

**相关条目**: compare_autonomy_progress_ratio（Trigger）；compare_autonomy_state（Trigger）；add_project_progress_ratio（Effect）；raid_reduce_project_progress_ratio（Effect）；autonomy_ratio（Dynamic Variable）；add_autonomy_ratio（Effect）；compare_intel_with（Trigger）；compare_ideology_with_faction（Trigger）

---

## controlled_states

> 路径: Dynamic Variables
> **作用域**: Country

array of controlled states

Source: Dynamic Variables Documentation

**相关条目**: controlled_states（Collection Operator）；num_controlled_states（Dynamic Variable）；owned_controlled_states（Dynamic Variable）；num_of_controlled_states（Dynamic Variable）；num_owned_controlled_states（Dynamic Variable）；num_of_controlled_factories（Dynamic Variable）；states（Dynamic Variable）

---

## convoy_threat

> 路径: Dynamic Variables
> **作用域**: Country

A trigger to check convoy threat for a country. Controlled by NAVAL_CONVOY_DANGER defines. Returns a value between 0 and 1. Example convoy_threat > 0.5

Source: Dynamic Variables Documentation

**相关条目**: convoy_threat（Trigger）；total_equipment_produced_convoy（Dynamic Variable）；threat（Dynamic Variable）；mine_threat（Dynamic Variable）；convoy_retreat_speed（Modifier）；convoy_escort_efficiency（Modifier）；convoy_raiding_efficiency_factor（Modifier）；underway_replenishment_convoy_cost（Modifier）

---

## convoys_destroyed

> 路径: Dynamic Variables
> **作用域**: Country

total number of convoys destroyed by this country

Source: Dynamic Variables Documentation

**相关条目**: has_convoys_war_support（Dynamic Variable）；weekly_convoys_war_support（Modifier）

---

## core_compliance

> 路径: Dynamic Variables
> **作用域**: Country

returns core compliance of target country

Source: Dynamic Variables Documentation

**相关条目**: core_compliance（Trigger）；compliance（Dynamic Variable）；compliance_speed（Dynamic Variable）；add_compliance（Effect）；set_compliance（Effect）；compliance_gain（Modifier）

---

## core_resistance

> 路径: Dynamic Variables
> **作用域**: Country

returns core resistance of target country

Source: Dynamic Variables Documentation

**相关条目**: core_resistance（Trigger）；core_states（Dynamic Variable）；core_countries（Dynamic Variable）；core_compliance（Dynamic Variable）；num_core_states（Dynamic Variable）；resistance（Dynamic Variable）；resistance_speed（Dynamic Variable）；resistance_target（Dynamic Variable）

---

## core_states

> 路径: Dynamic Variables
> **作用域**: Country

array of core states

Source: Dynamic Variables Documentation

**相关条目**: num_core_states（Dynamic Variable）；states（Dynamic Variable）；owned_states（Dynamic Variable）；num_owned_states（Dynamic Variable）；controlled_states（Dynamic Variable）；num_occupied_states（Dynamic Variable）；num_controlled_states（Dynamic Variable）；owned_controlled_states（Dynamic Variable）

---

## country_leader

> 路径: Dynamic Variables
> **作用域**: Country

returns the current country leader of the country

Source: Dynamic Variables Documentation

**相关条目**: is_country_leader（Trigger）；has_country_leader（Trigger）；country_leader_desc（Localization Formatter）；kill_country_leader（Effect）；can_be_country_leader（Trigger）；create_country_leader（Effect）；retire_country_leader（Effect）；add_country_leader_role（Effect）

---

## cryptology_defense_level

> 路径: Dynamic Variables
> **作用域**: Country

cryptology defense level of a country

Source: Dynamic Variables Documentation

**相关条目**: is_cryptology_department_active（Trigger）；defense_level（Dynamic Variable）；army_defense_level（Dynamic Variable）；defense_skill_level（Dynamic Variable）；add_defense（Effect）；naval_defense_factor（Modifier）；defense_bonus_against（Modifier）

---

## current_party_ideology_group

> 路径: Dynamic Variables
> **作用域**: Country

returns the token for current party ideology group

Source: Dynamic Variables Documentation

**相关条目**: highest_party_ideology（Dynamic Variable）；has_ideology_group（Trigger）；pc_current_score（Dynamic Variable）；potential_and_current_enemies（Dynamic Variable）；current_conscription_amount（Trigger）；has_orders_group（Dynamic Variable）；party_popularity（Dynamic Variable）

---

## days_decision_timeout

> 路径: Dynamic Variables
> **作用域**: Country

timeout in days for a specific timed decision, decision type token is defined in target. example: days_decision_timeout@SOV_propaganda_knowledge

Source: Dynamic Variables Documentation

**相关条目**: days_mission_timeout（Dynamic Variable）；add_days_mission_timeout（Effect）；num_days（Dynamic Variable）；days_since_capitulated（Dynamic Variable）；days_until_next_election（Dynamic Variable）；days_since_last_strategic_bombing（Dynamic Variable）；has_decision（Trigger）；remove_decision（Effect）

---

## days_mission_timeout

> 路径: Dynamic Variables
> **作用域**: Country

timeout in days for a specific timed mission, mission type token is defined in target. example: days_mission_timeout@GER_mefo_bills_mission

Source: Dynamic Variables Documentation

**相关条目**: add_days_mission_timeout（Effect）；days_decision_timeout（Dynamic Variable）；num_days（Dynamic Variable）；days_since_capitulated（Dynamic Variable）；days_until_next_election（Dynamic Variable）；days_since_last_strategic_bombing（Dynamic Variable）；add_days_remove（Effect）；air_invasion_prep_days（Modifier）

---

## days_since_capitulated

> 路径: Dynamic Variables
> **作用域**: Country

Checks the number of days since the country last capitulated, even if it is no longer capitulated.

Source: Dynamic Variables Documentation

**相关条目**: days_since_capitulated（Trigger）；days_since_last_strategic_bombing（Dynamic Variable）；has_capitulated（Trigger）；num_days（Dynamic Variable）；days_mission_timeout（Dynamic Variable）；days_decision_timeout（Dynamic Variable）；days_until_next_election（Dynamic Variable）

---

## days_until_next_election

> 路径: Dynamic Variables
> **作用域**: Country

days until the next election. -1 if never

Source: Dynamic Variables Documentation

**相关条目**: hold_election（Effect）；num_days（Dynamic Variable）；days_mission_timeout（Dynamic Variable）；days_decision_timeout（Dynamic Variable）；days_since_capitulated（Dynamic Variable）；days_since_last_strategic_bombing（Dynamic Variable）；add_days_remove（Effect）；air_invasion_prep_days（Modifier）

---

## decryption_progress

> 路径: Dynamic Variables
> **作用域**: Country

checks decryption ratio against a country. Example:

Source: Dynamic Variables Documentation

**相关条目**: decryption_progress（Trigger）；surrender_progress（Dynamic Variable）；compare_autonomy_progress_ratio（Dynamic Variable）；decryption_speed（Dynamic Variable）；focus_progress（Trigger）；add_breakthrough_progress（Effect）；add_project_progress_ratio（Effect）

---

## decryption_speed

> 路径: Dynamic Variables
> **作用域**: Country

total encryption strength of a country that is needed

Source: Dynamic Variables Documentation

**相关条目**: decryption_progress（Dynamic Variable）；decryption（Modifier）；add_decryption（Effect）；decryption_power（Modifier）；decryption_factor（Modifier）；decryption_power_factor（Modifier）；army_intel_decryption_bonus（Modifier）

---

## deployed_airforce_manpower_k

> 路径: Dynamic Variables
> **作用域**: Country

total deployed air manpower of country in thousands. Does not include exile manpower

Source: Dynamic Variables Documentation

**相关条目**: deployed_army_manpower_k（Dynamic Variable）；deployed_navy_manpower_k（Dynamic Variable）；deployed_total_manpower_k（Dynamic Variable）；airforce_intel_factor（Modifier）；airforce_intel_to_others（Modifier）；airforce_intel_decryption_bonus（Modifier）；num_deployed_planes（Dynamic Variable）；num_deployed_planes_with_type（Dynamic Variable）

---

## deployed_army_manpower_k

> 路径: Dynamic Variables
> **作用域**: Country

total deployed army manpower of country in thousands.

Source: Dynamic Variables Documentation

**相关条目**: deployed_navy_manpower_k（Dynamic Variable）；deployed_total_manpower_k（Dynamic Variable）；deployed_airforce_manpower_k（Dynamic Variable）；has_army_manpower（Trigger）；army_manpower_in_state（Trigger）；num_deployed_planes（Dynamic Variable）；num_deployed_planes_with_type（Dynamic Variable）；has_deployed_air_force_size（Trigger）

---

## deployed_navy_manpower_k

> 路径: Dynamic Variables
> **作用域**: Country

total deployed navy manpower of country in thousands.

Source: Dynamic Variables Documentation

**相关条目**: deployed_army_manpower_k（Dynamic Variable）；deployed_total_manpower_k（Dynamic Variable）；deployed_airforce_manpower_k（Dynamic Variable）；num_deployed_planes（Dynamic Variable）；num_deployed_planes_with_type（Dynamic Variable）；has_deployed_air_force_size（Trigger）；manpower（Dynamic Variable）；manpower_k（Dynamic Variable）

---

## deployed_total_manpower_k

> 路径: Dynamic Variables
> **作用域**: Country

total deployed manpower of country in thousands.

Source: Dynamic Variables Documentation

**相关条目**: deployed_army_manpower_k（Dynamic Variable）；deployed_navy_manpower_k（Dynamic Variable）；deployed_airforce_manpower_k（Dynamic Variable）；num_deployed_planes（Dynamic Variable）；num_deployed_planes_with_type（Dynamic Variable）；has_deployed_air_force_size（Trigger）；manpower（Dynamic Variable）；manpower_k（Dynamic Variable）

---

## encryption_strength

> 路径: Dynamic Variables
> **作用域**: Country

total encryption strength of a country that is needed

Source: Dynamic Variables Documentation

**相关条目**: encryption（Modifier）；encryption_factor（Modifier）；enemies_strength_ratio（Dynamic Variable）；alliance_strength_ratio（Dynamic Variable）；enemies_naval_strength_ratio（Dynamic Variable）；alliance_naval_strength_ratio（Dynamic Variable）；unit_strength（Trigger）；strength_ratio（Trigger）

---

## enemies

> 路径: Dynamic Variables
> **作用域**: Country

array of enemies at war with

Source: Dynamic Variables Documentation

**相关条目**: enemies_of_allies（Dynamic Variable）；enemies_strength_ratio（Dynamic Variable）；enemies_naval_strength_ratio（Dynamic Variable）；potential_and_current_enemies（Dynamic Variable）；local_intel_to_enemies（Modifier）

---

## enemies_naval_strength_ratio

> 路径: Dynamic Variables
> **作用域**: Country

Compares the estimated navy strength between the scope country and all its enemies

Source: Dynamic Variables Documentation

**相关条目**: enemies_naval_strength_ratio（Trigger）；enemies_strength_ratio（Dynamic Variable）；alliance_naval_strength_ratio（Dynamic Variable）；naval_strength_ratio（Trigger）；alliance_strength_ratio（Dynamic Variable）；strength_ratio（Trigger）

---

## enemies_of_allies

> 路径: Dynamic Variables
> **作用域**: Country

array of enemies of allies

Source: Dynamic Variables Documentation

**相关条目**: allies（Dynamic Variable）；enemies（Dynamic Variable）；enemies_strength_ratio（Dynamic Variable）；enemies_naval_strength_ratio（Dynamic Variable）；potential_and_current_enemies（Dynamic Variable）；local_intel_to_enemies（Modifier）

---

## enemies_strength_ratio

> 路径: Dynamic Variables
> **作用域**: Country

Compares the estimated army strength between the scope country and all its enemies

Source: Dynamic Variables Documentation

**相关条目**: enemies_strength_ratio（Trigger）；enemies_naval_strength_ratio（Dynamic Variable）；alliance_strength_ratio（Dynamic Variable）；alliance_naval_strength_ratio（Dynamic Variable）；strength_ratio（Trigger）；naval_strength_ratio（Trigger）

---

## energy_ratio

> 路径: Dynamic Variables
> **作用域**: Country

```pdx
energy_ratio > 0.8
```

Compare current energy fulfilment to the factories, with 1 being 100% and 0 being 0%

Source: Dynamic Variables Documentation

**相关条目**: energy_ratio（Trigger）；energy_gain_factor（Modifier）；factory_energy_consumption（Modifier）；local_factory_energy_consumption（Modifier）；energy_scale_per_trade_factory_export_factor（Modifier）；local_factory_energy_consumption_per_infrastructure（Modifier）；fuel_ratio（Dynamic Variable）；autonomy_ratio（Dynamic Variable）

---

## Examples

> 路径: Dynamic Variables
> **作用域**: Country

No description in the documentation.

Source: Dynamic Variables Documentation

---

## exiles

> 路径: Dynamic Variables
> **作用域**: Country

exile host of this country

Source: Dynamic Variables Documentation

---

## faction_influence_rank

> 路径: Dynamic Variables
> **作用域**: Country

Source: Dynamic Variables Documentation

**相关条目**: faction_influence_rank（Trigger）；faction_influence_ratio（Dynamic Variable）；faction_influence_score（Dynamic Variable）；add_faction_influence_ratio（Effect）；add_faction_influence_score（Effect）；faction_influence_war_score_factor（Modifier）

---

## faction_influence_ratio

> 路径: Dynamic Variables
> **作用域**: Country

Source: Dynamic Variables Documentation

**相关条目**: faction_influence_ratio（Trigger）；add_faction_influence_ratio（Effect）；faction_influence_rank（Dynamic Variable）；faction_influence_score（Dynamic Variable）；add_faction_influence_score（Effect）；faction_influence_war_score_factor（Modifier）

---

## faction_influence_score

> 路径: Dynamic Variables
> **作用域**: Country

Source: Dynamic Variables Documentation

**相关条目**: faction_influence_score（Trigger）；add_faction_influence_score（Effect）；faction_influence_war_score_factor（Modifier）；faction_influence_rank（Dynamic Variable）；faction_influence_ratio（Dynamic Variable）；add_faction_influence_ratio（Effect）

---

## faction_leader

> 路径: Dynamic Variables
> **作用域**: Country

faction leader of this country's faction

Source: Dynamic Variables Documentation

**相关条目**: is_faction_leader（Trigger）；set_faction_leader（Effect）；faction_members（Dynamic Variable）；num_faction_members（Dynamic Variable）；faction_influence_rank（Dynamic Variable）；faction_influence_ratio（Dynamic Variable）；faction_influence_score（Dynamic Variable）；faction_power_projection（Dynamic Variable）

---

## faction_manifest_fulfillment

> 路径: Dynamic Variables
> **作用域**: Country

Source: Dynamic Variables Documentation

**相关条目**: faction_manifest_fulfillment（Trigger）；set_faction_manifest（Effect）；faction_goal_fulfillment（Trigger）；faction_leader（Dynamic Variable）；faction_members（Dynamic Variable）；num_faction_members（Dynamic Variable）；faction_influence_rank（Dynamic Variable）；faction_influence_ratio（Dynamic Variable）

---

## faction_members

> 路径: Dynamic Variables
> **作用域**: Country

array of faction members

Source: Dynamic Variables Documentation

**相关条目**: faction_members（Collection Operator）；num_faction_members（Dynamic Variable）；faction_leader（Dynamic Variable）；faction_influence_rank（Dynamic Variable）；faction_influence_ratio（Dynamic Variable）；faction_influence_score（Dynamic Variable）；faction_power_projection（Dynamic Variable）

---

## faction_power_projection

> 路径: Dynamic Variables
> **作用域**: Country

Source: Dynamic Variables Documentation

**相关条目**: faction_power_projection（Trigger）；add_faction_power_projection（Effect）；air_power_projection_factor（Modifier）；command_power（Dynamic Variable）；political_power（Dynamic Variable）；command_power_daily（Dynamic Variable）；has_political_power（Dynamic Variable）；power_balance_daily（Dynamic Variable）

---

## faction_resource_extracted

> 路径: Dynamic Variables
> **作用域**: Country

total amount of specific resource extracted by the country's faction, resource type is defined in target faction_resource_extracted@steel

Source: Dynamic Variables Documentation

**相关条目**: faction_resource_extracted_total（Dynamic Variable）；global_resource_extracted（Dynamic Variable）；global_resource_extracted_total（Dynamic Variable）；resource（Dynamic Variable）；resource_consumed（Dynamic Variable）；resource_exported（Dynamic Variable）；resource_imported（Dynamic Variable）

---

## faction_resource_extracted_total

> 路径: Dynamic Variables
> **作用域**: Country

total amount of resources extracted by the country's faction

Source: Dynamic Variables Documentation

**相关条目**: faction_resource_extracted（Dynamic Variable）；global_resource_extracted（Dynamic Variable）；global_resource_extracted_total（Dynamic Variable）；resource（Dynamic Variable）；resource_consumed（Dynamic Variable）；resource_exported（Dynamic Variable）；resource_imported（Dynamic Variable）

---

## foreign_manpower

> 路径: Dynamic Variables
> **作用域**: Country

check the amount of foreign garrison manpower we have

Source: Dynamic Variables Documentation

**相关条目**: foreign_manpower（Trigger）；foreign_subversive_activites（Modifier）；manpower（Dynamic Variable）；manpower_k（Dynamic Variable）；has_manpower（Dynamic Variable）；max_manpower（Dynamic Variable）；max_manpower_k（Dynamic Variable）；garrison_manpower_need（Dynamic Variable）

---

## fuel_k

> 路径: Dynamic Variables
> **作用域**: Country

total fuel of country in thousands

Source: Dynamic Variables Documentation

**相关条目**: fuel_ratio（Dynamic Variable）；max_fuel_k（Dynamic Variable）；total_constructed_fuel_silo（Dynamic Variable）；add_fuel（Effect）；has_fuel（Trigger）；max_fuel（Modifier）；set_fuel（Effect）；fuel_cost（Modifier）

---

## fuel_ratio

> 路径: Dynamic Variables
> **作用域**: Country

Compares the fuel ratio to a variable.

Source: Dynamic Variables Documentation

**相关条目**: fuel_ratio（Trigger）；set_fuel_ratio（Effect）；fuel_k（Dynamic Variable）；max_fuel_k（Dynamic Variable）；total_constructed_fuel_silo（Dynamic Variable）；energy_ratio（Dynamic Variable）；autonomy_ratio（Dynamic Variable）；enemies_strength_ratio（Dynamic Variable）

---

## garrison_manpower_need

> 路径: Dynamic Variables
> **作用域**: Country

check the amount of manpower needed by garrisons

Source: Dynamic Variables Documentation

**相关条目**: garrison_manpower_need（Trigger）；set_garrison_strength（Effect）；required_garrison_factor（Modifier）；resistance_damage_to_garrison（Modifier）；resistance_garrison_penetration_chance（Modifier）；resistance_damage_to_garrison_on_our_occupied_states（Modifier）；manpower（Dynamic Variable）；manpower_k（Dynamic Variable）

---

## has_added_tension_amount

> 路径: Dynamic Variables
> **作用域**: Country

Compare if the country has added above or below the specified ammount of tension

Source: Dynamic Variables Documentation

**相关条目**: has_added_tension_amount（Trigger）；guarantee_tension（Modifier）；lend_lease_tension（Modifier）；join_faction_tension（Modifier）；request_lease_tension（Modifier）；send_volunteers_tension（Modifier）；generate_wargoal_tension（Modifier）；enemy_declare_war_tension（Modifier）

---

## has_bombing_war_support

> 路径: Dynamic Variables
> **作用域**: Country

check value of bombing malus to war support 0-1: Example has_bombing_war_support < 0.1

Source: Dynamic Variables Documentation

**相关条目**: has_bombing_war_support（Trigger）；weekly_bombing_war_support（Modifier）；has_war_support（Dynamic Variable）；has_convoys_war_support（Dynamic Variable）；has_casualties_war_support（Dynamic Variable）；add_war_support（Effect）；set_war_support（Effect）

---

## has_casualties_war_support

> 路径: Dynamic Variables
> **作用域**: Country

check value of casualties malus to war support 0-1: Example has_casualties_war_support < 0.1

Source: Dynamic Variables Documentation

**相关条目**: has_casualties_war_support（Trigger）；weekly_casualties_war_support（Modifier）；has_war_support（Dynamic Variable）；has_bombing_war_support（Dynamic Variable）；has_convoys_war_support（Dynamic Variable）；add_war_support（Effect）；set_war_support（Effect）

---

## has_collaboration

> 路径: Dynamic Variables
> **作用域**: Country

checks the collaboration in a target country with our currently scoped country. Example:

Source: Dynamic Variables Documentation

**相关条目**: has_collaboration（Trigger）；add_collaboration（Effect）；set_collaboration（Effect）

---

## has_convoys_war_support

> 路径: Dynamic Variables
> **作用域**: Country

check value of convoys sunk malus to war support 0-1: Example has_convoys_war_support < 0.1

Source: Dynamic Variables Documentation

**相关条目**: has_convoys_war_support（Trigger）；weekly_convoys_war_support（Modifier）；has_war_support（Dynamic Variable）；has_bombing_war_support（Dynamic Variable）；has_casualties_war_support（Dynamic Variable）；add_war_support（Effect）；set_war_support（Effect）

---

## has_legitimacy

> 路径: Dynamic Variables
> **作用域**: Country

Check scope country legitimacy 0-100: Example has_legitimacy < 60

Source: Dynamic Variables Documentation

**相关条目**: has_legitimacy（Trigger）；legitimacy（Dynamic Variable）；add_legitimacy（Effect）；set_legitimacy（Effect）；legitimacy_daily（Modifier）；legitimacy_gain_factor（Modifier）；targeted_legitimacy_daily（Modifier）

---

## has_manpower

> 路径: Dynamic Variables
> **作用域**: Country

check amount of manpower

Source: Dynamic Variables Documentation

**相关条目**: has_manpower（Trigger）；manpower（Dynamic Variable）；manpower_k（Dynamic Variable）；max_manpower（Dynamic Variable）；max_manpower_k（Dynamic Variable）；foreign_manpower（Dynamic Variable）；garrison_manpower_need（Dynamic Variable）；max_available_manpower（Dynamic Variable）

---

## has_political_power

> 路径: Dynamic Variables
> **作用域**: Country

check amount of political power

Source: Dynamic Variables Documentation

**相关条目**: has_political_power（Trigger）；political_power（Dynamic Variable）；political_power_daily（Dynamic Variable）；political_power_growth（Dynamic Variable）；add_political_power（Effect）；set_political_power（Effect）；political_power_cost（Modifier）；political_power_gain（Modifier）

---

## has_stability

> 路径: Dynamic Variables
> **作用域**: Country

check value of stability 0-1: Example has_stability < 0.6

Source: Dynamic Variables Documentation

**相关条目**: has_stability（Trigger）；stability（Dynamic Variable）；add_stability（Effect）；set_stability（Effect）；stability_factor（Modifier）；stability_weekly（Modifier）；war_stability_factor（Modifier）；stability_weekly_factor（Modifier）

---

## has_war_support

> 路径: Dynamic Variables
> **作用域**: Country

check value of war_support 0-1: Example has_war_support < 0.6

Source: Dynamic Variables Documentation

**相关条目**: has_war_support（Trigger）；has_bombing_war_support（Dynamic Variable）；has_convoys_war_support（Dynamic Variable）；has_casualties_war_support（Dynamic Variable）；add_war_support（Effect）；set_war_support（Effect）；war_support_factor（Modifier）；war_support_weekly（Modifier）

---

## high_command

> 路径: Dynamic Variables
> **作用域**: Country

returns an array with the currently hired high command of the country

Source: Dynamic Variables Documentation

**相关条目**: is_high_command（Trigger）；command_power（Dynamic Variable）；command_power_daily（Dynamic Variable）；add_command_power（Effect）；max_command_power（Modifier）；command_power_gain（Modifier）

---

## highest_party_ideology

> 路径: Dynamic Variables
> **作用域**: Country

ideology of the most popular party. Can exclude the ruling party by using @exclude_ruling_party. Example: highest_party_ideology OR highest_party_ideology@exclude_ruling_party

Source: Dynamic Variables Documentation

**相关条目**: highest_party_popularity（Dynamic Variable）；current_party_ideology_group（Dynamic Variable）；find_highest_in_array（Effect）；get_highest_scored_country（Effect）；get_highest_scored_country_temp（Effect）；party_popularity（Dynamic Variable）

---

## highest_party_popularity

> 路径: Dynamic Variables
> **作用域**: Country

popularity size of the most popular party [0.00, 1.00]. Can exclude the ruling party by using @exclude_ruling_party. Example: highest_party_popularity OR highest_party_popularity@exclude_ruling_party

Source: Dynamic Variables Documentation

**相关条目**: party_popularity（Dynamic Variable）；party_popularity_100（Dynamic Variable）；highest_party_ideology（Dynamic Variable）；party_popularity_stability_factor（Modifier）；add_popularity（Effect）；find_highest_in_array（Effect）；get_highest_scored_country（Effect）

---

## host

> 路径: Dynamic Variables
> **作用域**: Country

exile host of this country

Source: Dynamic Variables Documentation

**相关条目**: is_exile_host（Trigger）

---

## land_doctrine_level

> 路径: Dynamic Variables
> **作用域**: Country

checks researched land doctrine level

Source: Dynamic Variables Documentation

**相关条目**: land_doctrine_level（Trigger）；land_doctrine_cost_factor（Modifier）；total_constructed_land_fort（Dynamic Variable）；total_equipment_produced_land_cruiser（Dynamic Variable）；land_night_attack（Modifier）；land_reinforce_rate（Modifier）；land_equipment_upgrade_xp_cost（Modifier）；land_bunker_effectiveness_factor（Modifier）

---

## legitimacy

> 路径: Dynamic Variables
> **作用域**: Country

legitimacy of scope country. -1 if not an exile

Source: Dynamic Variables Documentation

**相关条目**: has_legitimacy（Dynamic Variable）；add_legitimacy（Effect）；set_legitimacy（Effect）；legitimacy_daily（Modifier）；legitimacy_gain_factor（Modifier）；targeted_legitimacy_daily（Modifier）

---

## longest_war_length

> 路径: Dynamic Variables
> **作用域**: Country

Check number of months the country has been at war

Source: Dynamic Variables Documentation

**相关条目**: longest_war_length（Trigger）；war_length_with（Trigger）；any_war_score（Dynamic Variable）；has_war_support（Dynamic Variable）；ai_strategy_declare_war（Dynamic Variable）；has_bombing_war_support（Dynamic Variable）；has_convoys_war_support（Dynamic Variable）；has_casualties_war_support（Dynamic Variable）

---

## manpower

> 路径: Dynamic Variables
> **作用域**: Country

DEPRECATED, MAY OVERFLOW. total manpower of country

Source: Dynamic Variables Documentation

**相关条目**: manpower_k（Dynamic Variable）；has_manpower（Dynamic Variable）；max_manpower（Dynamic Variable）；max_manpower_k（Dynamic Variable）；foreign_manpower（Dynamic Variable）；garrison_manpower_need（Dynamic Variable）；max_available_manpower（Dynamic Variable）；deployed_army_manpower_k（Dynamic Variable）

---

## manpower_k

> 路径: Dynamic Variables
> **作用域**: Country

total manpower of country in thousands

Source: Dynamic Variables Documentation

**相关条目**: manpower（Dynamic Variable）；has_manpower（Dynamic Variable）；max_manpower（Dynamic Variable）；max_manpower_k（Dynamic Variable）；foreign_manpower（Dynamic Variable）；garrison_manpower_need（Dynamic Variable）；max_available_manpower（Dynamic Variable）；deployed_army_manpower_k（Dynamic Variable）

---

## manpower_per_military_factory

> 路径: Dynamic Variables
> **作用域**: Country

Number of available manpower per factory the country has. Excluding dockyards.

Source: Dynamic Variables Documentation

**相关条目**: manpower_per_military_factory（Trigger）；resource_trade_cost_bonus_per_factory（Modifier）；energy_scale_per_trade_factory_export_factor（Modifier）；local_factory_energy_consumption_per_infrastructure（Modifier）；total_constructed_military_factory（Dynamic Variable）；military_factory_donations（Modifier）；research_sharing_per_country_bonus（Modifier）；research_sharing_per_country_bonus_factor（Modifier）

---

## max_available_manpower

> 路径: Dynamic Variables
> **作用域**: Country

DEPRECATED, MAY OVERFLOW. total available manpower of country

Source: Dynamic Variables Documentation

**相关条目**: max_available_manpower_k（Dynamic Variable）；num_of_available_naval_factories（Dynamic Variable）；num_of_available_civilian_factories（Dynamic Variable）；num_of_available_military_factories（Dynamic Variable）；num_of_civilian_factories_available_for_projects（Dynamic Variable）；is_mio_available（Trigger）；is_mio_trait_available（Trigger）；has_available_idea_with_traits（Trigger）

---

## max_available_manpower_k

> 路径: Dynamic Variables
> **作用域**: Country

total available manpower of country in thousands

Source: Dynamic Variables Documentation

**相关条目**: max_available_manpower（Dynamic Variable）；num_of_available_naval_factories（Dynamic Variable）；num_of_available_civilian_factories（Dynamic Variable）；num_of_available_military_factories（Dynamic Variable）；num_of_civilian_factories_available_for_projects（Dynamic Variable）；is_mio_available（Trigger）；is_mio_trait_available（Trigger）；has_available_idea_with_traits（Trigger）

---

## max_fuel_k

> 路径: Dynamic Variables
> **作用域**: Country

max fuel of country in thousands

Source: Dynamic Variables Documentation

**相关条目**: fuel_k（Dynamic Variable）；fuel_ratio（Dynamic Variable）；total_constructed_fuel_silo（Dynamic Variable）；add_fuel（Effect）；has_fuel（Trigger）；max_fuel（Modifier）；set_fuel（Effect）；fuel_cost（Modifier）

---

## max_manpower

> 路径: Dynamic Variables
> **作用域**: Country

DEPRECATED, MAY OVERFLOW. maximum manpower of country

Source: Dynamic Variables Documentation

**相关条目**: manpower（Dynamic Variable）；manpower_k（Dynamic Variable）；has_manpower（Dynamic Variable）；max_manpower_k（Dynamic Variable）；foreign_manpower（Dynamic Variable）；garrison_manpower_need（Dynamic Variable）；max_available_manpower（Dynamic Variable）；deployed_army_manpower_k（Dynamic Variable）

---

## max_manpower_k

> 路径: Dynamic Variables
> **作用域**: Country

maximum manpower of country in thousands

Source: Dynamic Variables Documentation

**相关条目**: manpower（Dynamic Variable）；manpower_k（Dynamic Variable）；has_manpower（Dynamic Variable）；max_manpower（Dynamic Variable）；foreign_manpower（Dynamic Variable）；garrison_manpower_need（Dynamic Variable）；max_available_manpower（Dynamic Variable）；deployed_army_manpower_k（Dynamic Variable）

---

## mine_threat

> 路径: Dynamic Variables
> **作用域**: Country

A trigger to check how dangerous enemy mines are for a country. Controlled by NAVAL_MINE_DANGER defines. Returns a value between 0 and 1. Example mine_threat > 0.5

Source: Dynamic Variables Documentation

**相关条目**: mine_threat（Trigger）；naval_mine_hit_chance（Modifier）；threat（Dynamic Variable）；convoy_threat（Dynamic Variable）；add_threat（Effect）；add_named_threat（Effect）

---

## modifier

> 路径: Dynamic Variables
> **作用域**: Country

a modifier stored in country scope

Source: Dynamic Variables Documentation

**相关条目**: modifier（Dynamic Variable）；unit_modifier（Dynamic Variable）；leader_modifier（Dynamic Variable）；sum_unit_terrain_modifier（Dynamic Variable）；add_state_modifier（Effect）；has_combat_modifier（Trigger）；add_dynamic_modifier（Effect）

---

## navy_chief

> 路径: Dynamic Variables
> **作用域**: Country

returns the currently hired navy chief of the country

Source: Dynamic Variables Documentation

**相关条目**: is_navy_chief（Trigger）；air_chief（Dynamic Variable）；army_chief（Dynamic Variable）；is_air_chief（Trigger）；is_army_chief（Trigger）；navy_intel（Dynamic Variable）；navy_leaders（Dynamic Variable）；navy_experience（Dynamic Variable）

---

## navy_experience

> 路径: Dynamic Variables
> **作用域**: Country

navy experience of a country

Source: Dynamic Variables Documentation

**相关条目**: navy_experience（Effect）；has_navy_experience（Trigger）；experience_gain_navy（Modifier）；experience_gain_navy_unit（Modifier）；experience_gain_navy_factor（Modifier）；experience_gain_navy_unit_factor（Modifier）；air_experience（Dynamic Variable）；army_experience（Dynamic Variable）

---

## navy_intel

> 路径: Dynamic Variables
> **作用域**: Country

navy intel against a target country. example GER.navy_intel@ENG

Source: Dynamic Variables Documentation

**相关条目**: navy_intel_factor（Modifier）；navy_intel_to_others（Modifier）；navy_intel_decryption_bonus（Modifier）；air_intel（Dynamic Variable）；army_intel（Dynamic Variable）；civilian_intel（Dynamic Variable）；num_fake_intel_divisions（Dynamic Variable）；intel_yield_factor_on_capture（Dynamic Variable）

---

## navy_leaders

> 路径: Dynamic Variables
> **作用域**: Country

all navy leaders of a country

Source: Dynamic Variables Documentation

**相关条目**: army_leaders（Dynamic Variable）；show_unit_leaders_tooltip（Effect）；navy_chief（Dynamic Variable）；navy_intel（Dynamic Variable）；navy_experience（Dynamic Variable）；deployed_navy_manpower_k（Dynamic Variable）；navy_org（Modifier）；has_navy_size（Trigger）

---

## neighbors

> 路径: Dynamic Variables
> **作用域**: Country

array of neighbors

Source: Dynamic Variables Documentation

**相关条目**: neighbors_owned（Dynamic Variable）

---

## neighbors_owned

> 路径: Dynamic Variables
> **作用域**: Country

array of neighbors to owned states

Source: Dynamic Variables Documentation

**相关条目**: neighbors（Dynamic Variable）；owned_states（Dynamic Variable）；num_owned_states（Dynamic Variable）；num_of_owned_factories（Dynamic Variable）；owned_controlled_states（Dynamic Variable）；num_owned_controlled_states（Dynamic Variable）；is_owned_by（Trigger）

---

## network_national_coverage

> 路径: Dynamic Variables
> **作用域**: Country

checks network national coverage you have over a country. Example:

Source: Dynamic Variables Documentation

**相关条目**: network_national_coverage（Trigger）；unlock_national_focus（Effect）；complete_national_focus（Effect）；uncomplete_national_focus（Effect）；network_strength（Trigger）；intel_network_gain（Modifier）；intel_network_gain_factor（Modifier）；enemy_intel_network_gain_factor_over_occupied_tag（Modifier）

---

## num_armies

> 路径: Dynamic Variables
> **作用域**: Country

number of armies

Source: Dynamic Variables Documentation

**相关条目**: num_armies_in_state（Dynamic Variable）；num_armies_with_type（Dynamic Variable）；num_equipment_in_armies（Dynamic Variable）；num_equipment_in_armies_k（Dynamic Variable）；num_target_equipment_in_armies（Dynamic Variable）；num_target_equipment_in_armies_k（Dynamic Variable）；teleport_armies（Effect）

---

## num_armies_in_state

> 路径: Dynamic Variables
> **作用域**: Country

number of armies in state, state is in target. example num_armies_in_state@123

Source: Dynamic Variables Documentation

**相关条目**: num_armies（Dynamic Variable）；num_armies_with_type（Dynamic Variable）；num_equipment_in_armies（Dynamic Variable）；num_equipment_in_armies_k（Dynamic Variable）；num_target_equipment_in_armies（Dynamic Variable）；num_target_equipment_in_armies_k（Dynamic Variable）；teleport_armies（Effect）；facility_state（Dynamic Variable）

---

## num_armies_with_type

> 路径: Dynamic Variables
> **作用域**: Country

number of armies with dominant type, dominant type is defined in target. example: num_armies_with_type@light_armor

Source: Dynamic Variables Documentation

**相关条目**: num_ships_with_type（Dynamic Variable）；num_units_with_type（Dynamic Variable）；num_battalions_with_type（Dynamic Variable）；num_deployed_planes_with_type（Dynamic Variable）；num_armies（Dynamic Variable）；num_armies_in_state（Dynamic Variable）

---

## num_battalions

> 路径: Dynamic Variables
> **作用域**: Country

number of battalions

Source: Dynamic Variables Documentation

**相关条目**: num_battalions（Dynamic Variable）；num_battalions_with_type（Dynamic Variable）；num_battalions_in_states（Trigger）

---

## num_battalions_with_type

> 路径: Dynamic Variables
> **作用域**: Country

number of battalions with sub unit type, sub unit type is defined in target. example: num_battalions_with_type@light_armor

Source: Dynamic Variables Documentation

**相关条目**: num_battalions_with_type（Dynamic Variable）；num_ships_with_type（Dynamic Variable）；num_units_with_type（Dynamic Variable）；num_armies_with_type（Dynamic Variable）；num_deployed_planes_with_type（Dynamic Variable）；num_battalions（Dynamic Variable）

---

## num_controlled_states

> 路径: Dynamic Variables
> **作用域**: Country

number of controlled states

Source: Dynamic Variables Documentation

**相关条目**: controlled_states（Dynamic Variable）；owned_controlled_states（Dynamic Variable）；num_of_controlled_states（Dynamic Variable）；num_owned_controlled_states（Dynamic Variable）；num_of_controlled_factories（Dynamic Variable）；states（Dynamic Variable）

---

## num_core_states

> 路径: Dynamic Variables
> **作用域**: Country

number of core states

Source: Dynamic Variables Documentation

**相关条目**: core_states（Dynamic Variable）；states（Dynamic Variable）；owned_states（Dynamic Variable）；num_owned_states（Dynamic Variable）；controlled_states（Dynamic Variable）；num_occupied_states（Dynamic Variable）；num_controlled_states（Dynamic Variable）；owned_controlled_states（Dynamic Variable）

---

## num_deployed_planes

> 路径: Dynamic Variables
> **作用域**: Country

number of deployed planes

Source: Dynamic Variables Documentation

**相关条目**: num_deployed_planes_with_type（Dynamic Variable）；num_planes_stationed_in_regions（Trigger）；deployed_army_manpower_k（Dynamic Variable）；deployed_navy_manpower_k（Dynamic Variable）；deployed_total_manpower_k（Dynamic Variable）；deployed_airforce_manpower_k（Dynamic Variable）；has_deployed_air_force_size（Trigger）

---

## num_deployed_planes_with_type

> 路径: Dynamic Variables
> **作用域**: Country

number of deployed planes with equipment type. example num_deployed_planes_with_type@fighter

Source: Dynamic Variables Documentation

**相关条目**: num_deployed_planes（Dynamic Variable）；num_ships_with_type（Dynamic Variable）；num_units_with_type（Dynamic Variable）；num_armies_with_type（Dynamic Variable）；num_battalions_with_type（Dynamic Variable）；num_planes_stationed_in_regions（Trigger）

---

## num_divisions

> 路径: Dynamic Variables
> **作用域**: Country

Will compare towards the amount of divisions a country has control over, if strength matters use has_army_size.

Source: Dynamic Variables Documentation

**相关条目**: num_divisions（Trigger）；ai_wants_divisions（Dynamic Variable）；num_fake_intel_divisions（Dynamic Variable）；divisions_in_state（Trigger）；num_divisions_in_states（Trigger）；divisions_in_border_state（Trigger）

---

## num_equipment

> 路径: Dynamic Variables
> **作用域**: Country

number of equipment in country. example num_equipment@infantry_equipment

Source: Dynamic Variables Documentation

**相关条目**: num_equipment（Dynamic Variable）；num_target_equipment（Dynamic Variable）；num_equipment_in_armies（Dynamic Variable）；num_equipment_in_armies_k（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；num_target_equipment_in_armies（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）

---

## num_equipment_in_armies

> 路径: Dynamic Variables
> **作用域**: Country

number of equipment in armies of the country, equipment type token is defined in target. example num_equipment_in_armies@infantry_equipment

Source: Dynamic Variables Documentation

**相关条目**: num_equipment_in_armies_k（Dynamic Variable）；num_target_equipment_in_armies（Dynamic Variable）；num_target_equipment_in_armies_k（Dynamic Variable）；num_armies（Dynamic Variable）；num_armies_in_state（Dynamic Variable）；num_armies_with_type（Dynamic Variable）；teleport_armies（Effect）；num_equipment（Dynamic Variable）

---

## num_equipment_in_armies_k

> 路径: Dynamic Variables
> **作用域**: Country

number of equipment in armies of the country in thousands, equipment type token is defined in target. example num_equipment_in_armies_k@infantry_equipment

Source: Dynamic Variables Documentation

**相关条目**: num_equipment_in_armies（Dynamic Variable）；num_target_equipment_in_armies（Dynamic Variable）；num_target_equipment_in_armies_k（Dynamic Variable）；num_armies（Dynamic Variable）；num_armies_in_state（Dynamic Variable）；num_armies_with_type（Dynamic Variable）；teleport_armies（Effect）；num_equipment（Dynamic Variable）

---

## num_faction_members

> 路径: Dynamic Variables
> **作用域**: Country

Compares the number of members in the faction for the current country.

Source: Dynamic Variables Documentation

**相关条目**: num_faction_members（Trigger）；faction_members（Dynamic Variable）；faction_leader（Dynamic Variable）；faction_influence_rank（Dynamic Variable）；faction_influence_ratio（Dynamic Variable）；faction_influence_score（Dynamic Variable）；faction_power_projection（Dynamic Variable）

---

## num_fake_intel_divisions

> 路径: Dynamic Variables
> **作用域**: Country

Will compare towards the amount of fake intel divisions a country has control over. .

Source: Dynamic Variables Documentation

**相关条目**: num_fake_intel_divisions（Trigger）；num_divisions（Dynamic Variable）；ai_wants_divisions（Dynamic Variable）；divisions_in_state（Trigger）；num_divisions_in_states（Trigger）；divisions_in_border_state（Trigger）

---

## num_free_operative_slots

> 路径: Dynamic Variables
> **作用域**: Country

Checks the number of operative a country can recruit right now.

Source: Dynamic Variables Documentation

**相关条目**: num_free_operative_slots（Trigger）；free_building_slots（Trigger）；free_operative（Effect）；free_random_operative（Effect）；num_operative_slots（Dynamic Variable）；industry_free_repair_factor（Modifier）；amount_research_slots（Dynamic Variable）

---

## num_nukes_being_dropped

> 路径: Dynamic Variables
> **作用域**: Country

total number of nukes that are currently ready to be dropped

Source: Dynamic Variables Documentation

**相关条目**: num_nukes_being_dropped（Trigger）；is_special_project_being_researched（Trigger）；num_of_nukes（Dynamic Variable）；num_nukes_left_to_drop（Dynamic Variable）

---

## num_nukes_left_to_drop

> 路径: Dynamic Variables
> **作用域**: Country

number of nukes left to drop during this game tick (only useful in-between nuke drops, like in on_nuke_drop on-action, for example)

Source: Dynamic Variables Documentation

**相关条目**: num_nukes_left_to_drop（Trigger）；drop_cosmetic_tag（Effect）；num_of_nukes（Dynamic Variable）；num_nukes_being_dropped（Dynamic Variable）

---

## num_occupied_states

> 路径: Dynamic Variables
> **作用域**: Country

check the number of states occupied by nation

Source: Dynamic Variables Documentation

**相关条目**: num_occupied_states（Trigger）；resistance_decay_on_our_occupied_states（Modifier）；compliance_growth_on_our_occupied_states（Modifier）；resistance_growth_on_our_occupied_states（Modifier）；resistance_target_on_our_occupied_states（Modifier）；resistance_damage_to_garrison_on_our_occupied_states（Modifier）；occupied_countries（Dynamic Variable）；states（Dynamic Variable）

---

## num_of_available_civilian_factories

> 路径: Dynamic Variables
> **作用域**: Country

check amount of available civilian factories

Source: Dynamic Variables Documentation

**相关条目**: num_of_available_civilian_factories（Trigger）；num_of_civilian_factories_available_for_projects（Dynamic Variable）；num_of_civilian_factories（Dynamic Variable）；num_of_civilian_factories_in_cores（Dynamic Variable）；num_of_available_naval_factories（Dynamic Variable）；num_of_available_military_factories（Dynamic Variable）

---

## num_of_available_military_factories

> 路径: Dynamic Variables
> **作用域**: Country

check amount of available military factories

Source: Dynamic Variables Documentation

**相关条目**: num_of_available_military_factories（Trigger）；num_of_available_naval_factories（Dynamic Variable）；num_of_available_civilian_factories（Dynamic Variable）；num_of_civilian_factories_available_for_projects（Dynamic Variable）；num_of_military_factories（Dynamic Variable）

---

## num_of_available_naval_factories

> 路径: Dynamic Variables
> **作用域**: Country

check amount of available naval factories

Source: Dynamic Variables Documentation

**相关条目**: num_of_available_naval_factories（Trigger）；num_of_available_civilian_factories（Dynamic Variable）；num_of_available_military_factories（Dynamic Variable）；num_of_civilian_factories_available_for_projects（Dynamic Variable）；num_of_naval_factories（Dynamic Variable）

---

## num_of_civilian_factories

> 路径: Dynamic Variables
> **作用域**: Country

check amount of civilian factories

Source: Dynamic Variables Documentation

**相关条目**: num_of_civilian_factories（Trigger）；num_of_civilian_factories_in_cores（Dynamic Variable）；num_of_available_civilian_factories（Dynamic Variable）；num_of_civilian_factories_available_for_projects（Dynamic Variable）；civilian_intel（Dynamic Variable）；total_constructed_civilian_factory（Dynamic Variable）

---

## num_of_civilian_factories_available_for_projects

> 路径: Dynamic Variables
> **作用域**: Country

check amount of civilian factories available for a new project to use

Source: Dynamic Variables Documentation

**相关条目**: num_of_civilian_factories_available_for_projects（Trigger）；num_of_available_civilian_factories（Dynamic Variable）；num_of_civilian_factories（Dynamic Variable）；num_of_civilian_factories_in_cores（Dynamic Variable）；num_of_available_naval_factories（Dynamic Variable）；num_of_available_military_factories（Dynamic Variable）

---

## num_of_civilian_factories_in_cores

> 路径: Dynamic Variables
> **作用域**: Country

calculates the number of civilian factories on core states of current country scope, on those states that are under control of @Tag <Tag | ROOT | my_var> example num_of_civilian_factories_in_cores@GER

Source: Dynamic Variables Documentation

**相关条目**: num_of_naval_factories_in_cores（Dynamic Variable）；num_of_military_factories_in_cores（Dynamic Variable）；num_of_civilian_factories（Dynamic Variable）；num_of_available_civilian_factories（Dynamic Variable）；num_of_civilian_factories_available_for_projects（Dynamic Variable）

---

## num_of_controlled_factories

> 路径: Dynamic Variables
> **作用域**: Country

check the number of factories in controlled states excluding any gained or lost through trade, relations, modifiers etc.

Source: Dynamic Variables Documentation

**相关条目**: num_of_controlled_factories（Trigger）；controlled_states（Dynamic Variable）；num_controlled_states（Dynamic Variable）；owned_controlled_states（Dynamic Variable）；num_of_controlled_states（Dynamic Variable）；num_owned_controlled_states（Dynamic Variable）；num_of_factories（Dynamic Variable）；num_of_naval_factories（Dynamic Variable）

---

## num_of_controlled_states

> 路径: Dynamic Variables
> **作用域**: Country

check amount of controlled stats

Source: Dynamic Variables Documentation

**相关条目**: num_of_controlled_states（Trigger）；controlled_states（Dynamic Variable）；num_controlled_states（Dynamic Variable）；owned_controlled_states（Dynamic Variable）；num_owned_controlled_states（Dynamic Variable）；num_of_controlled_factories（Dynamic Variable）；states（Dynamic Variable）

---

## num_of_factories

> 路径: Dynamic Variables
> **作用域**: Country

Check amount of available factories (excluding temporary sources like trade and lend-lease)

Source: Dynamic Variables Documentation

**相关条目**: num_of_factories（Trigger）；num_of_naval_factories（Dynamic Variable）；num_of_owned_factories（Dynamic Variable）；num_of_civilian_factories（Dynamic Variable）；num_of_military_factories（Dynamic Variable）；num_of_controlled_factories（Dynamic Variable）；num_of_naval_factories_in_cores（Dynamic Variable）；num_of_available_naval_factories（Dynamic Variable）

---

## num_of_military_factories

> 路径: Dynamic Variables
> **作用域**: Country

check amount of military factories

Source: Dynamic Variables Documentation

**相关条目**: num_of_military_factories（Trigger）；num_of_military_factories_in_cores（Dynamic Variable）；num_of_available_military_factories（Dynamic Variable）；num_of_factories（Dynamic Variable）；num_of_naval_factories（Dynamic Variable）；num_of_owned_factories（Dynamic Variable）；num_of_civilian_factories（Dynamic Variable）

---

## num_of_military_factories_in_cores

> 路径: Dynamic Variables
> **作用域**: Country

calculates the number of civilian factories on core states of current country scope, on those states that are under control of @Tag <Tag | ROOT | my_var> example num_of_military_factories_in_cores@GER

Source: Dynamic Variables Documentation

**相关条目**: num_of_naval_factories_in_cores（Dynamic Variable）；num_of_civilian_factories_in_cores（Dynamic Variable）；num_of_military_factories（Dynamic Variable）；num_of_available_military_factories（Dynamic Variable）；attack_bonus_against_cores（Modifier）；num_of_factories（Dynamic Variable）

---

## num_of_naval_factories

> 路径: Dynamic Variables
> **作用域**: Country

check amount of naval factories

Source: Dynamic Variables Documentation

**相关条目**: num_of_naval_factories（Trigger）；num_of_naval_factories_in_cores（Dynamic Variable）；num_of_available_naval_factories（Dynamic Variable）；num_of_factories（Dynamic Variable）；num_of_owned_factories（Dynamic Variable）；num_of_civilian_factories（Dynamic Variable）；num_of_military_factories（Dynamic Variable）

---

## num_of_naval_factories_in_cores

> 路径: Dynamic Variables
> **作用域**: Country

calculates the number of civilian factories on core states of current country scope, on those states that are under control of @Tag <Tag | ROOT | my_var> example num_of_naval_factories_in_cores@my_var

Source: Dynamic Variables Documentation

**相关条目**: num_of_civilian_factories_in_cores（Dynamic Variable）；num_of_military_factories_in_cores（Dynamic Variable）；num_of_naval_factories（Dynamic Variable）；num_of_available_naval_factories（Dynamic Variable）；attack_bonus_against_cores（Modifier）；num_of_factories（Dynamic Variable）

---

## num_of_nukes

> 路径: Dynamic Variables
> **作用域**: Country

check amount of nukes

Source: Dynamic Variables Documentation

**相关条目**: num_of_nukes（Trigger）；num_nukes_left_to_drop（Dynamic Variable）；num_nukes_being_dropped（Dynamic Variable）

---

## num_of_operatives

> 路径: Dynamic Variables
> **作用域**: Country

Checks the number of operatives the country controls

Source: Dynamic Variables Documentation

**相关条目**: num_of_operatives（Trigger）；operatives（Dynamic Variable）；intel_from_operatives_factor（Modifier）

---

## num_of_owned_factories

> 路径: Dynamic Variables
> **作用域**: Country

check the number of factories in owned states excluding any gained or lost through trade, relations, modifiers etc.

Source: Dynamic Variables Documentation

**相关条目**: num_of_owned_factories（Trigger）；owned_states（Dynamic Variable）；neighbors_owned（Dynamic Variable）；num_owned_states（Dynamic Variable）；owned_controlled_states（Dynamic Variable）；num_owned_controlled_states（Dynamic Variable）；num_of_factories（Dynamic Variable）；num_of_naval_factories（Dynamic Variable）

---

## num_of_supply_nodes

> 路径: Dynamic Variables
> **作用域**: Country

check amount of supply nodes

Source: Dynamic Variables Documentation

**相关条目**: num_of_supply_nodes（Trigger）；total_constructed_supply_node（Dynamic Variable）；total_constructed_naval_supply_hub（Dynamic Variable）；supply_units（Effect）；supply_factor（Modifier）；no_supply_grace（Modifier）；supply_node_range（Modifier）；get_supply_vehicles（Effect）

---

## num_operative_slots

> 路径: Dynamic Variables
> **作用域**: Country

Checks the number of available operative slots a country has.

Source: Dynamic Variables Documentation

**相关条目**: num_operative_slots（Trigger）；num_free_operative_slots（Dynamic Variable）；amount_research_slots（Dynamic Variable）；original_research_slots（Dynamic Variable）；set_research_slots（Effect）；free_building_slots（Trigger）；local_building_slots（Modifier）

---

## num_orders_groups

> 路径: Dynamic Variables
> **作用域**: Country

number of orders groups

Source: Dynamic Variables Documentation

**相关条目**: has_orders_group（Dynamic Variable）；ideology_groups（Dynamic Variable）；num_tech_sharing_groups（Dynamic Variable）

---

## num_owned_controlled_states

> 路径: Dynamic Variables
> **作用域**: Country

number of owned and core states

Source: Dynamic Variables Documentation

**相关条目**: owned_controlled_states（Dynamic Variable）；owned_states（Dynamic Variable）；num_owned_states（Dynamic Variable）；controlled_states（Dynamic Variable）；num_controlled_states（Dynamic Variable）；num_of_controlled_states（Dynamic Variable）；is_owned_and_controlled_by（Trigger）；random_owned_controlled_state（Effect）

---

## num_owned_states

> 路径: Dynamic Variables
> **作用域**: Country

number of owned states

Source: Dynamic Variables Documentation

**相关条目**: owned_states（Dynamic Variable）；owned_controlled_states（Dynamic Variable）；num_owned_controlled_states（Dynamic Variable）；num_owned_neighbour_states（Trigger）；neighbors_owned（Dynamic Variable）；num_of_owned_factories（Dynamic Variable）；states（Dynamic Variable）

---

## num_researched_technologies

> 路径: Dynamic Variables
> **作用域**: Country

Number of researched technologies

Source: Dynamic Variables Documentation

**相关条目**: num_researched_technologies（Trigger）；researched_techs（Dynamic Variable）；is_special_project_being_researched（Trigger）

---

## num_ships

> 路径: Dynamic Variables
> **作用域**: Country

number of ships

Source: Dynamic Variables Documentation

**相关条目**: num_ships（Dynamic Variable）；num_ships_with_type（Dynamic Variable）；destroy_ships（Effect）；ships_in_area（Trigger）；ships_in_state_ports（Trigger）；ships_at_battle_start（Modifier）

---

## num_ships_with_type

> 路径: Dynamic Variables
> **作用域**: Country

number of ships controlled in country, ship type is defined in target. example num_ships_with_type@carrier. can be a sub unit def type or one of carrier,capital,screen, submarine

Source: Dynamic Variables Documentation

**相关条目**: num_ships_with_type（Dynamic Variable）；num_units_with_type（Dynamic Variable）；num_armies_with_type（Dynamic Variable）；num_battalions_with_type（Dynamic Variable）；num_deployed_planes_with_type（Dynamic Variable）；num_ships（Dynamic Variable）

---

## num_subjects

> 路径: Dynamic Variables
> **作用域**: Country

check the number of subjects of nation

Source: Dynamic Variables Documentation

**相关条目**: num_subjects（Trigger）；subjects（Dynamic Variable）；subjects_autonomy_gain（Modifier）；country_and_all_subjects（Collection Operator）；autonomy_manpower_share_from_subjects（Modifier）

---

## num_target_equipment_in_armies

> 路径: Dynamic Variables
> **作用域**: Country

number of equipment required in armies of the country, equipment type token is defined in target. example num_target_equipment_in_armies@infantry_equipment

Source: Dynamic Variables Documentation

**相关条目**: num_target_equipment_in_armies_k（Dynamic Variable）；num_equipment_in_armies（Dynamic Variable）；num_equipment_in_armies_k（Dynamic Variable）；num_target_equipment（Dynamic Variable）；num_armies（Dynamic Variable）；num_armies_in_state（Dynamic Variable）；num_armies_with_type（Dynamic Variable）；teleport_armies（Effect）

---

## num_target_equipment_in_armies_k

> 路径: Dynamic Variables
> **作用域**: Country

number of equipment required in armies of the country in thousands, equipment type token is defined in target. example num_target_equipment_in_armies_k@infantry_equipment

Source: Dynamic Variables Documentation

**相关条目**: num_target_equipment_in_armies（Dynamic Variable）；num_equipment_in_armies（Dynamic Variable）；num_equipment_in_armies_k（Dynamic Variable）；num_target_equipment（Dynamic Variable）；num_armies（Dynamic Variable）；num_armies_in_state（Dynamic Variable）；num_armies_with_type（Dynamic Variable）；teleport_armies（Effect）

---

## num_tech_sharing_groups

> 路径: Dynamic Variables
> **作用域**: Country

checks how many groups a nation is a member of

Source: Dynamic Variables Documentation

**相关条目**: num_tech_sharing_groups（Trigger）；is_in_tech_sharing_group（Trigger）；add_to_tech_sharing_group（Effect）；modify_tech_sharing_bonus（Effect）；remove_from_tech_sharing_group（Effect）；ideology_groups（Dynamic Variable）；num_orders_groups（Dynamic Variable）；research_sharing_per_country_bonus（Modifier）

---

## occupied_countries

> 路径: Dynamic Variables
> **作用域**: Country

array of occupied countries

Source: Dynamic Variables Documentation

**相关条目**: countries（Dynamic Variable）；core_countries（Dynamic Variable）；game all_countries（Collection Input）；all_subject_countries（Trigger）；game all_possible_countries（Collection Input）；get_sorted_scored_countries（Effect）；get_sorted_scored_countries_temp（Effect）

---

## operatives

> 路径: Dynamic Variables
> **作用域**: Country

all operatives of a country

Source: Dynamic Variables Documentation

**相关条目**: num_of_operatives（Dynamic Variable）；intel_from_operatives_factor（Modifier）

---

## opinion

> 路径: Dynamic Variables
> **作用域**: Country

opinion of a country targeted on another one. example GER.opinion@ENG

Source: Dynamic Variables Documentation

**相关条目**: has_opinion（Trigger）；add_opinion_modifier（Effect）；has_opinion_modifier（Trigger）；opinion_gain_monthly（Modifier）；trade_opinion_factor（Modifier）；remove_opinion_modifier（Effect）；opinion_gain_monthly_factor（Modifier）；faction_trade_opinion_factor（Modifier）

---

## original_research_slots

> 路径: Dynamic Variables
> **作用域**: Country

check number of research slots at start of game

Source: Dynamic Variables Documentation

**相关条目**: original_research_slots（Trigger）；amount_research_slots（Dynamic Variable）；set_research_slots（Effect）；original_tag（Dynamic Variable）；num_operative_slots（Dynamic Variable）；num_free_operative_slots（Dynamic Variable）

---

## original_tag

> 路径: Dynamic Variables
> **作用域**: Country

returns the original tag of a country

Source: Dynamic Variables Documentation

**相关条目**: original_tag（Trigger）；all_country_with_original_tag（Trigger）；any_country_with_original_tag（Trigger）；every_country_with_original_tag（Effect）；any_country_with_original_tag_of（Trigger）；random_country_with_original_tag（Effect）；any_other_country_with_original_tag_of（Trigger）；original_research_slots（Dynamic Variable）

---

## overlord

> 路径: Dynamic Variables
> **作用域**: Country

master of this subject

Source: Dynamic Variables Documentation

**相关条目**: cic_to_overlord_factor（Modifier）；mic_to_overlord_factor（Modifier）；overlord_trade_cost_factor（Modifier）；autonomy_gain_ll_to_overlord（Modifier）；resources_to_overlord_factor（Modifier）；extra_trade_to_overlord_factor（Modifier）；lend_lease_tension_with_overlord（Modifier）；autonomy_gain_ll_to_overlord_factor（Modifier）

---

## owned_controlled_states

> 路径: Dynamic Variables
> **作用域**: Country

array owned and core states

Source: Dynamic Variables Documentation

**相关条目**: num_owned_controlled_states（Dynamic Variable）；owned_states（Dynamic Variable）；num_owned_states（Dynamic Variable）；controlled_states（Dynamic Variable）；num_controlled_states（Dynamic Variable）；num_of_controlled_states（Dynamic Variable）；is_owned_and_controlled_by（Trigger）；random_owned_controlled_state（Effect）

---

## owned_states

> 路径: Dynamic Variables
> **作用域**: Country

array of owned states

Source: Dynamic Variables Documentation

**相关条目**: owned_states（Collection Operator）；num_owned_states（Dynamic Variable）；owned_controlled_states（Dynamic Variable）；num_owned_controlled_states（Dynamic Variable）；num_owned_neighbour_states（Trigger）；neighbors_owned（Dynamic Variable）；num_of_owned_factories（Dynamic Variable）；states（Dynamic Variable）

---

## party_popularity

> 路径: Dynamic Variables
> **作用域**: Country

popularity of targeted party [0.00, 1.00]. example party_popularity@democratic. May also target ruling_party. This also supports country variables, so you can party_popularity@my_var_name for variables that store ideologies

Source: Dynamic Variables Documentation

**相关条目**: party_popularity_100（Dynamic Variable）；highest_party_popularity（Dynamic Variable）；party_popularity_stability_factor（Modifier）；add_popularity（Effect）；highest_party_ideology（Dynamic Variable）；current_party_ideology_group（Dynamic Variable）；party_leader（Effect）；set_party_name（Effect）

---

## party_popularity_100

> 路径: Dynamic Variables
> **作用域**: Country

popularity of targeted party [0.00, 100.00]. example party_popularity_100@democratic. May also target ruling_party. This also supports country variables, so you can party_popularity_100@my_var_name for variables that store ideologies

Source: Dynamic Variables Documentation

**相关条目**: party_popularity（Dynamic Variable）；highest_party_popularity（Dynamic Variable）；party_popularity_stability_factor（Modifier）；add_popularity（Effect）；highest_party_ideology（Dynamic Variable）；current_party_ideology_group（Dynamic Variable）；party_leader（Effect）；set_party_name（Effect）

---

## pc_current_score

> 路径: Dynamic Variables
> **作用域**: Country

Checks country's total peace conference score. Only usable if the country is on the winning side.

Source: Dynamic Variables Documentation

**相关条目**: pc_current_score（Trigger）；current_party_ideology_group（Dynamic Variable）；potential_and_current_enemies（Dynamic Variable）；current_conscription_amount（Trigger）；any_war_score（Dynamic Variable）；pc_total_score（Dynamic Variable）；faction_influence_score（Dynamic Variable）

---

## pc_total_score

> 路径: Dynamic Variables
> **作用域**: Country

Checks country's total peace conference score. Only usable if the country is on the winning side.

Source: Dynamic Variables Documentation

**相关条目**: pc_total_score（Trigger）；any_war_score（Dynamic Variable）；pc_current_score（Dynamic Variable）；faction_influence_score（Dynamic Variable）；add_autonomy_score（Effect）

---

## political_advisor

> 路径: Dynamic Variables
> **作用域**: Country

returns an array with the currently hired political advisors of the country

Source: Dynamic Variables Documentation

**相关条目**: is_political_advisor（Trigger）；political_power（Dynamic Variable）；has_political_power（Dynamic Variable）；political_power_daily（Dynamic Variable）；political_power_growth（Dynamic Variable）；add_political_power（Effect）；set_political_party（Effect）

---

## political_power

> 路径: Dynamic Variables
> **作用域**: Country

total political power of country

Source: Dynamic Variables Documentation

**相关条目**: has_political_power（Dynamic Variable）；political_power_daily（Dynamic Variable）；political_power_growth（Dynamic Variable）；add_political_power（Effect）；set_political_power（Effect）；political_power_cost（Modifier）；political_power_gain（Modifier）

---

## political_power_daily

> 路径: Dynamic Variables
> **作用域**: Country

Checks if daily political power increase is more or less that specified value

Source: Dynamic Variables Documentation

**相关条目**: political_power_daily（Trigger）；political_power（Dynamic Variable）；has_political_power（Dynamic Variable）；political_power_growth（Dynamic Variable）；add_political_power（Effect）；set_political_power（Effect）；political_power_cost（Modifier）

---

## political_power_growth

> 路径: Dynamic Variables
> **作用域**: Country

Check the value of political power daily growth.Exacmple: political_power_growth > 0

Source: Dynamic Variables Documentation

**相关条目**: political_power_growth（Trigger）；political_power（Dynamic Variable）；has_political_power（Dynamic Variable）；political_power_daily（Dynamic Variable）；add_political_power（Effect）；set_political_power（Effect）；political_power_cost（Modifier）

---

## potential_and_current_enemies

> 路径: Dynamic Variables
> **作用域**: Country

array of potential and actual enemies

Source: Dynamic Variables Documentation

**相关条目**: pc_current_score（Dynamic Variable）；current_party_ideology_group（Dynamic Variable）；enemies（Dynamic Variable）；enemies_of_allies（Dynamic Variable）；enemies_strength_ratio（Dynamic Variable）；enemies_naval_strength_ratio（Dynamic Variable）；current_conscription_amount（Trigger）

---

## power_balance_daily

> 路径: Dynamic Variables
> **作用域**: Country

current total power balance daily change

Source: Dynamic Variables Documentation

**相关条目**: power_balance_daily（Modifier）；power_balance_value（Dynamic Variable）；power_balance_weekly（Dynamic Variable）；power_balance_daily_change（Dynamic Variable）；power_balance_weekly_change（Dynamic Variable）；has_power_balance（Trigger）；set_power_balance（Effect）

---

## power_balance_value

> 路径: Dynamic Variables
> **作用域**: Country

current power balance value

Source: Dynamic Variables Documentation

**相关条目**: power_balance_value（Dynamic Variable）；power_balance_daily（Dynamic Variable）；power_balance_weekly（Dynamic Variable）；power_balance_daily_change（Dynamic Variable）；power_balance_weekly_change（Dynamic Variable）；has_power_balance（Trigger）；set_power_balance（Effect）

---

## power_balance_weekly

> 路径: Dynamic Variables
> **作用域**: Country

current total power balance weekly change

Source: Dynamic Variables Documentation

**相关条目**: power_balance_weekly（Modifier）；power_balance_daily（Dynamic Variable）；power_balance_value（Dynamic Variable）；power_balance_daily_change（Dynamic Variable）；power_balance_weekly_change（Dynamic Variable）；has_power_balance（Trigger）；set_power_balance（Effect）

---

## researched_techs

> 路径: Dynamic Variables
> **作用域**: Country

returns the array of researched technologies

Source: Dynamic Variables Documentation

**相关条目**: num_researched_technologies（Dynamic Variable）；is_special_project_being_researched（Trigger）

---

## resource

> 路径: Dynamic Variables
> **作用域**: Country

number of surplus resources in country, resource type is defined in target resource@steel

Source: Dynamic Variables Documentation

**相关条目**: resource（Dynamic Variable）；resource_consumed（Dynamic Variable）；resource_exported（Dynamic Variable）；resource_imported（Dynamic Variable）；resource_produced（Dynamic Variable）；global_resource_extracted（Dynamic Variable）；faction_resource_extracted（Dynamic Variable）；global_resource_extracted_total（Dynamic Variable）

---

## resource_consumed

> 路径: Dynamic Variables
> **作用域**: Country

number of resources consumed by country, resource type is defined in target resource_consumed@steel

Source: Dynamic Variables Documentation

**相关条目**: resource（Dynamic Variable）；resource_exported（Dynamic Variable）；resource_imported（Dynamic Variable）；resource_produced（Dynamic Variable）；global_resource_extracted（Dynamic Variable）；faction_resource_extracted（Dynamic Variable）；global_resource_extracted_total（Dynamic Variable）

---

## resource_exported

> 路径: Dynamic Variables
> **作用域**: Country

number of resources exported by country, resource type is defined in target resource_exported@steel

Source: Dynamic Variables Documentation

**相关条目**: resource（Dynamic Variable）；resource_consumed（Dynamic Variable）；resource_imported（Dynamic Variable）；resource_produced（Dynamic Variable）；global_resource_extracted（Dynamic Variable）；faction_resource_extracted（Dynamic Variable）；global_resource_extracted_total（Dynamic Variable）

---

## resource_imported

> 路径: Dynamic Variables
> **作用域**: Country

number of resources imported by country, resource type is defined in target resource_imported@steel

Source: Dynamic Variables Documentation

**相关条目**: resource（Dynamic Variable）；resource_consumed（Dynamic Variable）；resource_exported（Dynamic Variable）；resource_produced（Dynamic Variable）；global_resource_extracted（Dynamic Variable）；faction_resource_extracted（Dynamic Variable）；global_resource_extracted_total（Dynamic Variable）

---

## resource_produced

> 路径: Dynamic Variables
> **作用域**: Country

number of resources produced by country, resource type is defined in target. example resource_produced@steel

Source: Dynamic Variables Documentation

**相关条目**: resource（Dynamic Variable）；resource_consumed（Dynamic Variable）；resource_exported（Dynamic Variable）；resource_imported（Dynamic Variable）；global_resource_extracted（Dynamic Variable）；faction_resource_extracted（Dynamic Variable）；global_resource_extracted_total（Dynamic Variable）

---

## stability

> 路径: Dynamic Variables
> **作用域**: Country

stability of a country

Source: Dynamic Variables Documentation

**相关条目**: has_stability（Dynamic Variable）；add_stability（Effect）；set_stability（Effect）；stability_factor（Modifier）；stability_weekly（Modifier）；war_stability_factor（Modifier）；stability_weekly_factor（Modifier）

---

## subjects

> 路径: Dynamic Variables
> **作用域**: Country

array of subjects

Source: Dynamic Variables Documentation

**相关条目**: num_subjects（Dynamic Variable）；subjects_autonomy_gain（Modifier）；country_and_all_subjects（Collection Operator）；autonomy_manpower_share_from_subjects（Modifier）

---

## surrender_progress

> 路径: Dynamic Variables
> **作用域**: Country

check if a country is close to surrendering

Source: Dynamic Variables Documentation

**相关条目**: surrender_progress（Trigger）；surrender_limit（Modifier）；forced_surrender_limit（Modifier）；max_surrender_limit_offset（Modifier）；decryption_progress（Dynamic Variable）；compare_autonomy_progress_ratio（Dynamic Variable）；focus_progress（Trigger）

---

## theorist

> 路径: Dynamic Variables
> **作用域**: Country

returns the currently hired theorist of the country

Source: Dynamic Variables Documentation

**相关条目**: is_theorist（Trigger）

---

## total_constructed_air_base

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of air_base

Source: Dynamic Variables Documentation

**相关条目**: total_constructed_anti_air（Dynamic Variable）；base_fuel_gain（Modifier）；base_fuel_gain_factor（Modifier）；total_constructed_port（Dynamic Variable）；total_constructed_other（Dynamic Variable）；total_constructed_radar（Dynamic Variable）；total_constructed_dockyard（Dynamic Variable）；total_constructed_refinery（Dynamic Variable）

---

## total_constructed_anti_air

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of anti_air

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_anti_air（Dynamic Variable）；navy_anti_air_attack（Modifier）；navy_anti_air_attack_factor（Modifier）；static_anti_air_damage_factor（Modifier）；static_anti_air_hit_chance_factor（Modifier）；total_constructed_air_base（Dynamic Variable）；total_equipment_produced_anti_tank（Dynamic Variable）；license_anti_tank_eq_cost_factor（Modifier）

---

## total_constructed_civilian_factory

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of civilian_factory

Source: Dynamic Variables Documentation

**相关条目**: total_constructed_military_factory（Dynamic Variable）；civilian_factory_use（Modifier）；civilian_intel（Dynamic Variable）；num_of_civilian_factories（Dynamic Variable）；num_of_civilian_factories_in_cores（Dynamic Variable）；num_of_available_civilian_factories（Dynamic Variable）；num_of_civilian_factories_available_for_projects（Dynamic Variable）；arms_factory_level（Dynamic Variable）

---

## total_constructed_dockyard

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of dockyard

Source: Dynamic Variables Documentation

**相关条目**: dockyard_donations（Modifier）；industrial_capacity_dockyard（Modifier）；industrial_capacity_dockyard_powered（Modifier）；total_constructed_port（Dynamic Variable）；total_constructed_other（Dynamic Variable）；total_constructed_radar（Dynamic Variable）；total_constructed_air_base（Dynamic Variable）；total_constructed_anti_air（Dynamic Variable）

---

## total_constructed_fuel_silo

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of fuel_silo

Source: Dynamic Variables Documentation

**相关条目**: total_constructed_port（Dynamic Variable）；total_constructed_other（Dynamic Variable）；total_constructed_radar（Dynamic Variable）；total_constructed_air_base（Dynamic Variable）；total_constructed_anti_air（Dynamic Variable）；total_constructed_dockyard（Dynamic Variable）；total_constructed_refinery（Dynamic Variable）；total_constructed_land_fort（Dynamic Variable）

---

## total_constructed_gun_emplacement

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of gun_emplacement

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_emplacement_gun_ammo（Dynamic Variable）；total_equipment_produced_railway_gun（Dynamic Variable）；create_railway_gun（Effect）；railway_gun_bombardment_factor（Modifier）；naval_heavy_gun_hit_chance_factor（Modifier）；naval_light_gun_hit_chance_factor（Modifier）；total_constructed_port（Dynamic Variable）；total_constructed_other（Dynamic Variable）

---

## total_constructed_infrastructure

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of infrastructure

Source: Dynamic Variables Documentation

**相关条目**: infrastructure_level（Dynamic Variable）；local_resource_gain_efficiency_per_infrastructure（Modifier）；local_factory_energy_consumption_per_infrastructure（Modifier）；total_constructed_port（Dynamic Variable）；total_constructed_other（Dynamic Variable）；total_constructed_radar（Dynamic Variable）；total_constructed_air_base（Dynamic Variable）；total_constructed_anti_air（Dynamic Variable）

---

## total_constructed_land_fort

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of land_fort

Source: Dynamic Variables Documentation

**相关条目**: total_constructed_naval_fort（Dynamic Variable）；land_doctrine_level（Dynamic Variable）；total_equipment_produced_land_cruiser（Dynamic Variable）；land_night_attack（Modifier）；land_reinforce_rate（Modifier）；land_doctrine_cost_factor（Modifier）；land_equipment_upgrade_xp_cost（Modifier）

---

## total_constructed_military_factory

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of military_factory

Source: Dynamic Variables Documentation

**相关条目**: total_constructed_civilian_factory（Dynamic Variable）；manpower_per_military_factory（Dynamic Variable）；military_factory_donations（Modifier）；arms_factory_level（Dynamic Variable）；total_constructed_port（Dynamic Variable）；total_constructed_other（Dynamic Variable）；total_constructed_radar（Dynamic Variable）

---

## total_constructed_naval_fort

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of naval_fort

Source: Dynamic Variables Documentation

**相关条目**: total_constructed_land_fort（Dynamic Variable）；total_constructed_naval_supply_hub（Dynamic Variable）；total_constructed_naval_headquarter（Dynamic Variable）；total_constructed_port（Dynamic Variable）；total_constructed_other（Dynamic Variable）；total_constructed_radar（Dynamic Variable）；total_constructed_air_base（Dynamic Variable）；total_constructed_anti_air（Dynamic Variable）

---

## total_constructed_naval_headquarter

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of naval_headquarter

Source: Dynamic Variables Documentation

**相关条目**: total_constructed_naval_fort（Dynamic Variable）；total_constructed_naval_supply_hub（Dynamic Variable）；total_constructed_port（Dynamic Variable）；total_constructed_other（Dynamic Variable）；total_constructed_radar（Dynamic Variable）；total_constructed_air_base（Dynamic Variable）；total_constructed_anti_air（Dynamic Variable）；total_constructed_dockyard（Dynamic Variable）

---

## total_constructed_naval_supply_hub

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of naval_supply_hub

Source: Dynamic Variables Documentation

**相关条目**: total_constructed_supply_node（Dynamic Variable）；total_constructed_naval_fort（Dynamic Variable）；total_constructed_naval_headquarter（Dynamic Variable）；naval_supply_consumption_factor（Modifier）；total_constructed_port（Dynamic Variable）；total_constructed_other（Dynamic Variable）；total_constructed_radar（Dynamic Variable）；total_constructed_air_base（Dynamic Variable）

---

## total_constructed_nuclear_reactor

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of nuclear_reactor

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_nuclear_missile（Dynamic Variable）；add_nuclear_bombs（Effect）；nuclear_production（Modifier）；nuclear_production_factor（Modifier）；total_constructed_port（Dynamic Variable）；total_constructed_other（Dynamic Variable）；total_constructed_radar（Dynamic Variable）；total_constructed_air_base（Dynamic Variable）

---

## total_constructed_other

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of other

Source: Dynamic Variables Documentation

**相关条目**: all_other_country（Trigger）；any_other_country（Trigger）；every_other_country（Effect）；any_other_country_of（Trigger）；random_other_country（Effect）；can_guarantee_other_ideologies（Modifier）；any_other_country_with_original_tag_of（Trigger）；total_constructed_port（Dynamic Variable）

---

## total_constructed_port

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of port

Source: Dynamic Variables Documentation

**相关条目**: port_strike（Modifier）；total_constructed_other（Dynamic Variable）；total_constructed_radar（Dynamic Variable）；total_constructed_air_base（Dynamic Variable）；total_constructed_anti_air（Dynamic Variable）；total_constructed_dockyard（Dynamic Variable）；total_constructed_refinery（Dynamic Variable）；total_constructed_fuel_silo（Dynamic Variable）

---

## total_constructed_radar

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of radar

Source: Dynamic Variables Documentation

**相关条目**: total_constructed_port（Dynamic Variable）；total_constructed_other（Dynamic Variable）；total_constructed_air_base（Dynamic Variable）；total_constructed_anti_air（Dynamic Variable）；total_constructed_dockyard（Dynamic Variable）；total_constructed_refinery（Dynamic Variable）；total_constructed_fuel_silo（Dynamic Variable）；total_constructed_land_fort（Dynamic Variable）

---

## total_constructed_refinery

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of refinery

Source: Dynamic Variables Documentation

**相关条目**: total_constructed_port（Dynamic Variable）；total_constructed_other（Dynamic Variable）；total_constructed_radar（Dynamic Variable）；total_constructed_air_base（Dynamic Variable）；total_constructed_anti_air（Dynamic Variable）；total_constructed_dockyard（Dynamic Variable）；total_constructed_fuel_silo（Dynamic Variable）；total_constructed_land_fort（Dynamic Variable）

---

## total_constructed_rocket_site

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of rocket_site

Source: Dynamic Variables Documentation

**相关条目**: num_rocket（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）；rocket_attack_factor（Modifier）；modifier_army_sub_unit_category_rocket_artillery_attack_factor（Modifier）；total_constructed_port（Dynamic Variable）；total_constructed_other（Dynamic Variable）；total_constructed_radar（Dynamic Variable）；total_constructed_air_base（Dynamic Variable）

---

## total_constructed_supply_node

> 路径: Dynamic Variables
> **作用域**: Country

Total constructions of supply_node

Source: Dynamic Variables Documentation

**相关条目**: supply_node_range（Modifier）；total_constructed_naval_supply_hub（Dynamic Variable）；total_constructed_port（Dynamic Variable）；total_constructed_other（Dynamic Variable）；total_constructed_radar（Dynamic Variable）；total_constructed_air_base（Dynamic Variable）；total_constructed_anti_air（Dynamic Variable）；total_constructed_dockyard（Dynamic Variable）

---

## total_equipment_produced_

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of type

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）；total_equipment_produced_carrier（Dynamic Variable）；total_equipment_produced_fighter（Dynamic Variable）

---

## total_equipment_produced_air_transport

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typeair_transport

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_anti_air（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）

---

## total_equipment_produced_amphibious

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typeamphibious

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）；total_equipment_produced_carrier（Dynamic Variable）

---

## total_equipment_produced_anti_air

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typeanti_air

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_anti_tank（Dynamic Variable）；total_equipment_produced_air_transport（Dynamic Variable）；total_constructed_anti_air（Dynamic Variable）；navy_anti_air_attack（Modifier）；navy_anti_air_attack_factor（Modifier）；static_anti_air_damage_factor（Modifier）；static_anti_air_hit_chance_factor（Modifier）；total_equipment_produced_（Dynamic Variable）

---

## total_equipment_produced_anti_tank

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typeanti_tank

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_anti_air（Dynamic Variable）；license_anti_tank_eq_cost_factor（Modifier）；license_anti_tank_eq_production_speed_factor（Modifier）；license_anti_tank_eq_tech_difference_speed_factor（Modifier）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）

---

## total_equipment_produced_armor

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typearmor

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）；total_equipment_produced_carrier（Dynamic Variable）；total_equipment_produced_fighter（Dynamic Variable）

---

## total_equipment_produced_artillery

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typeartillery

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）；total_equipment_produced_carrier（Dynamic Variable）

---

## total_equipment_produced_ballistic_missile

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typeballistic_missile

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_missile（Dynamic Variable）；total_equipment_produced_sam_missile（Dynamic Variable）；total_equipment_produced_nuclear_missile（Dynamic Variable）；total_equipment_produced_missile_launcher（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）

---

## total_equipment_produced_capital_ship

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typecapital_ship

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_screen_ship（Dynamic Variable）；total_equipment_produced_support_ship（Dynamic Variable）；navy_capital_ship_attack_factor（Modifier）；navy_capital_ship_defence_factor（Modifier）；navy_capital_ship_attack_factor_against（Modifier）；navy_capital_ship_defence_factor_against（Modifier）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）

---

## total_equipment_produced_carrier

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typecarrier

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）；total_equipment_produced_fighter（Dynamic Variable）

---

## total_equipment_produced_cas

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typecas

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）；total_equipment_produced_carrier（Dynamic Variable）；total_equipment_produced_fighter（Dynamic Variable）

---

## total_equipment_produced_convoy

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typeconvoy

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）；total_equipment_produced_carrier（Dynamic Variable）；total_equipment_produced_fighter（Dynamic Variable）

---

## total_equipment_produced_emplacement_gun_ammo

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typeemplacement_gun_ammo

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_railway_gun（Dynamic Variable）；total_constructed_gun_emplacement（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）

---

## total_equipment_produced_fighter

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typefighter

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_heavy_fighter（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）

---

## total_equipment_produced_flame

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typeflame

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）；total_equipment_produced_carrier（Dynamic Variable）；total_equipment_produced_fighter（Dynamic Variable）

---

## total_equipment_produced_floating_harbor

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typefloating_harbor

Source: Dynamic Variables Documentation

**相关条目**: floating_harbor_range（Modifier）；floating_harbor_supply（Modifier）；floating_harbor_duration（Modifier）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）

---

## total_equipment_produced_heavy_fighter

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typeheavy_fighter

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_fighter（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）

---

## total_equipment_produced_infantry

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typeinfantry

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）；total_equipment_produced_carrier（Dynamic Variable）

---

## total_equipment_produced_interceptor

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typeinterceptor

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）；total_equipment_produced_carrier（Dynamic Variable）

---

## total_equipment_produced_land_cruiser

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typeland_cruiser

Source: Dynamic Variables Documentation

**相关条目**: land_equipment_upgrade_xp_cost（Modifier）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）

---

## total_equipment_produced_maritime_patrol_plane

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typemaritime_patrol_plane

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_scout_plane（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）

---

## total_equipment_produced_mechanized

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typemechanized

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）；total_equipment_produced_carrier（Dynamic Variable）

---

## total_equipment_produced_missile

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typemissile

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_sam_missile（Dynamic Variable）；total_equipment_produced_nuclear_missile（Dynamic Variable）；total_equipment_produced_missile_launcher（Dynamic Variable）；total_equipment_produced_ballistic_missile（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）

---

## total_equipment_produced_missile_launcher

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typemissile_launcher

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_missile（Dynamic Variable）；total_equipment_produced_sam_missile（Dynamic Variable）；total_equipment_produced_nuclear_missile（Dynamic Variable）；total_equipment_produced_ballistic_missile（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）

---

## total_equipment_produced_motorized

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typemotorized

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）；total_equipment_produced_carrier（Dynamic Variable）

---

## total_equipment_produced_naval_bomber

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typenaval_bomber

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_tactical_bomber（Dynamic Variable）；total_equipment_produced_strategic_bomber（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）

---

## total_equipment_produced_nuclear_missile

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typenuclear_missile

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_missile（Dynamic Variable）；total_equipment_produced_sam_missile（Dynamic Variable）；total_equipment_produced_missile_launcher（Dynamic Variable）；total_equipment_produced_ballistic_missile（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）

---

## total_equipment_produced_railway_gun

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typerailway_gun

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_emplacement_gun_ammo（Dynamic Variable）；create_railway_gun（Effect）；railway_gun_bombardment_factor（Modifier）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）

---

## total_equipment_produced_rocket

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typerocket

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_carrier（Dynamic Variable）；total_equipment_produced_fighter（Dynamic Variable）

---

## total_equipment_produced_sam_missile

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typesam_missile

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_missile（Dynamic Variable）；total_equipment_produced_nuclear_missile（Dynamic Variable）；total_equipment_produced_missile_launcher（Dynamic Variable）；total_equipment_produced_ballistic_missile（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）

---

## total_equipment_produced_scout_plane

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typescout_plane

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_maritime_patrol_plane（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）

---

## total_equipment_produced_screen_ship

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typescreen_ship

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_capital_ship（Dynamic Variable）；total_equipment_produced_support_ship（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）

---

## total_equipment_produced_strategic_bomber

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typestrategic_bomber

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_naval_bomber（Dynamic Variable）；total_equipment_produced_tactical_bomber（Dynamic Variable）；air_strategic_bomber_night_penalty（Modifier）；air_strategic_bomber_bombing_factor（Modifier）；air_strategic_bomber_defence_factor（Modifier）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）

---

## total_equipment_produced_submarine

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typesubmarine

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）；total_equipment_produced_carrier（Dynamic Variable）

---

## total_equipment_produced_suicide

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typesuicide

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）；total_equipment_produced_carrier（Dynamic Variable）

---

## total_equipment_produced_support

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typesupport

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_support_ship（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）

---

## total_equipment_produced_support_ship

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typesupport_ship

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_screen_ship（Dynamic Variable）；total_equipment_produced_capital_ship（Dynamic Variable）；total_equipment_produced_support（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）

---

## total_equipment_produced_tactical_bomber

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typetactical_bomber

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_naval_bomber（Dynamic Variable）；total_equipment_produced_strategic_bomber（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_train（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）

---

## total_equipment_produced_train

> 路径: Dynamic Variables
> **作用域**: Country

Total produced equipment of typetrain

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）；total_equipment_produced_flame（Dynamic Variable）；total_equipment_produced_convoy（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）；total_equipment_produced_carrier（Dynamic Variable）；total_equipment_produced_fighter（Dynamic Variable）

---

## countries

> 路径: Dynamic Variables
> **作用域**: Global

get array of all countries (including non existing

Source: Dynamic Variables Documentation

**相关条目**: core_countries（Dynamic Variable）；occupied_countries（Dynamic Variable）；game all_countries（Collection Input）；all_subject_countries（Trigger）；game all_possible_countries（Collection Input）；get_sorted_scored_countries（Effect）；get_sorted_scored_countries_temp（Effect）

---

## date

> 路径: Dynamic Variables
> **作用域**: Global

get date value that can be comparable to other date values and localized using GetDateString/GetDateStringShortMonth/GetDateStringNoHour/GetDateStringNoHourLong scripted locs

Source: Dynamic Variables Documentation

**相关条目**: date（Trigger）；has_start_date（Trigger）

---

## difficulty

> 路径: Dynamic Variables
> **作用域**: Global

check if the difficulty is above or below specified value 0-2 (difficulty enum). Example: difficulty > 0 (above easy)

Source: Dynamic Variables Documentation

**相关条目**: difficulty（Trigger）；has_custom_difficulty_setting（Trigger）；has_any_custom_difficulty_setting（Trigger）；has_country_custom_difficulty_setting（Trigger）

---

## global_resource_extracted

> 路径: Dynamic Variables
> **作用域**: Global

total amount of specific resource extracted by the world, resource type is defined in target global_resource_extracted@steel

Source: Dynamic Variables Documentation

**相关条目**: global_resource_extracted_total（Dynamic Variable）；faction_resource_extracted（Dynamic Variable）；faction_resource_extracted_total（Dynamic Variable）；resource（Dynamic Variable）；resource_consumed（Dynamic Variable）；resource_exported（Dynamic Variable）；resource_imported（Dynamic Variable）

---

## global_resource_extracted_total

> 路径: Dynamic Variables
> **作用域**: Global

total amount of resources extracted by the world

Source: Dynamic Variables Documentation

**相关条目**: global_resource_extracted（Dynamic Variable）；faction_resource_extracted（Dynamic Variable）；faction_resource_extracted_total（Dynamic Variable）；resource（Dynamic Variable）；resource_consumed（Dynamic Variable）；resource_exported（Dynamic Variable）；resource_imported（Dynamic Variable）

---

## ideology_groups

> 路径: Dynamic Variables
> **作用域**: Global

array of objects in ideology_groups database

Source: Dynamic Variables Documentation

**相关条目**: num_orders_groups（Dynamic Variable）；num_tech_sharing_groups（Dynamic Variable）；highest_party_ideology（Dynamic Variable）；current_party_ideology_group（Dynamic Variable）；has_ideology（Trigger）；has_ideology_group（Trigger）；kill_ideology_leader（Effect）

---

## majors

> 路径: Dynamic Variables
> **作用域**: Global

get array of all majors (including non existing

Source: Dynamic Variables Documentation

---

## num_days

> 路径: Dynamic Variables
> **作用域**: Global

current total days

Source: Dynamic Variables Documentation

**相关条目**: days_mission_timeout（Dynamic Variable）；days_decision_timeout（Dynamic Variable）；days_since_capitulated（Dynamic Variable）；days_until_next_election（Dynamic Variable）；days_since_last_strategic_bombing（Dynamic Variable）；add_days_remove（Effect）；air_invasion_prep_days（Modifier）

---

## num_of_career_profile_points

> 路径: Dynamic Variables
> **作用域**: Global

check amount of gained career points

Source: Dynamic Variables Documentation

**相关条目**: num_of_career_profile_points（Trigger）；career_profile_check_points（Trigger）；career_profile_check_medal（Trigger）；career_profile_check_ratio（Trigger）；career_profile_check_value（Trigger）；career_profile_check_ribbon（Trigger）；career_profile_has_player_flag（Trigger）；career_profile_step_missiolini（Effect）

---

## operations

> 路径: Dynamic Variables
> **作用域**: Global

array of objects in operations database

Source: Dynamic Variables Documentation

**相关条目**: num_finished_operations（Trigger）

---

## pc_turn

> 路径: Dynamic Variables
> **作用域**: Global

Checks turn number in PC.

Source: Dynamic Variables Documentation

**相关条目**: pc_turn（Trigger）；turn_operative（Effect）

---

## power_balance_daily_change

> 路径: Dynamic Variables
> **作用域**: Global

compares current total daily change of a power balance

Source: Dynamic Variables Documentation

**相关条目**: power_balance_daily_change（Trigger）；power_balance_daily（Dynamic Variable）；power_balance_value（Dynamic Variable）；power_balance_weekly（Dynamic Variable）；power_balance_weekly_change（Dynamic Variable）；has_power_balance（Trigger）；set_power_balance（Effect）

---

## power_balance_value

> 路径: Dynamic Variables
> **作用域**: Global

compares current value of a power balance

Source: Dynamic Variables Documentation

**相关条目**: power_balance_value（Dynamic Variable）；power_balance_daily（Dynamic Variable）；power_balance_weekly（Dynamic Variable）；power_balance_daily_change（Dynamic Variable）；power_balance_weekly_change（Dynamic Variable）；has_power_balance（Trigger）；set_power_balance（Effect）

---

## power_balance_weekly_change

> 路径: Dynamic Variables
> **作用域**: Global

compares current total weekly change of a power balance

Source: Dynamic Variables Documentation

**相关条目**: power_balance_weekly_change（Trigger）；power_balance_daily（Dynamic Variable）；power_balance_value（Dynamic Variable）；power_balance_weekly（Dynamic Variable）；power_balance_daily_change（Dynamic Variable）；has_power_balance（Trigger）；set_power_balance（Effect）

---

## province_controllers

> 路径: Dynamic Variables
> **作用域**: Global

get array of all province controllers. Example: province_controllers^4135

Source: Dynamic Variables Documentation

**相关条目**: facility_province_id（Dynamic Variable）；Province（Localization Object）；province_vp（Trigger）；goto_province（Effect）；controls_province（Trigger）；set_province_name（Effect）；reset_province_name（Effect）；add_province_modifier（Effect）

---

## states

> 路径: Dynamic Variables
> **作用域**: Global

get array of all states

Source: Dynamic Variables Documentation

**相关条目**: core_states（Dynamic Variable）；owned_states（Dynamic Variable）；num_core_states（Dynamic Variable）；num_owned_states（Dynamic Variable）；controlled_states（Dynamic Variable）；num_occupied_states（Dynamic Variable）；num_controlled_states（Dynamic Variable）；owned_controlled_states（Dynamic Variable）

---

## technology

> 路径: Dynamic Variables
> **作用域**: Global

array of objects in technology database

Source: Dynamic Variables Documentation

**相关条目**: set_technology（Effect）；inherit_technology（Effect）；is_researching_technology（Trigger）；mark_technology_tree_layout_dirty（Effect）

---

## threat

> 路径: Dynamic Variables
> **作用域**: Global

check the global threat value (world tension). 0-1 value

Source: Dynamic Variables Documentation

**相关条目**: threat（Trigger）；mine_threat（Dynamic Variable）；convoy_threat（Dynamic Variable）；add_threat（Effect）；add_named_threat（Effect）

---

## year

> 路径: Dynamic Variables
> **作用域**: Global

current year

Source: Dynamic Variables Documentation

---

## funds

> 路径: Dynamic Variables
> **作用域**: Military Industrial Organization

Funds of the military industrial organization

Source: Dynamic Variables Documentation

**相关条目**: add_mio_funds（Effect）；set_mio_funds（Effect）；add_mio_funds_gain_factor（Effect）；set_mio_funds_gain_factor（Effect）；military_industrial_organization_funds_gain（Modifier）

---

## max_task_capacity

> 路径: Dynamic Variables
> **作用域**: Military Industrial Organization

Maximum task capacity of the military industrial organization.

Source: Dynamic Variables Documentation

**相关条目**: add_mio_task_capacity（Effect）；set_mio_task_capacity（Effect）；military_industrial_organization_task_capacity（Modifier）；is_mio_assigned_to_task（Trigger）；transport_capacity（Modifier）；naval_invasion_capacity（Modifier）；army_fuel_capacity_factor（Modifier）；industrial_capacity_factory（Modifier）

---

## modifier

> 路径: Dynamic Variables
> **作用域**: Military Industrial Organization

Value of the modifier stored in the military industrial organization.

Source: Dynamic Variables Documentation

**相关条目**: modifier（Dynamic Variable）；unit_modifier（Dynamic Variable）；leader_modifier（Dynamic Variable）；sum_unit_terrain_modifier（Dynamic Variable）；add_state_modifier（Effect）；has_combat_modifier（Trigger）；add_dynamic_modifier（Effect）

---

## number_of_currently_assigned_tasks

> 路径: Dynamic Variables
> **作用域**: Military Industrial Organization

Number of tasks the military industrial organization is currently assigned to

Source: Dynamic Variables Documentation

**相关条目**: num_assigned_traits（Dynamic Variable）；is_assigned（Trigger）；is_mio_assigned_to_task（Trigger）

---

## number_of_unlocked_traits

> 路径: Dynamic Variables
> **作用域**: Military Industrial Organization

Number of unlocked traits of the military industrial organization.

Source: Dynamic Variables Documentation

**相关条目**: has_faction_military_unlocked（Trigger）；has_faction_research_unlocked（Trigger）；set_faction_military_unlocked（Effect）；set_faction_research_unlocked（Effect）；num_traits（Dynamic Variable）；num_max_traits（Dynamic Variable）；num_basic_traits（Dynamic Variable）；num_status_traits（Dynamic Variable）

---

## number_of_unused_trait_points

> 路径: Dynamic Variables
> **作用域**: Military Industrial Organization

Number of unused trait points of the military industrial organization

Source: Dynamic Variables Documentation

**相关条目**: num_of_career_profile_points（Dynamic Variable）；add_victory_points（Effect）；set_victory_points（Effect）；add_breakthrough_points（Effect）；has_breakthrough_points（Trigger）；career_profile_check_points（Trigger）；add_trait（Effect）

---

## research_bonus

> 路径: Dynamic Variables
> **作用域**: Military Industrial Organization

Research bonus of the military industrial organization when assigned to a research slot

Source: Dynamic Variables Documentation

**相关条目**: add_mio_research_bonus（Effect）；set_mio_research_bonus（Effect）；scientist_research_bonus_factor（Modifier）；research_sharing_per_country_bonus（Modifier）；research_sharing_per_country_bonus_factor（Modifier）；military_industrial_organization_research_bonus（Modifier）；amount_research_slots（Dynamic Variable）；original_research_slots（Dynamic Variable）

---

## size

> 路径: Dynamic Variables
> **作用域**: Military Industrial Organization

Size of the military industrial organization

Source: Dynamic Variables Documentation

**相关条目**: add_mio_size（Effect）；has_mio_size（Trigger）；has_army_size（Trigger）；has_navy_size（Trigger）；collection_size（Trigger）；max_army_group_size（Modifier）；send_volunteer_size（Modifier）；max_commander_army_size（Modifier）

---

## facility_province_id

> 路径: Dynamic Variables
> **作用域**: Special Project

The province that the project is researched in

Source: Dynamic Variables Documentation

**相关条目**: facility_state（Dynamic Variable）；has_facility_specialization（Trigger）；production_speed_facility_factor（Modifier）；state_production_speed_facility_factor（Modifier）；special_project_facility_supply_consumption_factor（Modifier）；province_controllers（Dynamic Variable）；Province（Localization Object）；province_vp（Trigger）

---

## facility_state

> 路径: Dynamic Variables
> **作用域**: Special Project

State that the project is researched in

Source: Dynamic Variables Documentation

**相关条目**: state_production_speed_facility_factor（Modifier）；facility_province_id（Dynamic Variable）；has_facility_specialization（Trigger）；production_speed_facility_factor（Modifier）；special_project_facility_supply_consumption_factor（Modifier）；operation_state（Dynamic Variable）；state_population（Dynamic Variable）；num_units_in_state（Dynamic Variable）

---

## scientist

> 路径: Dynamic Variables
> **作用域**: Special Project

The scientist that researches the project

Source: Dynamic Variables Documentation

**相关条目**: any_scientist（Trigger）；every_scientist（Effect）；add_scientist_xp（Effect）；random_scientist（Effect）；add_scientist_role（Effect）；add_scientist_level（Effect）；add_scientist_trait（Effect）；has_scientist_level（Trigger）

---

## arms_factory_level

> 路径: Dynamic Variables
> **作用域**: State

military factory level in the state

Source: Dynamic Variables Documentation

**相关条目**: manpower_per_military_factory（Dynamic Variable）；total_constructed_civilian_factory（Dynamic Variable）；total_constructed_military_factory（Dynamic Variable）；civilian_factory_use（Modifier）；local_factory_sabotage（Modifier）；factory_energy_consumption（Modifier）；military_factory_donations（Modifier）；industrial_capacity_factory（Modifier）

---

## building_level

> 路径: Dynamic Variables
> **作用域**: State

building level of a building with type, uses target as building type. example building_level@arms_factory

Source: Dynamic Variables Documentation

**相关条目**: damaged_building_level（Dynamic Variable）；non_damaged_building_level（Dynamic Variable）；Building（Localization Object）；damage_building（Effect）；remove_building（Effect）；max_fuel_building（Modifier）；set_building_level（Effect）；free_building_slots（Trigger）

---

## compliance

> 路径: Dynamic Variables
> **作用域**: State

Compares the current compliance level of a state to a value. Example: compliance > 50

Source: Dynamic Variables Documentation

**相关条目**: compliance（Trigger）；core_compliance（Dynamic Variable）；compliance_speed（Dynamic Variable）；add_compliance（Effect）；set_compliance（Effect）；compliance_gain（Modifier）

---

## compliance_speed

> 路径: Dynamic Variables
> **作用域**: State

Compares the current compliance speed of a state to a value. Example: compliance_speed > 50

Source: Dynamic Variables Documentation

**相关条目**: compliance_speed（Trigger）；compliance（Dynamic Variable）；core_compliance（Dynamic Variable）；add_compliance（Effect）；set_compliance（Effect）；compliance_gain（Modifier）

---

## controller

> 路径: Dynamic Variables
> **作用域**: State

controller of the state

Source: Dynamic Variables Documentation

**相关条目**: set_state_controller（Effect）；set_province_controller（Effect）；set_state_controller_to（Effect）；attrition_for_controller（Modifier）；local_supplies_for_controller（Modifier）；set_state_province_controller（Effect）；army_speed_factor_for_controller（Modifier）；equipment_capture_for_controller（Modifier）

---

## core_countries

> 路径: Dynamic Variables
> **作用域**: State

countries that cores the state

Source: Dynamic Variables Documentation

**相关条目**: countries（Dynamic Variable）；occupied_countries（Dynamic Variable）；game all_countries（Collection Input）；all_subject_countries（Trigger）；game all_possible_countries（Collection Input）；get_sorted_scored_countries（Effect）；get_sorted_scored_countries_temp（Effect）

---

## damaged_building_level

> 路径: Dynamic Variables
> **作用域**: State

damaged building level of a building with type, uses target as building type. example damaged_building_level@arms_factory

Source: Dynamic Variables Documentation

**相关条目**: non_damaged_building_level（Dynamic Variable）；has_damaged_buildings（Trigger）；building_level（Dynamic Variable）；Building（Localization Object）；damage_building（Effect）；remove_building（Effect）；max_fuel_building（Modifier）

---

## days_since_last_strategic_bombing

> 路径: Dynamic Variables
> **作用域**: State

Checks the days since last strategic bombing.

Source: Dynamic Variables Documentation

**相关条目**: days_since_last_strategic_bombing（Trigger）；days_since_capitulated（Dynamic Variable）；air_strategic_bomber_bombing_factor（Modifier）；has_bombing_war_support（Dynamic Variable）；air_bombing_targetting（Modifier）；weekly_bombing_war_support（Modifier）

---

## distance_to

> 路径: Dynamic Variables
> **作用域**: State

distance to another state, uses target as another state. example: 123.distance_to@124

Source: Dynamic Variables Documentation

**相关条目**: distance_to（Trigger）；naval_commando_raid_distance（Modifier）

---

## industrial_complex_level

> 路径: Dynamic Variables
> **作用域**: State

civilian factor level in the state

Source: Dynamic Variables Documentation

**相关条目**: IndustrialOrg（Localization Object）；industrial_capacity_factory（Modifier）；industrial_capacity_dockyard（Modifier）；industrial_factory_donations（Modifier）；industrial_capacity_factory_powered（Modifier）；is_military_industrial_organization（Trigger）；all_military_industrial_organization（Trigger）；any_military_industrial_organization（Trigger）

---

## infrastructure_level

> 路径: Dynamic Variables
> **作用域**: State

infrastructure level in the state

Source: Dynamic Variables Documentation

**相关条目**: total_constructed_infrastructure（Dynamic Variable）；local_resource_gain_efficiency_per_infrastructure（Modifier）；local_factory_energy_consumption_per_infrastructure（Modifier）

---

## modifier

> 路径: Dynamic Variables
> **作用域**: State

value of modifier stored in this state, uses target as modifier token, example: 123.modifier@local_manpower

Source: Dynamic Variables Documentation

**相关条目**: modifier（Dynamic Variable）；unit_modifier（Dynamic Variable）；leader_modifier（Dynamic Variable）；sum_unit_terrain_modifier（Dynamic Variable）；add_state_modifier（Effect）；has_combat_modifier（Trigger）；add_dynamic_modifier（Effect）

---

## non_damaged_building_level

> 路径: Dynamic Variables
> **作用域**: State

non damaged building level of a building with type, uses target as building type. example non_damaged_building_level@arms_factory

Source: Dynamic Variables Documentation

**相关条目**: non_damaged_building_level（Trigger）；damaged_building_level（Dynamic Variable）；has_damaged_buildings（Trigger）；non_core_manpower（Modifier）；local_non_core_manpower（Modifier）；army_non_core_attack_factor（Modifier）；army_non_core_defence_factor（Modifier）；has_non_aggression_pact_with（Trigger）

---

## owner

> 路径: Dynamic Variables
> **作用域**: State

owner of the state

Source: Dynamic Variables Documentation

**相关条目**: set_state_owner（Effect）；set_state_owner_to（Effect）；add_contested_owner（Effect）；has_contested_owner（Trigger）；is_owner_neighbor_of（Trigger）；remove_contested_owner（Effect）

---

## resistance

> 路径: Dynamic Variables
> **作用域**: State

Compares the current resistance level of a state to a value. Example: resistance > 50

Source: Dynamic Variables Documentation

**相关条目**: resistance（Trigger）；core_resistance（Dynamic Variable）；resistance_speed（Dynamic Variable）；resistance_target（Dynamic Variable）；add_resistance（Effect）；has_resistance（Trigger）；set_resistance（Effect）

---

## resistance_speed

> 路径: Dynamic Variables
> **作用域**: State

Compares the current resistance speed of a state to a value. Example: resistance_speed > 50

Source: Dynamic Variables Documentation

**相关条目**: resistance_speed（Trigger）；resistance（Dynamic Variable）；core_resistance（Dynamic Variable）；resistance_target（Dynamic Variable）；add_resistance（Effect）；has_resistance（Trigger）；set_resistance（Effect）

---

## resistance_target

> 路径: Dynamic Variables
> **作用域**: State

Compares the target resistance level of a state to a value. Example: resistance_target > 50

Source: Dynamic Variables Documentation

**相关条目**: resistance_target（Trigger）；add_resistance_target（Effect）；remove_resistance_target（Effect）；resistance_target_on_our_occupied_states（Modifier）；num_target_equipment（Dynamic Variable）；ai_strategy_decrypt_target（Dynamic Variable）；num_target_equipment_in_armies（Dynamic Variable）

---

## resource

> 路径: Dynamic Variables
> **作用域**: State

resources produced in state. example resource@steel

Source: Dynamic Variables Documentation

**相关条目**: resource（Dynamic Variable）；resource_consumed（Dynamic Variable）；resource_exported（Dynamic Variable）；resource_imported（Dynamic Variable）；resource_produced（Dynamic Variable）；global_resource_extracted（Dynamic Variable）；faction_resource_extracted（Dynamic Variable）；global_resource_extracted_total（Dynamic Variable）

---

## state_and_terrain_strategic_value

> 路径: Dynamic Variables
> **作用域**: State

Checks for state strategic value

Source: Dynamic Variables Documentation

**相关条目**: state_and_terrain_strategic_value（Trigger）；state_strategic_value（Dynamic Variable）；state_<Building>_max_level_terrain_limit（Modifier）；strategic_state_location（Effect）；num_terrain_traits（Dynamic Variable）；sum_unit_terrain_modifier（Dynamic Variable）；days_since_last_strategic_bombing（Dynamic Variable）

---

## state_population

> 路径: Dynamic Variables
> **作用域**: State

check the population in the state

Source: Dynamic Variables Documentation

**相关条目**: state_population（Trigger）；state_population_k（Dynamic Variable）；monthly_population（Modifier）；recruitable_population（Modifier）；recruitable_population_factor（Modifier）；facility_state（Dynamic Variable）；operation_state（Dynamic Variable）

---

## state_population_k

> 路径: Dynamic Variables
> **作用域**: State

check the population in the state in thousands (use to avoid variable overflows)

Source: Dynamic Variables Documentation

**相关条目**: state_population_k（Trigger）；state_population（Dynamic Variable）；monthly_population（Modifier）；recruitable_population（Modifier）；recruitable_population_factor（Modifier）；facility_state（Dynamic Variable）；operation_state（Dynamic Variable）

---

## state_strategic_value

> 路径: Dynamic Variables
> **作用域**: State

Checks for state strategic value

Source: Dynamic Variables Documentation

**相关条目**: state_strategic_value（Trigger）；state_and_terrain_strategic_value（Dynamic Variable）；strategic_state_location（Effect）；days_since_last_strategic_bombing（Dynamic Variable）；total_equipment_produced_strategic_bomber（Dynamic Variable）；strategic_bomb_visibility（Modifier）；strategic_province_location（Effect）

---

## army_attack_level

> 路径: Dynamic Variables
> **作用域**: Unit Leader

attack level of the leader

Source: Dynamic Variables Documentation

**相关条目**: army_attack_factor（Modifier）；army_core_attack_factor（Modifier）；army_armor_attack_factor（Modifier）；army_attack_speed_factor（Modifier）；army_claim_attack_factor（Modifier）；army_infantry_attack_factor（Modifier）；army_non_core_attack_factor（Modifier）；army_artillery_attack_factor（Modifier）

---

## army_defense_level

> 路径: Dynamic Variables
> **作用域**: Unit Leader

defense level of the leader

Source: Dynamic Variables Documentation

**相关条目**: army_leader_start_defense_level（Modifier）；defense_level（Dynamic Variable）；defense_skill_level（Dynamic Variable）；cryptology_defense_level（Dynamic Variable）；add_defense（Effect）；naval_defense_factor（Modifier）；defense_bonus_against（Modifier）

---

## attack_level

> 路径: Dynamic Variables
> **作用域**: Unit Leader

attack level of the leader

Source: Dynamic Variables Documentation

**相关条目**: army_attack_level（Dynamic Variable）；attack_skill_level（Dynamic Variable）；add_attack（Effect）；ground_attack（Modifier）；submarine_attack（Modifier）；air_attack_factor（Modifier）；land_night_attack（Modifier）；army_attack_factor（Modifier）

---

## attack_skill_level

> 路径: Dynamic Variables
> **作用域**: Unit Leader

Compares attack skill level of a unit leader.

Source: Dynamic Variables Documentation

**相关条目**: attack_skill_level（Trigger）；skill（Dynamic Variable）；skill_level（Dynamic Variable）；defense_skill_level（Dynamic Variable）；planning_skill_level（Dynamic Variable）；logistics_skill_level（Dynamic Variable）；add_skill_level（Effect）

---

## average_stats

> 路径: Dynamic Variables
> **作用域**: Unit Leader

average stats of unit leader

Source: Dynamic Variables Documentation

**相关条目**: average_stats（Trigger）

---

## avg_combat_status

> 路径: Dynamic Variables
> **作用域**: Unit Leader

average progress of all combats

Source: Dynamic Variables Documentation

**相关条目**: avg_defensive_combat_status（Dynamic Variable）；avg_offensive_combat_status（Dynamic Variable）；num_status_traits（Dynamic Variable）；avg_units_acclimation（Dynamic Variable）；avg_unit_planning_ratio（Dynamic Variable）；avg_unit_entrenchment_ratio（Dynamic Variable）；enemy_spy_negative_status_factor（Modifier）；num_units_in_combat（Dynamic Variable）

---

## avg_defensive_combat_status

> 路径: Dynamic Variables
> **作用域**: Unit Leader

average progress of defensive combats

Source: Dynamic Variables Documentation

**相关条目**: avg_combat_status（Dynamic Variable）；avg_offensive_combat_status（Dynamic Variable）；num_status_traits（Dynamic Variable）；avg_units_acclimation（Dynamic Variable）；avg_unit_planning_ratio（Dynamic Variable）；avg_unit_entrenchment_ratio（Dynamic Variable）；num_units_defensive_combats（Dynamic Variable）；num_units_defensive_combats_on（Dynamic Variable）

---

## avg_offensive_combat_status

> 路径: Dynamic Variables
> **作用域**: Unit Leader

average progress of offensive combats

Source: Dynamic Variables Documentation

**相关条目**: avg_combat_status（Dynamic Variable）；avg_defensive_combat_status（Dynamic Variable）；num_status_traits（Dynamic Variable）；avg_units_acclimation（Dynamic Variable）；avg_unit_planning_ratio（Dynamic Variable）；avg_unit_entrenchment_ratio（Dynamic Variable）；num_units_offensive_combats（Dynamic Variable）；num_units_offensive_combats_against（Dynamic Variable）

---

## avg_unit_entrenchment_ratio

> 路径: Dynamic Variables
> **作用域**: Unit Leader

average entrenchment ratio of all units

Source: Dynamic Variables Documentation

**相关条目**: avg_unit_planning_ratio（Dynamic Variable）；unit_ratio_ready_for_plan（Dynamic Variable）；combat_entrenchment（Modifier）；avg_combat_status（Dynamic Variable）；avg_units_acclimation（Dynamic Variable）；avg_defensive_combat_status（Dynamic Variable）；avg_offensive_combat_status（Dynamic Variable）；fuel_ratio（Dynamic Variable）

---

## avg_unit_planning_ratio

> 路径: Dynamic Variables
> **作用域**: Unit Leader

average planning ratio of all units

Source: Dynamic Variables Documentation

**相关条目**: avg_unit_entrenchment_ratio（Dynamic Variable）；unit_ratio_ready_for_plan（Dynamic Variable）；avg_combat_status（Dynamic Variable）；avg_units_acclimation（Dynamic Variable）；avg_defensive_combat_status（Dynamic Variable）；avg_offensive_combat_status（Dynamic Variable）；planning_level（Dynamic Variable）；planning_skill_level（Dynamic Variable）

---

## avg_units_acclimation

> 路径: Dynamic Variables
> **作用域**: Unit Leader

average unit acclimatization for a specific climate, acclimatization type is defined in target. example avg_units_acclimation@cold_climate

Source: Dynamic Variables Documentation

**相关条目**: avg_combat_status（Dynamic Variable）；avg_unit_planning_ratio（Dynamic Variable）；avg_defensive_combat_status（Dynamic Variable）；avg_offensive_combat_status（Dynamic Variable）；avg_unit_entrenchment_ratio（Dynamic Variable）；num_units（Dynamic Variable）；num_units_in_state（Dynamic Variable）；num_units_in_combat（Dynamic Variable）

---

## coordination_level

> 路径: Dynamic Variables
> **作用域**: Unit Leader

coordination level of the leader

Source: Dynamic Variables Documentation

**相关条目**: add_coordination（Effect）；coordination_bonus（Modifier）；naval_coordination（Modifier）；navy_leader_start_coordination_level（Modifier）

---

## defense_level

> 路径: Dynamic Variables
> **作用域**: Unit Leader

defense level of the leader

Source: Dynamic Variables Documentation

**相关条目**: army_defense_level（Dynamic Variable）；defense_skill_level（Dynamic Variable）；cryptology_defense_level（Dynamic Variable）；add_defense（Effect）；naval_defense_factor（Modifier）；defense_bonus_against（Modifier）；paratrooper_aa_defense（Modifier）

---

## defense_skill_level

> 路径: Dynamic Variables
> **作用域**: Unit Leader

Compares defense skill level of a unit leader.

Source: Dynamic Variables Documentation

**相关条目**: defense_skill_level（Trigger）；skill（Dynamic Variable）；skill_level（Dynamic Variable）；attack_skill_level（Dynamic Variable）；planning_skill_level（Dynamic Variable）；logistics_skill_level（Dynamic Variable）；defense_level（Dynamic Variable）；army_defense_level（Dynamic Variable）

---

## has_orders_group

> 路径: Dynamic Variables
> **作用域**: Unit Leader

1 if leader has orders group, zero otherwise

Source: Dynamic Variables Documentation

**相关条目**: num_orders_groups（Dynamic Variable）；current_party_ideology_group（Dynamic Variable）；has_ideology_group（Trigger）；max_army_group_size（Modifier）；is_leading_army_group（Trigger）；is_in_tech_sharing_group（Trigger）；add_to_tech_sharing_group（Effect）；is_leading_volunteer_group（Trigger）

---

## intel_yield_factor_on_capture

> 路径: Dynamic Variables
> **作用域**: Unit Leader

Rate at which intel is extracted from this operative by an enemy country.

Source: Dynamic Variables Documentation

**相关条目**: own_capture_chance_factor（Dynamic Variable）；capture_by（Effect）；capture_operative（Effect）；equipment_capture（Modifier）；equipment_capture_factor（Modifier）；equipment_capture_for_controller（Modifier）；operative_death_on_capture_chance（Modifier）；own_operative_capture_chance_factor（Modifier）

---

## leader_modifier

> 路径: Dynamic Variables
> **作用域**: Unit Leader

value of a modifier stored in leader modifier, modifier token is defined in target. example leader_modifier@navy_max_range

Source: Dynamic Variables Documentation

**相关条目**: modifier（Dynamic Variable）；unit_modifier（Dynamic Variable）；sum_unit_terrain_modifier（Dynamic Variable）；country_leader（Dynamic Variable）；faction_leader（Dynamic Variable）；add_state_modifier（Effect）

---

## logistics_level

> 路径: Dynamic Variables
> **作用域**: Unit Leader

logistics level of the leader

Source: Dynamic Variables Documentation

**相关条目**: logistics_skill_level（Dynamic Variable）；add_logistics（Effect）；army_leader_start_logistics_level（Modifier）

---

## logistics_skill_level

> 路径: Dynamic Variables
> **作用域**: Unit Leader

Compares logistics skill level of a unit leader.

Source: Dynamic Variables Documentation

**相关条目**: logistics_skill_level（Trigger）；logistics_level（Dynamic Variable）；add_logistics（Effect）；army_leader_start_logistics_level（Modifier）；skill（Dynamic Variable）；skill_level（Dynamic Variable）；attack_skill_level（Dynamic Variable）；defense_skill_level（Dynamic Variable）

---

## maneuvering_level

> 路径: Dynamic Variables
> **作用域**: Unit Leader

maneuvering level of the leader

Source: Dynamic Variables Documentation

**相关条目**: navy_leader_start_maneuvering_level（Modifier）

---

## num_armored

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units with armored dominant type

Source: Dynamic Variables Documentation

**相关条目**: modifier_army_sub_unit_armored_car_speed_factor（Modifier）；modifier_army_sub_unit_armored_car_attack_factor（Modifier）；modifier_army_sub_unit_armored_car_defence_factor（Modifier）；modifier_army_sub_unit_armored_car_max_org_factor（Modifier）；modifier_army_sub_unit_armored_car_recon_speed_factor（Modifier）；modifier_army_sub_unit_armored_car_recon_attack_factor（Modifier）；modifier_army_sub_unit_armored_car_recon_defence_factor（Modifier）；modifier_army_sub_unit_armored_car_recon_max_org_factor（Modifier）

---

## num_artillery

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units with artillery dominant type

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_artillery（Dynamic Variable）；has_artillery_ratio（Trigger）；army_artillery_attack_factor（Modifier）；army_artillery_defence_factor（Modifier）；license_artillery_eq_cost_factor（Modifier）；license_artillery_eq_production_speed_factor（Modifier）；license_artillery_eq_tech_difference_speed_factor（Modifier）；modifier_army_sub_unit_category_rocket_artillery_attack_factor（Modifier）

---

## num_assigned_traits

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of assigned traits the leader has

Source: Dynamic Variables Documentation

**相关条目**: number_of_currently_assigned_tasks（Dynamic Variable）；is_assigned（Trigger）；is_mio_assigned_to_task（Trigger）；num_traits（Dynamic Variable）；num_max_traits（Dynamic Variable）；num_basic_traits（Dynamic Variable）；num_status_traits（Dynamic Variable）；num_terrain_traits（Dynamic Variable）

---

## num_basic_traits

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of basic traits a leader has

Source: Dynamic Variables Documentation

**相关条目**: num_traits（Dynamic Variable）；num_max_traits（Dynamic Variable）；num_status_traits（Dynamic Variable）；num_terrain_traits（Dynamic Variable）；num_assigned_traits（Dynamic Variable）；num_personality_traits（Dynamic Variable）；number_of_unlocked_traits（Dynamic Variable）；swap_ruler_traits（Effect）

---

## num_battalions

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of battalions

Source: Dynamic Variables Documentation

**相关条目**: num_battalions（Dynamic Variable）；num_battalions_with_type（Dynamic Variable）；num_battalions_in_states（Trigger）

---

## num_battalions_with_type

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of battalions with sub unit type, sub unit type is defined in target. example: num_battalions_with_type@light_armor

Source: Dynamic Variables Documentation

**相关条目**: num_battalions_with_type（Dynamic Variable）；num_ships_with_type（Dynamic Variable）；num_units_with_type（Dynamic Variable）；num_armies_with_type（Dynamic Variable）；num_deployed_planes_with_type（Dynamic Variable）；num_battalions（Dynamic Variable）

---

## num_battle_plans

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of battle plans of unit leader

Source: Dynamic Variables Documentation

**相关条目**: ships_at_battle_start（Modifier）

---

## num_cavalry

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units with cavalry dominant type

Source: Dynamic Variables Documentation

**相关条目**: has_cavalry_ratio（Trigger）；cavalry_attack_factor（Modifier）；cavalry_defence_factor（Modifier）；modifier_army_sub_unit_cavalry_speed_factor（Modifier）；modifier_army_sub_unit_cavalry_attack_factor（Modifier）；modifier_army_sub_unit_cavalry_defence_factor（Modifier）

---

## num_equipment

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of equipment in army of a leader, equipment type token is defined in target. example num_equipment@infantry_equipment

Source: Dynamic Variables Documentation

**相关条目**: num_equipment（Dynamic Variable）；num_target_equipment（Dynamic Variable）；num_equipment_in_armies（Dynamic Variable）；num_equipment_in_armies_k（Dynamic Variable）；total_equipment_produced_（Dynamic Variable）；total_equipment_produced_cas（Dynamic Variable）；num_target_equipment_in_armies（Dynamic Variable）；total_equipment_produced_armor（Dynamic Variable）

---

## num_infantry

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units with infantry dominant type

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_infantry（Dynamic Variable）；army_infantry_attack_factor（Modifier）；army_infantry_defence_factor（Modifier）；license_infantry_purchase_cost（Modifier）；license_infantry_eq_cost_factor（Modifier）；license_infantry_eq_production_speed_factor（Modifier）；modifier_army_sub_unit_infantry_speed_factor（Modifier）；modifier_army_sub_unit_infantry_attack_factor（Modifier）

---

## num_max_traits

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of maximum assignable traits a leader can have

Source: Dynamic Variables Documentation

**相关条目**: num_traits（Dynamic Variable）；num_basic_traits（Dynamic Variable）；num_status_traits（Dynamic Variable）；num_terrain_traits（Dynamic Variable）；num_assigned_traits（Dynamic Variable）；num_personality_traits（Dynamic Variable）；number_of_unlocked_traits（Dynamic Variable）；swap_ruler_traits（Effect）

---

## num_mechanized

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units with mechanized dominant type

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_mechanized（Dynamic Variable）；mechanized_attack_factor（Modifier）；mechanized_defence_factor（Modifier）

---

## num_motorized

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units with motorized dominant type

Source: Dynamic Variables Documentation

**相关条目**: total_equipment_produced_motorized（Dynamic Variable）；motorized_attack_factor（Modifier）；motorized_defence_factor（Modifier）

---

## num_personality_traits

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of personality traits a leader has

Source: Dynamic Variables Documentation

**相关条目**: num_traits（Dynamic Variable）；num_max_traits（Dynamic Variable）；num_basic_traits（Dynamic Variable）；num_status_traits（Dynamic Variable）；num_terrain_traits（Dynamic Variable）；num_assigned_traits（Dynamic Variable）；number_of_unlocked_traits（Dynamic Variable）；swap_ruler_traits（Effect）

---

## num_rocket

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units with rocket dominant type

Source: Dynamic Variables Documentation

**相关条目**: total_constructed_rocket_site（Dynamic Variable）；total_equipment_produced_rocket（Dynamic Variable）；rocket_attack_factor（Modifier）；modifier_army_sub_unit_category_rocket_artillery_attack_factor（Modifier）

---

## num_ships

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of ships controlled by leader

Source: Dynamic Variables Documentation

**相关条目**: num_ships（Dynamic Variable）；num_ships_with_type（Dynamic Variable）；destroy_ships（Effect）；ships_in_area（Trigger）；ships_in_state_ports（Trigger）；ships_at_battle_start（Modifier）

---

## num_ships_with_type

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of ships controlled by leader, ship type is defined in target. example num_ships_with_type@carrier

Source: Dynamic Variables Documentation

**相关条目**: num_ships_with_type（Dynamic Variable）；num_units_with_type（Dynamic Variable）；num_armies_with_type（Dynamic Variable）；num_battalions_with_type（Dynamic Variable）；num_deployed_planes_with_type（Dynamic Variable）；num_ships（Dynamic Variable）

---

## num_special

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units with special dominant type

Source: Dynamic Variables Documentation

**相关条目**: SpecialProject（Localization Object）；special_forces_cap（Modifier）；special_forces_min（Modifier）；special_forces_cap_flat（Modifier）；complete_special_project（Effect）；is_special_project_completed（Trigger）；special_forces_attack_factor（Modifier）；special_project_speed_factor（Modifier）

---

## num_status_traits

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of status traits a leader has

Source: Dynamic Variables Documentation

**相关条目**: avg_combat_status（Dynamic Variable）；avg_defensive_combat_status（Dynamic Variable）；avg_offensive_combat_status（Dynamic Variable）；enemy_spy_negative_status_factor（Modifier）；num_traits（Dynamic Variable）；num_max_traits（Dynamic Variable）；num_basic_traits（Dynamic Variable）；num_terrain_traits（Dynamic Variable）

---

## num_target_equipment

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of equipment required in army of a leader, equipment type token is defined in target. example num_target_equipment@infantry_equipment

Source: Dynamic Variables Documentation

**相关条目**: num_target_equipment_in_armies（Dynamic Variable）；num_target_equipment_in_armies_k（Dynamic Variable）；resistance_target（Dynamic Variable）；ai_strategy_decrypt_target（Dynamic Variable）；civilwar_target（Trigger）；has_event_target（Trigger）；is_target_of_coup（Trigger）

---

## num_terrain_traits

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of terrain traits a leader has

Source: Dynamic Variables Documentation

**相关条目**: num_traits（Dynamic Variable）；num_max_traits（Dynamic Variable）；num_basic_traits（Dynamic Variable）；num_status_traits（Dynamic Variable）；num_assigned_traits（Dynamic Variable）；num_personality_traits（Dynamic Variable）；number_of_unlocked_traits（Dynamic Variable）；sum_unit_terrain_modifier（Dynamic Variable）

---

## num_traits

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of traits a leader has

Source: Dynamic Variables Documentation

**相关条目**: num_max_traits（Dynamic Variable）；num_basic_traits（Dynamic Variable）；num_status_traits（Dynamic Variable）；num_terrain_traits（Dynamic Variable）；num_assigned_traits（Dynamic Variable）；num_personality_traits（Dynamic Variable）；number_of_unlocked_traits（Dynamic Variable）；swap_ruler_traits（Effect）

---

## num_units

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units controlled by leader

Source: Dynamic Variables Documentation

**相关条目**: num_units（Trigger）；num_units_in_state（Dynamic Variable）；num_units_in_combat（Dynamic Variable）；num_units_with_type（Dynamic Variable）；num_units_on_climate（Dynamic Variable）；avg_units_acclimation（Dynamic Variable）；num_units_crossing_river（Dynamic Variable）；num_units_defensive_combats（Dynamic Variable）

---

## num_units_crossing_river

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units currently passing through a river

Source: Dynamic Variables Documentation

**相关条目**: river_crossing_factor（Modifier）；river_crossing_factor_against（Modifier）；num_units（Dynamic Variable）；num_units_in_state（Dynamic Variable）；num_units_in_combat（Dynamic Variable）；num_units_with_type（Dynamic Variable）；num_units_on_climate（Dynamic Variable）；avg_units_acclimation（Dynamic Variable）

---

## num_units_defensive_combats

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units in defensive combats

Source: Dynamic Variables Documentation

**相关条目**: num_units_defensive_combats_on（Dynamic Variable）；num_units_offensive_combats（Dynamic Variable）；num_units_offensive_combats_against（Dynamic Variable）；avg_defensive_combat_status（Dynamic Variable）；has_defensive_war（Trigger）；has_defensive_war_with（Trigger）；defensive_war_stability_factor（Modifier）；num_units（Dynamic Variable）

---

## num_units_defensive_combats_on

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units that are defensively fighting on a terrain, terrain type is defined as target. example: num_units_defensive_combats_on@plains

Source: Dynamic Variables Documentation

**相关条目**: num_units_defensive_combats（Dynamic Variable）；num_units_offensive_combats（Dynamic Variable）；num_units_offensive_combats_against（Dynamic Variable）；avg_defensive_combat_status（Dynamic Variable）；has_defensive_war（Trigger）；has_defensive_war_with（Trigger）；defensive_war_stability_factor（Modifier）；num_units（Dynamic Variable）

---

## num_units_in_combat

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units current fighting

Source: Dynamic Variables Documentation

**相关条目**: avg_combat_status（Dynamic Variable）；avg_defensive_combat_status（Dynamic Variable）；avg_offensive_combat_status（Dynamic Variable）；num_units（Dynamic Variable）；num_units_in_state（Dynamic Variable）；num_units_with_type（Dynamic Variable）；num_units_on_climate（Dynamic Variable）；avg_units_acclimation（Dynamic Variable）

---

## num_units_in_state

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units controlled by leader in state, state is in target. example num_units_in_state@123

Source: Dynamic Variables Documentation

**相关条目**: num_units（Dynamic Variable）；num_units_in_combat（Dynamic Variable）；num_units_with_type（Dynamic Variable）；num_units_on_climate（Dynamic Variable）；avg_units_acclimation（Dynamic Variable）；num_units_crossing_river（Dynamic Variable）；num_units_defensive_combats（Dynamic Variable）；num_units_offensive_combats（Dynamic Variable）

---

## num_units_offensive_combats

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units in offensive combats

Source: Dynamic Variables Documentation

**相关条目**: num_units_offensive_combats_against（Dynamic Variable）；num_units_defensive_combats（Dynamic Variable）；num_units_defensive_combats_on（Dynamic Variable）；avg_offensive_combat_status（Dynamic Variable）；has_offensive_war（Trigger）；has_offensive_war_with（Trigger）；offensive_war_stability_factor（Modifier）；has_offensive_war_without_friend（Trigger）

---

## num_units_offensive_combats_against

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units that are offensively fighting against a terrain, terrain type is defined as target. example: num_units_offensive_combats_against@plains

Source: Dynamic Variables Documentation

**相关条目**: num_units_offensive_combats（Dynamic Variable）；num_units_defensive_combats（Dynamic Variable）；num_units_defensive_combats_on（Dynamic Variable）；avg_offensive_combat_status（Dynamic Variable）；has_offensive_war（Trigger）；has_offensive_war_with（Trigger）；offensive_war_stability_factor（Modifier）；has_offensive_war_without_friend（Trigger）

---

## num_units_on_climate

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units that are on an acclimatization required location, acclimatization type is defined in target. example num_units_on_climate@hot_climate

Source: Dynamic Variables Documentation

**相关条目**: acclimatization_hot_climate_gain_factor（Modifier）；acclimatization_cold_climate_gain_factor（Modifier）；num_units（Dynamic Variable）；num_units_in_state（Dynamic Variable）；num_units_in_combat（Dynamic Variable）；num_units_with_type（Dynamic Variable）；avg_units_acclimation（Dynamic Variable）；num_units_crossing_river（Dynamic Variable）

---

## num_units_with_type

> 路径: Dynamic Variables
> **作用域**: Unit Leader

number of units with dominant type controlled by leader, dominant type is defined in target. example: num_units_with_type@light_armor

Source: Dynamic Variables Documentation

**相关条目**: num_ships_with_type（Dynamic Variable）；num_armies_with_type（Dynamic Variable）；num_battalions_with_type（Dynamic Variable）；num_deployed_planes_with_type（Dynamic Variable）；operation_type（Dynamic Variable）；num_units（Dynamic Variable）

---

## operation_country

> 路径: Dynamic Variables
> **作用域**: Unit Leader

the country location the operative is assigned. 0 if it is not assigned to a country

Source: Dynamic Variables Documentation

**相关条目**: operation_type（Dynamic Variable）；operation_state（Dynamic Variable）；Operation（Localization Object）；operation_cost（Modifier）；is_operation_type（Trigger）；operation_outcome（Modifier）；add_operation_token（Effect）；has_operation_token（Trigger）

---

## operation_state

> 路径: Dynamic Variables
> **作用域**: Unit Leader

the state location the operative is assigned. 0 if it is not assigned to a state

Source: Dynamic Variables Documentation

**相关条目**: operation_type（Dynamic Variable）；operation_country（Dynamic Variable）；Operation（Localization Object）；operation_cost（Modifier）；is_operation_type（Trigger）；operation_outcome（Modifier）；add_operation_token（Effect）；has_operation_token（Trigger）

---

## operation_type

> 路径: Dynamic Variables
> **作用域**: Unit Leader

returns the operation token the operative is assigned

Source: Dynamic Variables Documentation

**相关条目**: is_operation_type（Trigger）；num_ships_with_type（Dynamic Variable）；num_units_with_type（Dynamic Variable）；num_armies_with_type（Dynamic Variable）；num_battalions_with_type（Dynamic Variable）；num_deployed_planes_with_type（Dynamic Variable）

---

## operative_captor

> 路径: Dynamic Variables
> **作用域**: Unit Leader

returns the country tag that captured the operative

Source: Dynamic Variables Documentation

**相关条目**: num_operative_slots（Dynamic Variable）；num_free_operative_slots（Dynamic Variable）；is_operative（Trigger）；free_operative（Effect）；kill_operative（Effect）；operative_slot（Modifier）；turn_operative（Effect）；every_operative（Effect）

---

## own_capture_chance_factor

> 路径: Dynamic Variables
> **作用域**: Unit Leader

The chance this operative has to be captured, taking into account the country it is operating for and the country it is operating against.

Source: Dynamic Variables Documentation

**相关条目**: own_operative_capture_chance_factor（Modifier）；own_operative_detection_chance（Modifier）；operative_death_on_capture_chance（Modifier）；enemy_operative_capture_chance_factor（Modifier）；own_operative_detection_chance_factor（Modifier）；own_harmed_time_factor（Dynamic Variable）；intel_yield_factor_on_capture（Dynamic Variable）；own_forced_into_hiding_time_factor（Dynamic Variable）

---

## own_forced_into_hiding_time_factor

> 路径: Dynamic Variables
> **作用域**: Unit Leader

The time factor applied to the status "forced into hiding". Takes into account the country it is operating for and the country it is operating against.

Source: Dynamic Variables Documentation

**相关条目**: own_operative_forced_into_hiding_time_factor（Modifier）；enemy_operative_forced_into_hiding_time_factor（Modifier）；force_operative_leader_into_hiding（Effect）；own_harmed_time_factor（Dynamic Variable）；own_operative_harmed_time_factor（Modifier）；forced_surrender_limit（Modifier）；pc_is_forced_government（Trigger）；pc_is_forced_government_by（Trigger）

---

## own_harmed_time_factor

> 路径: Dynamic Variables
> **作用域**: Unit Leader

The time factor applied to the status "harmed". Takes int accountthe country it is operating for and the country it is operating against.

Source: Dynamic Variables Documentation

**相关条目**: own_operative_harmed_time_factor（Modifier）；enemy_operative_harmed_time_factor（Modifier）；own_forced_into_hiding_time_factor（Dynamic Variable）；own_operative_forced_into_hiding_time_factor（Modifier）；own_capture_chance_factor（Dynamic Variable）；own_operative_detection_chance（Modifier）；has_carrier_airwings_in_own_combat（Trigger）；own_exiled_divisions_attack_factor（Modifier）

---

## planning_level

> 路径: Dynamic Variables
> **作用域**: Unit Leader

planning level of the leader

Source: Dynamic Variables Documentation

**相关条目**: planning_skill_level（Dynamic Variable）；avg_unit_planning_ratio（Dynamic Variable）；add_planning（Effect）；max_planning（Modifier）；min_planning（Trigger）；boost_planning（Effect）；planning_speed（Modifier）；has_max_planning（Trigger）

---

## planning_skill_level

> 路径: Dynamic Variables
> **作用域**: Unit Leader

Compares planning skill level of a unit leader.

Source: Dynamic Variables Documentation

**相关条目**: planning_skill_level（Trigger）；skill（Dynamic Variable）；skill_level（Dynamic Variable）；planning_level（Dynamic Variable）；attack_skill_level（Dynamic Variable）；defense_skill_level（Dynamic Variable）；logistics_skill_level（Dynamic Variable）；avg_unit_planning_ratio（Dynamic Variable）

---

## skill

> 路径: Dynamic Variables
> **作用域**: Unit Leader

compare leader skill levels

Source: Dynamic Variables Documentation

**相关条目**: skill（Trigger）；skill_level（Dynamic Variable）；attack_skill_level（Dynamic Variable）；defense_skill_level（Dynamic Variable）；planning_skill_level（Dynamic Variable）；logistics_skill_level（Dynamic Variable）；add_skill_level（Effect）；skill_advantage（Trigger）

---

## skill_level

> 路径: Dynamic Variables
> **作用域**: Unit Leader

skill level of the leader

Source: Dynamic Variables Documentation

**相关条目**: skill（Dynamic Variable）；attack_skill_level（Dynamic Variable）；defense_skill_level（Dynamic Variable）；planning_skill_level（Dynamic Variable）；logistics_skill_level（Dynamic Variable）；add_skill_level（Effect）；skill_advantage（Trigger）

---

## sum_unit_terrain_modifier

> 路径: Dynamic Variables
> **作用域**: Unit Leader

sum of terrain modifiers of each army's location, terrain type is defined in target. example: sum_unit_terrain_modifier@sickness_chance

Source: Dynamic Variables Documentation

**相关条目**: unit_modifier（Dynamic Variable）；modifier_army_sub_unit_marine_speed_factor（Modifier）；modifier_army_sub_unit_camelry_speed_factor（Modifier）；modifier_army_sub_unit_cavalry_speed_factor（Modifier）；modifier_army_sub_unit_marine_attack_factor（Modifier）；modifier_army_sub_unit_militia_speed_factor（Modifier）；modifier_army_sub_unit_camelry_attack_factor（Modifier）；modifier_army_sub_unit_cavalry_attack_factor（Modifier）

---

## unit_modifier

> 路径: Dynamic Variables
> **作用域**: Unit Leader

value of a modifier stored in unit modifier, modifier token is defined in target. example unit_modifier@army_attack_factor

Source: Dynamic Variables Documentation

**相关条目**: sum_unit_terrain_modifier（Dynamic Variable）；modifier_army_sub_unit_marine_speed_factor（Modifier）；modifier_army_sub_unit_camelry_speed_factor（Modifier）；modifier_army_sub_unit_cavalry_speed_factor（Modifier）；modifier_army_sub_unit_marine_attack_factor（Modifier）；modifier_army_sub_unit_militia_speed_factor（Modifier）；modifier_army_sub_unit_camelry_attack_factor（Modifier）；modifier_army_sub_unit_cavalry_attack_factor（Modifier）

---

## unit_ratio_ready_for_plan

> 路径: Dynamic Variables
> **作用域**: Unit Leader

ratio of units that are ready for plan

Source: Dynamic Variables Documentation

**相关条目**: avg_unit_planning_ratio（Dynamic Variable）；avg_unit_entrenchment_ratio（Dynamic Variable）；air_invasion_plan_cap（Modifier）；naval_invasion_plan_cap（Modifier）；fuel_ratio（Dynamic Variable）；energy_ratio（Dynamic Variable）；autonomy_ratio（Dynamic Variable）；enemies_strength_ratio（Dynamic Variable）

---
