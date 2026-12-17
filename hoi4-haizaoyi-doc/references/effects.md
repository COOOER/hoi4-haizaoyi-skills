# HOI4 效果 Effect 速查（含代码示例，553 条）

> 来源: https://hoi4doc.dev/  （官方脚本语法库，英文原文描述 + 代码示例）
> 用法: 关键字搜索 `grep -n "关键字" 本文件`；条目含**作用域 / 目标 / 代码示例 / 相关条目**。
> 中文含义速查另见技能内同主题简表（如 effects-list.md、modifiers-list-full.md、triggers-list.md）。

---

## activate_advisor

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Place an advisor in their respective role slot

Example:

```pdx
activate_advisor = GER_character_token_air_chief
```

Source: Effects Documentation

**相关条目**: activate_mission（Effect）；activate_decision（Effect）；activate_shine_on_focus（Effect）；activate_mission_tooltip（Effect）；activate_targeted_decision（Effect）；ai_strategy_activate_crypto（Dynamic Variable）；add_advisor_role（Effect）；deactivate_advisor（Effect）

---

## activate_decision

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Activates specified decision for scope country

```pdx
activate_decision = my_decision
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: activate_targeted_decision（Effect）；activate_advisor（Effect）；activate_mission（Effect）；activate_shine_on_focus（Effect）；activate_mission_tooltip（Effect）；ai_strategy_activate_crypto（Dynamic Variable）；remove_decision（Effect）；unlock_decision_tooltip（Effect）

---

## activate_mission

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Activates mission, ignoring its normal trigger conditions. Cannot activate a mission that is already active.

Example:

```pdx
activate_mission = some_mission_here
```

Source: Effects Documentation

**相关条目**: activate_mission_tooltip（Effect）；activate_advisor（Effect）；activate_decision（Effect）；activate_shine_on_focus（Effect）；activate_targeted_decision（Effect）；ai_strategy_activate_crypto（Dynamic Variable）；remove_mission（Effect）；add_days_mission_timeout（Effect）

---

## activate_mission_tooltip

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

shows mission will activate and name. Activation needs to be handled manually, effect is just an easier way to display name of mission.

Example:

```pdx
unlock_mission_tooltip = some_mission_here
```

Source: Effects Documentation

**相关条目**: activate_mission（Effect）；activate_advisor（Effect）；activate_decision（Effect）；activate_shine_on_focus（Effect）；activate_targeted_decision（Effect）；ai_strategy_activate_crypto（Dynamic Variable）；remove_mission（Effect）；add_days_mission_timeout（Effect）

---

## activate_shine_on_focus

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: any

Activates the shine effect on the focus with the given id. Focuses that are completed cannot have an activated shine effect.

Note that tooltips are only shown in debug mode.

### Example:

```pdx
activate_shine_on_focus = GER_prioritize_economic_growth
```

Source: Effects Documentation

**相关条目**: deactivate_shine_on_focus（Effect）；has_shine_effect_on_focus（Trigger）；activate_advisor（Effect）；activate_mission（Effect）；activate_decision（Effect）；activate_mission_tooltip（Effect）；activate_targeted_decision（Effect）；ai_strategy_activate_crypto（Dynamic Variable）

---

## activate_targeted_decision

> 路径: Effects
> **支持作用域**: StateCountry
> **支持目标**: none

Activates targeted decisions or mission, ignoring its normal trigger conditions, cooldown and fire only once. Cannot activate if active in interface.

Example:

```pdx
activate_targeted_decision = { target = TAG/STATE decision = decision_id_here
```

Source: Effects Documentation

**相关条目**: remove_targeted_decision（Effect）；activate_decision（Effect）；targeted_legitimacy_daily（Modifier）；activate_advisor（Effect）；activate_mission（Effect）；activate_shine_on_focus（Effect）；activate_mission_tooltip（Effect）；ai_strategy_activate_crypto（Dynamic Variable）

---

## add_ace

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

adds an air ace

```pdx
add_ace = {
    name = "Amelia"
    surname = "Earhart"
    callsign = "Revenant"
    type = fighter_genius
    is_female = yes
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: Ace（Localization Object）；air_ace_bonuses_factor（Modifier）；ace_effectiveness_factor（Modifier）；air_ace_generation_chance_factor（Modifier）

---

## add_advisor_role

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

add advisor role to character

May directly activate (aka hire) using activate = yes

Example:

```pdx
add_advisor_role = {
	character = "GER_Character_Token" # optional if inside character scope
	advisor = {
		slot = air_chief
		cost = 50
		idea_token = GER_character_token_air_chief
		traits = {
			air_chief_ground_support_2
		}
		allowed = {...}
	}
	activate = yes
}
```

Source: Effects Documentation

**相关条目**: remove_advisor_role（Effect）；set_can_be_fired_in_advisor_role（Effect）；has_advisor_role（Trigger）；add_scientist_role（Effect）；remove_scientist_role（Effect）；add_field_marshal_role（Effect）；add_country_leader_role（Effect）；remove_unit_leader_role（Effect）

---

## add_ai_strategy

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Adds strategy entry to country AI

```pdx
add_ai_strategy = {
    type = alliance
    id = GER
    value = 200
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: ai_strategy_ignore（Dynamic Variable）；ai_strategy_invade（Dynamic Variable）；ai_strategy_conquer（Dynamic Variable）；ai_strategy_contain（Dynamic Variable）；ai_strategy_protect（Dynamic Variable）；ai_strategy_support（Dynamic Variable）；ai_strategy_alliance（Dynamic Variable）；ai_strategy_befriend（Dynamic Variable）

---

## add_attack

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Adds attack skill to a character

Example:

```pdx
add_attack = 1
```

Source: Effects Documentation

**相关条目**: attack_level（Dynamic Variable）；ground_attack（Modifier）；submarine_attack（Modifier）；air_attack_factor（Modifier）；army_attack_level（Dynamic Variable）；land_night_attack（Modifier）；army_attack_factor（Modifier）；attack_skill_level（Trigger）

---

## add_autonomy_ratio

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds % freedom score to the autonomy.

Example:

```pdx
add_autonomy_ratio={
	value=0.005
	localization="LOC_KEY"
}
```

Source: Effects Documentation

**相关条目**: autonomy_ratio（Dynamic Variable）；compare_autonomy_progress_ratio（Trigger）；set_autonomy（Effect）；release_autonomy（Effect）；add_autonomy_score（Effect）；set_fuel_ratio（Effect）；add_project_progress_ratio（Effect）

---

## add_autonomy_score

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds exact freedom score to the autonomy.

Example:

```pdx
add_autonomy_score={
	value=50
	localization="LOC_KEY"
}
```

Source: Effects Documentation

**相关条目**: add_faction_influence_score（Effect）；set_autonomy（Effect）；release_autonomy（Effect）；add_autonomy_ratio（Effect）；any_war_score（Trigger）；pc_total_score（Trigger）

---

## add_breakthrough_points

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Add breakthrough points to one specialization or all for a country scope.

ex:

```pdx
add_breakthrough_points = {
	specialization = <sp_specialization_id>
	value = 3
}
```

```pdx
add_breakthrough_points = {
	specialization = all
	value = -1
}
```

Source: Effects Documentation

**相关条目**: has_breakthrough_points（Trigger）；add_victory_points（Effect）；set_victory_points（Effect）；add_breakthrough_progress（Effect）；career_profile_check_points（Trigger）；num_of_career_profile_points（Trigger）；number_of_unused_trait_points（Dynamic Variable）

---

## add_breakthrough_progress

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Add breakthrough progress to one specialization or all for a country scope.

The value can either be an absolute value or a script constant.

#### Example

Adding 3 breakthrough points to land specialization:

```pdx
add_breakthrough_progress = {
	specialization = specialization_land
	value = 3
}
```

Adding -1 breakthrough points to all specializations:

```pdx
add_breakthrough_progress = {
	specialization = all
	value = -1
}
```

Adding the value of the script constant `sp_breakthrough_progress.medium` to all specializations:

```pdx
add_breakthrough_progress = {
	specialization = all
	value = sp_breakthrough_progress.medium
}
```

Source: Effects Documentation

**相关条目**: add_breakthrough_points（Effect）；add_project_progress_ratio（Effect）；raid_reduce_project_progress_ratio（Effect）；breakthrough_factor（Modifier）；has_breakthrough_points（Trigger）；breakthrough_bonus_against（Modifier）；scientist_breakthrough_bonus_factor（Modifier）；army_breakthrough_against_major_factor（Modifier）

---

## add_building_construction

> 路径: Effects
> **支持作用域**: State
> **支持目标**: none

Starts building construction for amount of levels in specified state or province

```pdx
add_building_construction = {
    type = arms_factory
    level = 5
    instant_build = yes
}
add_building_construction = {
    type = bunker
    level = 10
    instant_build = yes
    province = {
        all_provinces = yes
        limit_to_border = yes
        limit_to_victory_point > 1
    }
}
add_building_construction = {
    type = bunker
    level = 1
    instant_build = yes
    province = 2999
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: cic_construction_boost（Modifier）；cic_construction_boost_factor（Modifier）；damage_building（Effect）；remove_building（Effect）；set_building_level（Effect）；add_offsite_building（Effect）；modify_building_resources（Effect）；add_extra_state_shared_building_slots（Effect）

---

## add_cic

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Add founds to the CIC bank of the country in scope.

Value can be negative to substract funds.

If the new total funds is negative, it will be set to 0.

ex:

```pdx
var:my_country_var = {
	add_cic = 200
	add_cic = -100
}
```

Source: Effects Documentation

**相关条目**: cic_to_target_factor（Modifier）；cic_construction_boost（Modifier）；cic_to_overlord_factor（Modifier）；cic_construction_boost_factor（Modifier）

---

## add_civil_war_target

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Adds a country as a civil war target (added to both sides)

Example:

```pdx
add_civil_war_target = TAG
```

Source: Effects Documentation

**相关条目**: remove_civil_war_target（Effect）；start_civil_war（Effect）；has_civil_war（Trigger）；civil_war_involvement_tension（Modifier）；save_event_target_as（Effect）；add_resistance_target（Effect）；remove_resistance_target（Effect）；clear_global_event_target（Effect）

---

## add_claim_by

> 路径: Effects
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Add state claim by country.

```pdx
add_claim_by = SOV
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_state_claim（Effect）；remove_claim_by（Effect）；remove_state_claim（Effect）；any_claim（Trigger）；ai_strategy_ignore_claim（Dynamic Variable）；army_claim_attack_factor（Modifier）；army_claim_defence_factor（Modifier）

---

## add_collaboration

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Adds the collaboration in a target country with our currently scoped country

```pdx
GER = {
	add_collaboration = {
		target = POL
		value = 0.3
	}
}
```

Source: Effects Documentation

**相关条目**: set_collaboration（Effect）；has_collaboration（Trigger）

---

## add_command_power

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

add command power to country

```pdx
add_command_power = 100
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: command_power（Trigger）；max_command_power（Modifier）；command_power_gain（Modifier）；command_power_daily（Trigger）；max_command_power_mult（Modifier）；command_power_gain_mult（Modifier）

---

## add_compliance

> 路径: Effects
> **支持作用域**: State
> **支持目标**: any

add compliance to a state. Example: add_compliance = 30

Source: Effects Documentation

**相关条目**: set_compliance（Effect）；add_state_resistance_compliance_modifier（Effect）；remove_state_resistance_compliance_modifier（Effect）；compliance（Trigger）；compliance_gain（Modifier）；core_compliance（Trigger）

---

## add_contested_owner

> 路径: Effects
> **支持作用域**: StateCountry
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Adds a contested owner to a state.

The effect can be used either from a country or a state scope and accepts the other as parameter.

The effect is localized with a localization environment containing `Country` and `State`.

### Example

The following example has the same end result and localization.

```pdx
42 = {
	add_contested_owner = GER
}
```

```pdx
GER = {
	add_contested_owner = 42
}
```

Standard scope accessors can also be used:

### Assuming current scope is a state and FROM is a country scope

```pdx
add_contested_owner = FROM
```

Source: Effects Documentation

**相关条目**: remove_contested_owner（Effect）；has_contested_owner（Trigger）；set_state_owner（Effect）；set_state_owner_to（Effect）；owner（Dynamic Variable）；is_owner_neighbor_of（Trigger）

---

## add_coordination

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Adds maneuver skill to a unit leader

Example:

```pdx
add_coordination = 1
```

Source: Effects Documentation

**相关条目**: coordination_bonus（Modifier）；coordination_level（Dynamic Variable）；naval_coordination（Modifier）；navy_leader_start_coordination_level（Modifier）

---

## add_core_of

> 路径: Effects
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Add state as core of country

```pdx
add_core_of = SOV
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_state_core（Effect）；remove_core_of（Effect）；every_core_state（Effect）；random_core_state（Effect）；remove_state_core（Effect）；is_core_of（Trigger）；core_states（Dynamic Variable）；all_core_state（Trigger）

---

## add_corps_commander_role

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

add corps commander role to character

Example:

```pdx
add_corps_commander_role = {
	character = GER_Character_token # optional if inside character scope
	traits = {  }
	skill = 4
	attack_skill = 2
	defense_skill = 3
	planning_skill = 3
	logistics_skill = 5
}
```

Source: Effects Documentation

**相关条目**: create_corps_commander（Effect）；is_corps_commander（Trigger）；add_naval_commander_role（Effect）；reseed_division_commander（Effect）；add_divisional_commander_xp（Effect）；max_commander_army_size（Modifier）；female_divisional_commander_chance（Modifier）；add_advisor_role（Effect）

---

## add_country_leader_role

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

add country leader role to character

Example:

```pdx
add_country_leader_role = {
	character = "GER_Character_Token" # optional if inside character scope
	promote_leader = yes
	country_leader = {
		ideology = socialism
		expire = "1965.1.1.1"
		traits = {
			war_industrialist
		}
	}
}
```

Source: Effects Documentation

**相关条目**: remove_country_leader_role（Effect）；remove_unit_leader_role（Effect）；kill_country_leader（Effect）；create_country_leader（Effect）；retire_country_leader（Effect）；set_country_leader_name（Effect）；add_country_leader_trait（Effect）；swap_country_leader_traits（Effect）

---

## add_country_leader_trait

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

Add country leader trait to the scoped character or scoped country's leader.

In scoped character, will need to give the ideology if the character has several country leader roles.

Example 1:

```pdx
SOV_joseph_stalin = { add_country_leader_trait = underage_monarch }
```

Example 2:

```pdx
HUN_miklos_horthy = { add_country_leader_trait = { ideology = oligarchism trait = anti_communist } }
```

Example 3:

```pdx
SOV = { add_country_leader_trait = underage_monarch }
```

Source: Effects Documentation

**相关条目**: remove_country_leader_trait（Effect）；has_country_leader_with_trait（Trigger）；add_unit_leader_trait（Effect）；remove_unit_leader_trait（Effect）；replace_unit_leader_trait（Effect）；add_timed_unit_leader_trait（Effect）；kill_country_leader（Effect）；create_country_leader（Effect）

---

## add_daily_mastery

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds doctrine mastery daily for a certain duration.

You can use flexible filters to have this effect apply to all tracks that match the specified

folder, grand doctrine, subdoctrine or specific track. If a certain filter is not present, it will be counted as a pass.

For example, you can add mastery to all active tracks in all folders by not specifying any filters at all.

### Examples

```pdx
GER = {
	add_daily_mastery = {
		amount = 0.1						# Amount of mastery to add per day
		days = 90							# Number of days to apply the daily mastery gain for
		name = [loc]                        # Loc key - will be used in descriptions to show the source of the mastery gain

		# FILTERS:
		folder = land						# Optional - will filter by tracks in the specified folder
		grand_doctrine = mobile_warfare		# Optional - will filter by tracks in folders with the specified grand doctrine
		sub_doctrine = mobile_infantry		# Optional - will filter by tracks with the specified subdoctrine
		track = infantry					# Optional - will filter by tracks of the specified type
		index = 1							# Optional - will filter by the track index within the folder (0-indexed).
	}
}
```

Source: Effects Documentation

**相关条目**: add_mastery（Effect）；add_mastery_bonus（Effect）；has_mastery（Trigger）；has_mastery_level（Trigger）；<Doctrine>_mastery_gain_factor（Modifier）；<Doctrine>_track_mastery_gain_factor（Modifier）

---

## add_days_mission_timeout

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

add days to 'mission_timeout' value of a mission

Example:

```pdx
add_days_mission_timeout  = {
	mission = <some_mission>
	days = 30
}
```

Source: Effects Documentation

**相关条目**: days_mission_timeout（Dynamic Variable）；days_decision_timeout（Dynamic Variable）；add_days_remove（Effect）；injure_scientist_for_days（Effect）；remove_mission（Effect）；activate_mission（Effect）；activate_mission_tooltip（Effect）；num_days（Dynamic Variable）

---

## add_days_remove

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

adds/removes days to 'days_remove' value of a decision

Example:

```pdx
add_days_remove  = {
	decision = <some_decision>
	days = 30
}
```

Source: Effects Documentation

**相关条目**: add_days_mission_timeout（Effect）；injure_scientist_for_days（Effect）；num_days（Dynamic Variable）；days_mission_timeout（Dynamic Variable）；days_decision_timeout（Dynamic Variable）；air_invasion_prep_days（Modifier）；days_since_capitulated（Trigger）

---

## add_decryption

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

add decryption against a target country. Example:

```pdx
add_decryption = {
	target = GER
	# pick one amount = 1000 # a flat amount to be added
	ratio = 0.3 # a ratio of crypto defense of target to be added
```

Source: Effects Documentation

**相关条目**: decryption（Modifier）；decryption_power（Modifier）；decryption_speed（Dynamic Variable）；decryption_factor（Modifier）；decryption_progress（Trigger）；decryption_power_factor（Modifier）；army_intel_decryption_bonus（Modifier）

---

## add_defense

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Adds defense skill to a unit leader

Example:

```pdx
add_defense = 1
```

Source: Effects Documentation

**相关条目**: defense_level（Dynamic Variable）；army_defense_level（Dynamic Variable）；defense_skill_level（Trigger）；naval_defense_factor（Modifier）；defense_bonus_against（Modifier）；paratrooper_aa_defense（Modifier）；ai_focus_defense_factor（Modifier）

---

## add_design_template_bonus

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Add free bonus design discount to given types with a set of uses.

The value for uses and cost_factor can either be an absolute value or a script constant.

Can use several equipment types, where 1 is mandatory

#### Example

Adding 40% discount to an equipment type:

```pdx
add_design_template_bonus = {
	uses = 1
	cost_factor = 0.4
	equipment = light_tank_flame_chassis_0
	name = light_flame_chassis_loc
}
```

Adding 40% discount to an equipment type and archetype with scripted constant:

```pdx
add_design_template_bonus = {
	uses = 2
	cost_factor = cost.high
	equipment = light_tank_flame_chassis_0
	equipment = light_tank_chassis
}
```

Source: Effects Documentation

**相关条目**: add_mio_design_team_assign_cost（Effect）；add_mio_design_team_change_cost（Effect）；set_mio_design_team_assign_cost（Effect）；set_mio_design_team_change_cost（Effect）；has_design_based_on（Trigger）；<Equipment>_design_cost_factor（Modifier）；unit_<Unit>_design_cost_factor（Modifier）；module_<EquipmentModule>_design_cost_factor（Modifier）

---

## add_divisional_commander_xp

> 路径: Effects
> **支持作用域**: Not listed
> **支持目标**: none

add divisional commander xp to unit: add_divisional_commander_xp = 10

```pdx
add_divisional_commander_xp = 10
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: female_divisional_commander_chance（Modifier）；create_corps_commander（Effect）；add_corps_commander_role（Effect）；add_naval_commander_role（Effect）；reseed_division_commander（Effect）；is_corps_commander（Trigger）；max_commander_army_size（Modifier）

---

## add_doctrine_cost_reduction

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

adds a limited use cost reduction for doctrines

```pdx
add_doctrine_cost_reduction = {
 cost_reduction = 0.5
 uses = 2
 category = land_doctrine
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: set_sub_doctrine（Effect）；set_grand_doctrine（Effect）；cas_damage_reduction（Modifier）；terrain_penalty_reduction（Modifier）；naval_mines_effect_reduction（Modifier）；war_support_reduction_on_damage（Modifier）；carrier_capacity_penalty_reduction（Modifier）；naval_torpedo_damage_reduction_factor（Modifier）

---

## add_dynamic_modifier

> 路径: Effects
> **支持作用域**: StateCountryCharacterSpecial Project
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

adds a dynamic modifier to the containing scope (country / state / unit-leader / special-project).

Updates the cooldown if exists.

Optionaly you can give a scope that will restrict the dynamic modifier to it.

example :

```pdx
12 = {
	add_dynamic_modifier = {
		modifier = dynamic_modifier_name
		days = 42 # will be temporary if specified, can be variable
		scope = GER # optional, state/countrytag or a variable containing that.
		# if specified the dynamic variable will target that scope
		# in this example : adds the modifier to state 12 but only applies for country GER
	}
}
```

Source: Effects Documentation

**相关条目**: remove_dynamic_modifier（Effect）；force_update_dynamic_modifier（Effect）；has_dynamic_modifier（Trigger）；create_dynamic_country（Effect）；reserve_dynamic_country（Effect）；is_dynamic_country（Trigger）；add_state_modifier（Effect）；add_opinion_modifier（Effect）

---

## add_equipment_bonus

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds the specified equipment bonuses to the country. As description the given loc key or the name of given special project will be used. Same usage as in Ideas/National spirits.

Example:

```pdx
add_equipment_bonus = {
	project = FROM # Optional special project scope for using special project name. If not set, the name will be used.
	bonus = {
		armor = { # Type of equipment
			armor_value = 3 # Bonus to apply to the stats of the equipment type
			soft_attack = 3
			instant = yes # Optional. Default no. If true, the bonus will be applied immediately. Otherwise it will be applied only on new equipment variant creation.
		}
		small_plane_naval_bomber_airframe = {
			air_range = 0.1 naval_strike_attack = 0.1
		}
	}
}
```

```pdx
add_equipment_bonus = {
	name = SUPER_BONUS_NAME # Optional loc key to use as name.
	prefix = SUPER_BONUS_PREFIX # Optional loc key prefix to use (will be added before the name).
	bonus = {
		small_plane_naval_bomber_airframe = {
			air_range = 0.1 naval_strike_attack = 0.1
		}
	}
}
```

Source: Effects Documentation

**相关条目**: add_tech_bonus（Effect）；add_unit_bonus（Effect）；add_mastery_bonus（Effect）；add_mio_research_bonus（Effect）；set_mio_research_bonus（Effect）；steal_random_tech_bonus（Effect）；add_design_template_bonus（Effect）；modify_tech_sharing_bonus（Effect）

---

## add_equipment_production

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Creates a new production line for the input equipment.

ex:

```pdx
GER = {
	add_equipment_production = {
		equipment = {
			type = ship_hull_cruiser_submarine
			creator = "ITA"
			version_name = "Cagni Class"
		}
		name = "Ammiraglio Millo"
		requested_factories = 1 #Optional
		progress = 0.35 # Optional
		efficiency = 0.1 # Optional
		amount = 2 # Optional, accepts value or variable
		industrial_manufacturer = mio:generic_mio_organization_ship_submarine # Optional, accepts mio:token, variable or keyword
	}
}
```

Source: Effects Documentation

**相关条目**: create_production_license（Effect）；nuclear_production（Modifier）；production_oil_factor（Modifier）；license_production_speed（Modifier）；thermonuclear_production（Modifier）；nuclear_production_factor（Modifier）；ai_focus_war_production_factor（Modifier）；thermonuclear_production_factor（Modifier）

---

## add_equipment_subsidy

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds an equipment subsidy to the country in scope.

Example:

```pdx
GER = {
	add_equipment_subsidy =
	{
		cic = 100 # Amount of CIC for the subsidy.
		equipment_type = support_equipment # The target archetype of the subsidy
		seller_tags = {RAJ AST} # The possible sellers that this subsidy can apply to. [Mutually exclusive with seller_trigger]
		seller_trigger = scripted_trigger_name # The name of a scripted trigger to check whether to apply the subsidy or not. [Mutually exclusive with seller_tags]
	}
}
```

Source: Effects Documentation

**相关条目**: send_equipment（Effect）；add_equipment_bonus（Effect）；set_equipment_fraction（Effect）；send_equipment_fraction（Effect）；add_equipment_production（Effect）；create_equipment_variant（Effect）；add_equipment_to_stockpile（Effect）；set_equipment_version_number（Effect）

---

## add_equipment_to_stockpile

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: any

Add or remove equipment from country stockpiles.

Example:

```pdx
add_equipment_to_stockpile = {
	type = strat_bomber_equipment_2
	amount = 100 # May be a variable. Equipment will be removed if the value is negative.
	producer = USA # Optional. If not specified the effect will be applied to all creators.
}
```

Source: Effects Documentation

**相关条目**: stockpile_ratio（Trigger）；send_equipment（Effect）；add_equipment_bonus（Effect）；add_equipment_subsidy（Effect）；set_equipment_fraction（Effect）；send_equipment_fraction（Effect）；add_equipment_production（Effect）；create_equipment_variant（Effect）

---

## add_extra_state_shared_building_slots

> 路径: Effects
> **支持作用域**: State
> **支持目标**: none

add extra shared building slot to state

```pdx
add_extra_state_shared_building_slots = 2
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: free_building_slots（Trigger）；local_building_slots（Modifier）；global_building_slots（Modifier）；local_building_slots_factor（Modifier）；global_building_slots_factor（Modifier）；building_state_modifier（Localization Formatter）；extra_marine_supply_grace（Modifier）；extra_trade_to_target_factor（Modifier）

---

## add_faction_goal

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds a goal to the current's country faction.

### Examples

```pdx
TAG = {
	add_faction_goal = faction_goal_id
}
```

Source: Effects Documentation

**相关条目**: remove_faction_goal（Effect）；add_faction_goal_slot（Effect）；has_faction_goal（Trigger）；faction_goal_fulfillment（Trigger）；has_completed_faction_goal（Trigger）；has_annex_war_goal（Trigger）；has_completed_goal（Trigger）；justify_war_goal_time（Modifier）

---

## add_faction_goal_slot

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds extra goal slots to the faction for a specific category

### Examples

```pdx
add_faction_goal_slot = {
	category = medium_term # options: short_term, medium_term, long_term
	value = 1
}
```

Source: Effects Documentation

**相关条目**: add_faction_goal（Effect）；remove_faction_goal（Effect）；has_faction_goal（Trigger）；faction_goal_fulfillment（Trigger）；has_completed_faction_goal（Trigger）；add_research_slot（Effect）；operative_slot（Modifier）；is_character_slot（Trigger）

---

## add_faction_influence_ratio

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds influence to the country based on the given ratio of the faction's total influence

### Examples

```pdx
TAG = {
	add_faction_influence_ratio = 0.1
}
```

Source: Effects Documentation

**相关条目**: faction_influence_ratio（Trigger）；add_faction_influence_score（Effect）；faction_influence_rank（Trigger）；faction_influence_score（Trigger）；faction_influence_war_score_factor（Modifier）

---

## add_faction_influence_score

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds influence to the country in the faction

### Examples

```pdx
TAG = {
	add_faction_influence_score = 100
}
```

Source: Effects Documentation

**相关条目**: faction_influence_score（Trigger）；faction_influence_war_score_factor（Modifier）；add_faction_influence_ratio（Effect）；faction_influence_rank（Trigger）；faction_influence_ratio（Trigger）

---

## add_faction_initiative

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds Faction Initiative points to the current country's faction.

### Examples

```pdx
TAG = {
	add_faction_initiative = VALUE
}
```

Source: Effects Documentation

**相关条目**: initiative_factor（Modifier）；leave_faction（Effect）；add_to_faction（Effect）；create_faction（Effect）；add_faction_goal（Effect）；set_faction_name（Effect）；set_faction_rule（Effect）；dismantle_faction（Effect）

---

## add_faction_power_projection

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds power projection to the faction

### Examples

```pdx
TAG = {
	add_faction_power_projection = 100
}
```

Source: Effects Documentation

**相关条目**: faction_power_projection（Trigger）；air_power_projection_factor（Modifier）；add_command_power（Effect）；set_power_balance（Effect）；add_political_power（Effect）；set_political_power（Effect）；remove_power_balance（Effect）

---

## add_field_marshal_role

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

add field marshall role to character

Example:

```pdx
add_field_marshal_role = {
	character = GER_Character_token # optional if inside character scope
	traits = {  }
	skill = 4
	attack_skill = 2
	defense_skill = 3
	planning_skill = 3
	logistics_skill = 5
}
```

Source: Effects Documentation

**相关条目**: create_field_marshal（Effect）；is_field_marshal（Trigger）；field_officer_promotion_penalty（Modifier）；add_advisor_role（Effect）；add_scientist_role（Effect）；remove_advisor_role（Effect）；remove_scientist_role（Effect）；add_country_leader_role（Effect）

---

## add_fuel

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

add fuel to the country

```pdx
add_fuel = 400
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: set_fuel（Effect）；set_fuel_ratio（Effect）；fuel_k（Dynamic Variable）；has_fuel（Trigger）；max_fuel（Modifier）；fuel_cost（Modifier）；fuel_gain（Modifier）；fuel_ratio（Trigger）

---

## add_history_entry

> 路径: Effects
> **支持作用域**: Not listed
> **支持目标**: none

```pdx
add_history_entry = {
	key = custom_localized_key
	subject = "Custom String (not localized)"
	allow = yes/no (allow medal award)
}
```

Source: Effects Documentation

**相关条目**: add_raid_history_entry（Effect）；add_unit_medal_to_latest_entry（Effect）

---

## add_ideas

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

add idea(s) to country

```pdx
add_ideas = my_idea
add_ideas = {
    my_idea_1
    my_idea_2
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: swap_ideas（Effect）；remove_ideas（Effect）；show_ideas_tooltip（Effect）；remove_ideas_with_trait（Effect）；disabled_ideas（Modifier）；amount_taken_ideas（Trigger）

---

## add_intel

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Add the specified amount of intel over a specified country

```pdx
GER = {
	add_intel = {
		target = POL
		civilian_intel = 3
		army_intel = 1
		# zero field can be omitted
		# navy_intel = 0
		# airforce_intel = 0
	}
}
```

Source: Effects Documentation

**相关条目**: air_intel（Dynamic Variable）；army_intel（Dynamic Variable）；navy_intel（Dynamic Variable）；civilian_intel（Dynamic Variable）；intel_level_over（Trigger）；army_intel_factor（Modifier）；navy_intel_factor（Modifier）；compare_intel_with（Trigger）

---

## add_legitimacy

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

add_legitimacy = 10. Adds legitimacy to Scope country. Value has to be 0-100.

```pdx
add_legitimacy = 10
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: set_legitimacy（Effect）；legitimacy（Dynamic Variable）；has_legitimacy（Trigger）；legitimacy_daily（Modifier）；legitimacy_gain_factor（Modifier）；targeted_legitimacy_daily（Modifier）

---

## add_logistics

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Adds logistics skill to a unit leader

Example:

```pdx
add_logistics = 1
```

Source: Effects Documentation

**相关条目**: logistics_level（Dynamic Variable）；logistics_skill_level（Trigger）；army_leader_start_logistics_level（Modifier）

---

## add_maneuver

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Adds maneuver skill to a unit leader

Example:

```pdx
add_maneuver = 1
```

Source: Effects Documentation

---

## add_manpower

> 路径: Effects
> **支持作用域**: StateCountry
> **支持目标**: none

Adds manpower to the country in scope or locally on a state if in state scope

```pdx
add_manpower = 100000
add_manpower = var:my_var
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: manpower（Dynamic Variable）；manpower_k（Dynamic Variable）；has_manpower（Trigger）；max_manpower（Dynamic Variable）；local_manpower（Modifier）；max_manpower_k（Dynamic Variable）；weekly_manpower（Modifier）

---

## add_mastery

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds doctrine mastery.

You can use flexible filters to have this effect apply to all tracks that match the specified

folder, grand doctrine, subdoctrine or specific track. If a certain filter is not present, it will be counted as a pass.

For example, you can add mastery to all active tracks in all folders by not specifying any filters at all.

### Examples

```pdx
GER = {
	add_mastery = {
		amount = 100						# Amount of mastery to add

		# FILTERS:
		folder = land						# Optional - will filter by tracks in the specified folder
		grand_doctrine = mobile_warfare		# Optional - will filter by tracks in folders with the specified grand doctrine
		sub_doctrine = mobile_infantry		# Optional - will filter by tracks with the specified subdoctrine
		track = infantry					# Optional - will filter by tracks of the specified type
		index = 1							# Optional - will filter by the track index within the folder (0-indexed).
	}
}
```

Source: Effects Documentation

**相关条目**: add_daily_mastery（Effect）；add_mastery_bonus（Effect）；has_mastery（Trigger）；has_mastery_level（Trigger）；<Doctrine>_mastery_gain_factor（Modifier）；<Doctrine>_track_mastery_gain_factor（Modifier）

---

## add_mastery_bonus

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Get a bonus to doctrine mastery gain for a certain duration.

You can use flexible filters to have this effect apply to all tracks that match the specified

folder, grand doctrine, subdoctrine or specific track. If a certain filter is not present, it will be counted as a pass.

For example, you can add mastery to all active tracks in all folders by not specifying any filters at all.

### Examples

```pdx
GER = {
	add_mastery_bonus = {
		bonus = 0.1							# Bonus factor, e.g. 0.1 = +10%
		days = 90							# Number of days to apply the daily mastery gain for
		name = [loc]                        # Loc key - will be used in descriptions to show the source of the mastery gain

		# FILTERS:
		folder = land						# Optional - will filter by tracks in the specified folder
		grand_doctrine = mobile_warfare		# Optional - will filter by tracks in folders with the specified grand doctrine
		sub_doctrine = mobile_infantry		# Optional - will filter by tracks with the specified subdoctrine
		track = infantry					# Optional - will filter by tracks of the specified type
		index = 1							# Optional - will filter by the track index within the folder (0-indexed).
	}
}
```

Source: Effects Documentation

**相关条目**: add_mastery（Effect）；add_daily_mastery（Effect）；has_mastery（Trigger）；has_mastery_level（Trigger）；<Doctrine>_mastery_gain_factor（Modifier）；<Doctrine>_track_mastery_gain_factor（Modifier）；add_tech_bonus（Effect）；add_unit_bonus（Effect）

---

## add_max_trait

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Adds a max assignable trait slot for a general

Example:

```pdx
add_max_trait = 1
```

Source: Effects Documentation

**相关条目**: add_trait（Effect）；remove_trait（Effect）；add_random_trait（Effect）；complete_mio_trait（Effect）；add_scientist_trait（Effect）；add_unit_leader_trait（Effect）；remove_ideas_with_trait（Effect）；add_country_leader_trait（Effect）

---

## add_mines

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Add mines to a strategic region for scoped country.

```pdx
add_mines = { region = 42 amount = 100 }
```

Source: Effects Documentation

**相关条目**: has_mines（Trigger）；naval_mines_damage_factor（Modifier）；mines_planting_by_air_factor（Modifier）；mines_sweeping_by_air_factor（Modifier）；naval_mines_effect_reduction（Modifier）；mines_planting_by_fleets_factor（Modifier）；mines_sweeping_by_fleets_factor（Modifier）

---

## add_mio_design_team_assign_cost

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Add percentage to the daily PP cost to assign to research in the military industrial organization in scope.

This changes the base value. Modifiers will still apply over it.

Value can be negative to reduce assign cost but final value cannot be negative (capped at 0, no error raised)

ex:

```pdx
mio:my_mio = {
	add_mio_design_team_assign_cost = 0.2 # increase by 20%
	add_mio_design_team_assign_cost = -0.1 # reduce by 10%
	add_mio_design_team_assign_cost = var:my_number_var
}
```

Source: Effects Documentation

**相关条目**: set_mio_design_team_assign_cost（Effect）；military_industrial_organization_design_team_assign_cost（Modifier）；add_mio_design_team_change_cost（Effect）；set_mio_design_team_change_cost（Effect）；military_industrial_organization_design_team_change_cost（Modifier）；add_mio_industrial_manufacturer_assign_cost（Effect）；set_mio_industrial_manufacturer_assign_cost（Effect）；add_design_template_bonus（Effect）

---

## add_mio_design_team_change_cost

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Add percentage to the XP cost to change MIO in equipment designer for the military industrial organization in scope.

This changes the base value. Modifiers will still apply over it.

Value can be negative to reduce assign cost but final value cannot be negative (capped at 0, no error raised).

!!! NOTE that the result is rounded down so that i.e. 5 + 10% is still 5 = 5.5 rounded down !!!

ex:

```pdx
mio:my_mio = {
	add_mio_design_team_change_cost = 0.2 # increase by 20%
	add_mio_design_team_change_cost = -0.1 # reduce by 10%
	add_mio_design_team_change_cost = var:my_number_var
}
```

Source: Effects Documentation

**相关条目**: add_mio_design_team_assign_cost（Effect）；set_mio_design_team_assign_cost（Effect）；set_mio_design_team_change_cost（Effect）；military_industrial_organization_design_team_assign_cost（Modifier）；military_industrial_organization_design_team_change_cost（Modifier）；add_design_template_bonus（Effect）；has_design_based_on（Trigger）；<Equipment>_design_cost_factor（Modifier）

---

## add_mio_funds

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Add funds to the military industrial organization in scope.

Value can be negative to substract funds.

If the new total funds go over the Size Up limit, the MIO will gain size(s).

If the new total funds is negative, it will be capped at 0 without retracting size.

ex:

```pdx
var:my_mio_var = {
	add_mio_funds = 200
	add_mio_funds = -100
}
```

Source: Effects Documentation

**相关条目**: set_mio_funds（Effect）；add_mio_funds_gain_factor（Effect）；set_mio_funds_gain_factor（Effect）；funds（Dynamic Variable）；military_industrial_organization_funds_gain（Modifier）；add_mio_size（Effect）；clr_mio_flag（Effect）；set_mio_flag（Effect）

---

## add_mio_funds_gain_factor

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Add to the factor applied when gaining funds in the military industrial organization in scope.

This changes the base value. Modifiers will still apply over it.

Value can be negative to reduce assign cost but final value cannot be negative (capped at 0, no error raised)

ex:

```pdx
mio:my_mio = {
	add_mio_funds_gain_factor = 0.2
	add_mio_funds_gain_factor = -0.1
	add_mio_funds_gain_factor = var:my_number_var
}
```

Source: Effects Documentation

**相关条目**: set_mio_funds_gain_factor（Effect）；add_mio_funds（Effect）；set_mio_funds（Effect）；military_industrial_organization_funds_gain（Modifier）；funds（Dynamic Variable）；add_mio_size（Effect）；clr_mio_flag（Effect）；set_mio_flag（Effect）

---

## add_mio_industrial_manufacturer_assign_cost

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Add percentage to the daily PP cost to assign to production line in the military industrial organization in scope.

This changes the base value. Modifiers will still apply over it.

Value can be negative to reduce assign cost but final value cannot be negative (capped at 0, no error raised)

ex:

```pdx
mio:my_mio = {
	add_mio_industrial_manufacturer_assign_cost = 0.2 # increase by 20%
	add_mio_industrial_manufacturer_assign_cost = -0.1 # reduce by 10%
	add_mio_industrial_manufacturer_assign_cost = var:my_number_var
}
```

Source: Effects Documentation

**相关条目**: set_mio_industrial_manufacturer_assign_cost（Effect）；military_industrial_organization_industrial_manufacturer_assign_cost（Modifier）；military_industrial_organization_design_team_assign_cost（Modifier）；add_mio_design_team_assign_cost（Effect）；set_mio_design_team_assign_cost（Effect）；assign_army_leader_cp_cost（Modifier）；assign_navy_leader_cp_cost（Modifier）；can_assign_supportive_scientist_to_faction（Trigger）

---

## add_mio_policy_cooldown

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Add to the base cooldown (in days) after attaching a policy in the MIO policy, found in country in scope with input policy token.

This changes the base value. Modifiers will still apply over it.

Value can be negative to reduce cost, but final cooldown cannot be negative (capped at 0, no error raised)

ex:

```pdx
SOV = {
	add_mio_policy_cooldown = {
		policy = my_policy_token
		value = 1
	}
	add_mio_policy_cooldown = {
		policy = my_policy_token
		value = -1
	}
	add_mio_policy_cooldown = {
		policy = my_policy_token
		value = var:my_number_var
	}
}
```

Source: Effects Documentation

**相关条目**: set_mio_policy_cooldown（Effect）；military_industrial_organization_policy_cooldown（Modifier）；add_mio_policy_cost（Effect）；set_mio_policy_cost（Effect）；unlock_mio_policy_tooltip（Effect）；has_mio_policy（Trigger）；has_mio_policy_active（Trigger）；remove_decision_on_cooldown（Effect）

---

## add_mio_policy_cost

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Add to the base cost (in PP) for attaching a policy in the MIO policy, found in country in scope with input policy token.

This changes the base value. Modifiers will still apply over it.

Value can be negative to reduce cost, but final cost cannot be negative (capped at 0, no error raised)

ex:

```pdx
SOV = {
	add_mio_policy_cost = {
		policy = my_policy_token
		value = 1
	}
	add_mio_policy_cost = {
		policy = my_policy_token
		value = -1
	}
	add_mio_policy_cost = {
		policy = my_policy_token
		value = var:my_number_var
	}
}
```

Source: Effects Documentation

**相关条目**: set_mio_policy_cost（Effect）；add_mio_policy_cooldown（Effect）；set_mio_policy_cooldown（Effect）；unlock_mio_policy_tooltip（Effect）；has_mio_policy（Trigger）；has_mio_policy_active（Trigger）；ai_strategy_occupation_policy（Dynamic Variable）；military_industrial_organization_policy_cost（Modifier）

---

## add_mio_research_bonus

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Add to the research bonus in the military industrial organization in scope.

This changes the base value. Modifiers will still apply over it.

Value can be negative to reduce research bonus but final research bonus cannot be negative (capped at 0, no error raised)

ex:

```pdx
mio:my_mio = {
	add_mio_research_bonus = 0.2
	add_mio_research_bonus = -0.1
	add_mio_research_bonus = var:my_number_var
}
```

Source: Effects Documentation

**相关条目**: set_mio_research_bonus（Effect）；research_bonus（Dynamic Variable）；scientist_research_bonus_factor（Modifier）；research_sharing_per_country_bonus（Modifier）；research_sharing_per_country_bonus_factor（Modifier）；military_industrial_organization_research_bonus（Modifier）；has_mio_research_category（Trigger）；add_research_slot（Effect）

---

## add_mio_size

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Add size levels to the military industrial organization in scope.

Input value cannot be negative.

The MIO will keep the same amount of funds it had before the effect.

ex:

```pdx
var:my_mio_var = {
	add_mio_size = 2
	add_mio_size = var:my_number_var
}
```

Source: Effects Documentation

**相关条目**: add_mio_size_up_requirement_factor（Effect）；set_mio_size_up_requirement_factor（Effect）；has_mio_size（Trigger）；size（Dynamic Variable）；has_army_size（Trigger）；has_navy_size（Trigger）；collection_size（Trigger）；max_army_group_size（Modifier）

---

## add_mio_size_up_requirement_factor

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Add to the factor applied to funds required to size up in the military industrial organization in scope.

This changes the base value. Modifiers will still apply over it.

Value can be negative to reduce assign cost but final value cannot be negative (capped at 0, no error raised)

ex:

```pdx
mio:my_mio = {
	add_mio_size_up_requirement_factor = 0.2
	add_mio_size_up_requirement_factor = -0.1
	add_mio_size_up_requirement_factor = var:my_number_var
}
```

Source: Effects Documentation

**相关条目**: set_mio_size_up_requirement_factor（Effect）；military_industrial_organization_size_up_requirement（Modifier）；add_mio_size（Effect）；has_mio_size（Trigger）；air_manpower_requirement_factor（Modifier）；size（Dynamic Variable）；has_army_size（Trigger）；has_navy_size（Trigger）

---

## add_mio_task_capacity

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Add to the maximum task capacity in the military industrial organization in scope.

This changes the base value. Modifiers will still apply over it.

Value can be negative to reduce capacity, but final capacity cannot be negative (capped at 0, no error raised)

If the capacity is reduced and the MIO becomes over-assigned, the current tasks will be allowed.

It's only later that the player will feel the new restrictions.

ex:

```pdx
mio:my_mio = {
	add_mio_task_capacity = 1
	add_mio_task_capacity = -1
	add_mio_task_capacity = var:my_number_var
}
```

Source: Effects Documentation

**相关条目**: set_mio_task_capacity（Effect）；max_task_capacity（Dynamic Variable）；military_industrial_organization_task_capacity（Modifier）；is_mio_assigned_to_task（Trigger）；transport_capacity（Modifier）；naval_invasion_capacity（Modifier）；army_fuel_capacity_factor（Modifier）；industrial_capacity_factory（Modifier）

---

## add_named_threat

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds country threat

```pdx
add_named_threat = {
    threat = 5
    name = GER_rhineland
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_threat（Effect）；threat（Trigger）；mine_threat（Trigger）；convoy_threat（Trigger）

---

## add_nationality

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Add the specified nationalty to the scoped-in operative. Examples:

```pdx
add_nationality = ROOT
```

```pdx
add_nationality = FRA
```

Source: Effects Documentation

**相关条目**: set_nationality（Effect）；has_nationality（Trigger）

---

## add_naval_commander_role

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

Add naval commander to character

Example:

```pdx
add_naval_commander_role = {
	character = GER_Character_token # optional if inside character scope
	traits = { spotter }
	skill = 4
	attack_skill = 3
	defense_skill = 3
	maneuvering_skill = 3
	coordination_skill = 4
}
```

Source: Effects Documentation

**相关条目**: add_corps_commander_role（Effect）；create_corps_commander（Effect）；reseed_division_commander（Effect）；add_divisional_commander_xp（Effect）；is_corps_commander（Trigger）；max_commander_army_size（Modifier）；female_divisional_commander_chance（Modifier）；add_advisor_role（Effect）

---

## add_nuclear_bombs

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

add nukes to country

```pdx
add_nuclear_bombs = 100
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: nuclear_production（Modifier）；nuclear_production_factor（Modifier）；total_constructed_nuclear_reactor（Dynamic Variable）；total_equipment_produced_nuclear_missile（Dynamic Variable）

---

## add_offsite_building

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Add an offsite building to a country

```pdx
add_offsite_building = { type = arms_factory level = 1 }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: damage_building（Effect）；remove_building（Effect）；set_building_level（Effect）；add_building_construction（Effect）；modify_building_resources（Effect）；add_extra_state_shared_building_slots（Effect）；construct_building_in_random_province（Effect）；Building（Localization Object）

---

## add_operation_token

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Adds a specific token against against another country

```pdx
add_operation_token = {
	tag = GER
	token = some_token_id
}
```

Source: Effects Documentation

**相关条目**: remove_operation_token（Effect）；has_operation_token（Trigger）；execute_operation_coordinated_strike（Effect）；Operation（Localization Object）；operation_cost（Modifier）；operation_type（Dynamic Variable）；operation_state（Dynamic Variable）；is_operation_type（Trigger）

---

## add_opinion_modifier

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: any

Add opinion modifier(s) to target(s)

```pdx
add_opinion_modifier = {
    target = GER
    modifier = faction_traitor
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: remove_opinion_modifier（Effect）；reverse_add_opinion_modifier（Effect）；has_opinion_modifier（Trigger）；opinion（Dynamic Variable）；has_opinion（Trigger）；opinion_gain_monthly（Modifier）；trade_opinion_factor（Modifier）；opinion_gain_monthly_factor（Modifier）

---

## add_planning

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Adds planning skill to a unit leader

Example:

```pdx
add_planning = 1
```

Source: Effects Documentation

**相关条目**: boost_planning（Effect）；max_planning（Modifier）；min_planning（Trigger）；planning_level（Dynamic Variable）；planning_speed（Modifier）；has_max_planning（Trigger）；max_planning_factor（Modifier）；planning_skill_level（Trigger）

---

## add_political_power

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

add political power to country

```pdx
add_political_power = 100
add_political_power = var:my_var
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: set_political_power（Effect）；add_scaled_political_power（Effect）；political_power（Dynamic Variable）；has_political_power（Trigger）；political_power_cost（Modifier）；political_power_gain（Modifier）；political_power_daily（Trigger）

---

## add_popularity

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

add popularity to an ideology in a country

Example:

```pdx
add_popularity = {
	ideology = neutrality
	popularity = 0.05
}
```

Source: Effects Documentation

**相关条目**: party_popularity（Dynamic Variable）；party_popularity_100（Dynamic Variable）；highest_party_popularity（Dynamic Variable）；party_popularity_stability_factor（Modifier）

---

## add_power_balance_modifier

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

adds static modifier to power balance

Example:

```pdx
add_power_balance_modifier = {
	id = power_balance_id
	modifier = static_modifier_id # this must be defined in the static modifier database
}
```

Source: Effects Documentation

**相关条目**: remove_power_balance_modifier（Effect）；has_power_balance_modifier（Trigger）；set_power_balance（Effect）；remove_power_balance（Effect）；set_power_balance_gfx（Effect）；add_power_balance_value（Effect）；remove_all_power_balance_modifiers（Effect）；has_power_balance（Trigger）

---

## add_power_balance_value

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

adds current value of a power balance

Example:

```pdx
add_power_balance_value = {
	id = power_balance_id
	value = 0.42 # this value is added to the current value of the power balance
	tooltip_side = side_id # optional - add this to tell the game to show the name of the specific side in the tooltip
}
```

Source: Effects Documentation

**相关条目**: set_power_balance（Effect）；remove_power_balance（Effect）；set_power_balance_gfx（Effect）；add_power_balance_modifier（Effect）；remove_power_balance_modifier（Effect）；remove_all_power_balance_modifiers（Effect）；has_power_balance（Trigger）；power_balance_daily（Modifier）

---

## add_project_progress_ratio

> 路径: Effects
> **支持作用域**: Special Project
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Add progress to the project's prototype phase.

The input value is a ratio of the total needed progress to complete the special project, i.e. a decimal number between -1 and 1.

ex:

```pdx
sp:my_project = {
	add_project_progress_ratio = 0.1
	add_project_progress_ratio = var:my_var
}
```

Source: Effects Documentation

**相关条目**: raid_reduce_project_progress_ratio（Effect）；compare_autonomy_progress_ratio（Trigger）；add_breakthrough_progress（Effect）；clr_project_flag（Effect）；set_project_flag（Effect）；modify_project_flag（Effect）；complete_special_project（Effect）

---

## add_province_modifier

> 路径: Effects
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Adds static modifiers to specified province.

```pdx
add_province_modifier = {
	static_modifiers = { mod_1 mod_2 }
	days = 42 # will be temporary if specified, can be variable
	Select 1 province:
	province = 500
	Or use:
	province = {
		id = 500 id = 501 id = 502 (evaluate for specified provinces)
		all_provinces (includes all in current state)
		limit_to_coastal (only coastal provinces)
		limit_to_border (only provinces bordering different country)
		limit_to_naval_base (only provinces with a naval base)
		limit_to_victory_point (only provinces with a VP)
	}
}
```

Source: Effects Documentation

**相关条目**: remove_province_modifier（Effect）；goto_province（Effect）；set_province_name（Effect）；reset_province_name（Effect）；set_province_controller（Effect）；strategic_province_location（Effect）；set_state_province_controller（Effect）；construct_building_in_random_province（Effect）

---

## add_raid_history_entry

> 路径: Effects
> **支持作用域**: Raid Instance
> **支持目标**: none

Add history entry to a raid.

Example:

```pdx
add_raid_history_entry = yes/no
```

Source: Effects Documentation

**相关条目**: add_history_entry（Effect）；add_unit_medal_to_latest_entry（Effect）；raid_damage_units（Effect）；raid_add_unit_experience（Effect）；raid_reduce_project_progress_ratio（Effect）；naval_commando_raid_distance（Modifier）

---

## add_random_trait

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

add random trait from specified list to unit leader. add_random_trait = { old_guard brilliant_strategist inflexible_strategist }

```pdx
add_random_trait = { old_guard brilliant_strategist inflexible_strategist }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_trait（Effect）；remove_trait（Effect）；add_max_trait（Effect）；complete_mio_trait（Effect）；add_scientist_trait（Effect）；add_unit_leader_trait（Effect）；remove_ideas_with_trait（Effect）；add_country_leader_trait（Effect）

---

## add_random_valid_trait_from_unit

> 路径: Effects
> **支持作用域**: Not listed
> **支持目标**: none

for use ONLY with root scope unit, target scope: character add_random_valid_trait_from_unit = FROM

```pdx
add_random_valid_trait_from_unit = FROM
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_unit_leader_trait（Effect）；remove_unit_leader_trait（Effect）；replace_unit_leader_trait（Effect）；add_timed_unit_leader_trait（Effect）；is_promoted_from_unit（Trigger）；change_tag_from（Effect）；remove_from_array（Effect）；remove_from_faction（Effect）

---

## add_region_efficiency

> 路径: Effects
> **支持作用域**: Strategic Region
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

add efficiency factor to strategic region for from country

Source: Effects Documentation

**相关条目**: region（Trigger）；sortie_efficiency（Modifier）；air_cas_efficiency（Modifier）；air_nav_efficiency（Modifier）；screening_efficiency（Modifier）；air_escort_efficiency（Modifier）；air_mission_efficiency（Modifier）；air_intercept_efficiency（Modifier）

---

## add_relation_modifier

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THIS

Adds a static modifier between current scope and target

Example:

```pdx
add_relation_modifier = {
	target = TAG # target of the relation
	modifier = static_modifier_name_here #Name of the modifier added
}
```

Source: Effects Documentation

**相关条目**: remove_relation_modifier（Effect）；has_relation_modifier（Trigger）；set_relation_rule（Effect）；diplomatic_relation（Effect）；add_relation_rule_override（Effect）；remove_relation_rule_override（Effect）；add_state_modifier（Effect）；add_dynamic_modifier（Effect）

---

## add_relation_rule_override

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THIS

Adds an override rule to the country's relation to other countries. If there are multiple applicable overrides for a rule, then they are combined using AND logic for positive rules (e.g. can_access_market) and OR logic for negative rules (e.g. can_not_declare_war).

The description of the effect is based on the trigger or the target country.The description when using the rule override is based: on the target country; the trigger at the time of effect evaluation; or the provided usage_desc.

The following rules are currently supported: can_send_volunteer, can_access_market

Alternative 1:

```pdx
add_relation_rule_override = {
	target = GER # [Required] Target country usage_desc = REASON_DESCRIPTION # [Optional] usage description can_not_declare_war = yes # [Required]
}
```

Alternative 2:

```pdx
add_relation_rule_override = {
	trigger = is_democratic_country # [Required] Named trigger usage_desc = DEMOCRATIC_COUNTRY # [Optional] usage description can_not_declare_war = yes # [Required]
}
```

Source: Effects Documentation

**相关条目**: remove_relation_rule_override（Effect）；set_relation_rule（Effect）；custom_override_tooltip（Effect）；diplomatic_relation（Effect）；add_relation_modifier（Effect）；remove_relation_modifier（Effect）；set_rule（Effect）

---

## add_research_slot

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds a research slot (negative values subtracts)

```pdx
add_research_slot = 1
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_faction_goal_slot（Effect）；operative_slot（Modifier）；is_character_slot（Trigger）；new_operative_slot_bonus（Modifier）；set_research_slots（Effect）；add_mio_research_bonus（Effect）；set_mio_research_bonus（Effect）；set_faction_research_unlocked（Effect）

---

## add_resistance

> 路径: Effects
> **支持作用域**: State
> **支持目标**: any

add resistance to a state. Example: add_resistance = 30

Source: Effects Documentation

**相关条目**: set_resistance（Effect）；start_resistance（Effect）；cancel_resistance（Effect）；add_resistance_target（Effect）；force_enable_resistance（Effect）；force_disable_resistance（Effect）；remove_resistance_target（Effect）；add_state_resistance_compliance_modifier（Effect）

---

## add_resistance_target

> 路径: Effects
> **支持作用域**: State
> **支持目标**: any

adds resistance target to the scoped state :

```pdx
add_resistance_target = 10
```

```pdx
add_resistance_target = {
	id = 123 #if set, id can be used for removing an added resistance target using remove_resistance_target effect  amount = 10 #original tag of new country
	occupied = GER #if set, the resistance target will only apply if the occupied country is GER
	occupier = ENG #if set, the resistance target will only apply if the occupier country is ENG
	days = 42 #if set the newly added resistance target will be only active for this many days
	tooltip = "BLABLA" #tooltip loc key to display in resistance target tooltips
}
```

Source: Effects Documentation

**相关条目**: remove_resistance_target（Effect）；resistance_target（Trigger）；resistance_target_on_our_occupied_states（Modifier）；add_civil_war_target（Effect）；save_event_target_as（Effect）；remove_civil_war_target（Effect）

---

## add_resource

> 路径: Effects
> **支持作用域**: StateCountry
> **支持目标**: none

Adds/removes resource production to state

Example:

```pdx
add_resource = {
	type = steel #resource type to add/destroy  amount = 5 #amount to add
	state = 42 #can be also read from scope
	days = 60 #a resource can be added/removed temporarily
	show_state_in_tooltip = no #Should we show in which state we add the resource(default = yes)?
}
```

Source: Effects Documentation

**相关条目**: give_resource_rights（Effect）；remove_resource_rights（Effect）；resource（Dynamic Variable）；resource_consumed（Dynamic Variable）；resource_exported（Dynamic Variable）；resource_imported（Dynamic Variable）；resource_produced（Dynamic Variable）

---

## add_scaled_political_power

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

add political power to country scaled by the difference in IC between the receiver and another country

Source: Effects Documentation

**相关条目**: add_political_power（Effect）；set_political_power（Effect）；political_power（Dynamic Variable）；has_political_power（Trigger）；political_power_cost（Modifier）；political_power_gain（Modifier）；political_power_daily（Trigger）

---

## add_scientist_level

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Add levels to a special project specialization for a scientist character in scope.

The `level` parameter is a scoped variable

#### Example

```pdx
my_character = {
	add_scientist_level = {
		level = 2 # accepts variables
		specialization = specialization_nuclear
	}
}
```

Source: Effects Documentation

**相关条目**: every_scientist（Effect）；add_scientist_xp（Effect）；random_scientist（Effect）；add_scientist_role（Effect）；add_scientist_trait（Effect）；remove_scientist_role（Effect）；every_active_scientist（Effect）；random_active_scientist（Effect）

---

## add_scientist_role

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

Add scientist role to a character. The character can come from the scope or from an input parameter.

The scientist role format is the same as in the character DB.

Except the visible trigger - a scientist role created via effect cannot have triggers.

Examples:

```pdx
# From character scope
my_character = {
	add_scientist_role = {
		scientist = {
			desc = desc_loc_key # Optional
			traits = { scientist_trait_token ... } # Optional
			skills = { specialization_token = 2 ... }
			# cf. game/common/characters/_documentation/md for full explanation
		}
	}
}
```

```pdx
# From country scope
SOV = {
	add_scientist_role = {
		character = my_character / var:my_char_var / PREV # accepts variables and keywords
		scientist = { ... }
	}
}
```

Source: Effects Documentation

**相关条目**: remove_scientist_role（Effect）；add_advisor_role（Effect）；remove_advisor_role（Effect）；add_field_marshal_role（Effect）；add_country_leader_role（Effect）；remove_unit_leader_role（Effect）；add_corps_commander_role（Effect）；add_naval_commander_role（Effect）

---

## add_scientist_trait

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Add a trait to a scientist character in scope.

ex:

```pdx
my_character = {
	add_scientist_trait = my_trait_token
}
```

Source: Effects Documentation

**相关条目**: add_trait（Effect）；remove_trait（Effect）；add_max_trait（Effect）；every_scientist（Effect）；add_random_trait（Effect）；add_scientist_xp（Effect）；random_scientist（Effect）；add_scientist_role（Effect）

---

## add_scientist_xp

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Add experience to a special project specialization for a scientist character in scope.

The `experience` parameter is a scoped variable.

#### Example

ex:

```pdx
my_character = {
	add_scientist_xp = {
		experience = 2 # accepts variables
		specialization = specialization_nuclear
	}
}
```

Source: Effects Documentation

**相关条目**: every_scientist（Effect）；random_scientist（Effect）；add_scientist_role（Effect）；add_scientist_level（Effect）；add_scientist_trait（Effect）；remove_scientist_role（Effect）；every_active_scientist（Effect）；random_active_scientist（Effect）

---

## add_skill_level

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Adds a skill level to a unit leader

Example:

```pdx
add_skill_level = 1
```

Source: Effects Documentation

**相关条目**: skill（Trigger）；skill_level（Dynamic Variable）；skill_advantage（Trigger）；attack_skill_level（Trigger）；skill_bonus_factor（Modifier）；defense_skill_level（Trigger）

---

## add_stability

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds the stability to the country in scope. Example: add_stability = 5

Source: Effects Documentation

**相关条目**: set_stability（Effect）；stability（Dynamic Variable）；has_stability（Trigger）；stability_factor（Modifier）；stability_weekly（Modifier）；war_stability_factor（Modifier）；stability_weekly_factor（Modifier）

---

## add_state_claim

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

add claim on state

```pdx
add_state_claim = 345
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: remove_state_claim（Effect）；add_claim_by（Effect）；remove_claim_by（Effect）；any_claim（Trigger）；ai_strategy_ignore_claim（Dynamic Variable）；army_claim_attack_factor（Modifier）；army_claim_defence_factor（Modifier）；goto_state（Effect）

---

## add_state_core

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

add core on state

```pdx
add_state_core = 345
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: every_core_state（Effect）；random_core_state（Effect）；remove_state_core（Effect）；all_core_state（Trigger）；any_core_state（Trigger）；add_core_of（Effect）；remove_core_of（Effect）；is_core_of（Trigger）

---

## add_state_modifier

> 路径: Effects
> **支持作用域**: State
> **支持目标**: none

Adds a modifier to the state

Example:

```pdx
add_state_modifier = { modifier = { local_non_core_manpower = 0.2 } }
```

Source: Effects Documentation

**相关条目**: add_state_resistance_compliance_modifier（Effect）；remove_state_resistance_compliance_modifier（Effect）；building_state_modifier（Localization Formatter）；add_dynamic_modifier（Effect）；add_opinion_modifier（Effect）；add_province_modifier（Effect）；add_relation_modifier（Effect）；remove_dynamic_modifier（Effect）

---

## add_state_resistance_compliance_modifier

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Adds either a resistance or compliance modifier to a state.

Can only use modifiers from the resistance_modifiers.txt/compliance_modifiers.txt that are marked as is_dynamic = yes

#### Example

```pdx
add_state_resistance_compliance_modifier  = {
	modifier = dynamic_modifier_name
	state = 738
}
```

Source: Effects Documentation

**相关条目**: remove_state_resistance_compliance_modifier（Effect）；add_state_modifier（Effect）；building_state_modifier（Localization Formatter）；add_compliance（Effect）；set_compliance（Effect）；compliance（Trigger）；compliance_gain（Modifier）

---

## add_tech_bonus

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

adds a limited use tech bonus

```pdx
add_tech_bonus = {
    bonus = 0.5
    uses = 1
    category = radar_tech
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: steal_random_tech_bonus（Effect）；modify_tech_sharing_bonus（Effect）；has_tech_bonus（Trigger）；add_to_tech_sharing_group（Effect）；select_tech_tree_icon_origin（Effect）；remove_from_tech_sharing_group（Effect）；add_unit_bonus（Effect）；add_mastery_bonus（Effect）

---

## add_threat

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds country threat

```pdx
add_threat = 10
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_named_threat（Effect）；threat（Trigger）；mine_threat（Trigger）；convoy_threat（Trigger）

---

## add_timed_idea

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Add a time-limited idea to country in scope

ex:

```pdx
SOV = {
	add_timed_idea = {
		idea = my_idea_id
		days = 5
	}
	add_timed_idea = {
		idea = my_idea_id
		years = 1
		months = 2
		days = 5
		# NB: at least 1 of year/month/days is mandatory
		# NB: accept positive integer or variables
		# NB: tooltip will use the same year/month/day format as input
	}
}
```

Source: Effects Documentation

**相关条目**: modify_timed_idea（Effect）；add_timed_unit_leader_trait（Effect）；has_idea（Trigger）；idea_desc（Localization Formatter）；idea_name（Localization Formatter）；has_idea_with_trait（Trigger）；has_allowed_idea_with_traits（Trigger）；has_available_idea_with_traits（Trigger）

---

## add_timed_unit_leader_trait

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

add a timed trait to unit leader

```pdx
add_timed_unit_leader_trait = {
    trait = wounded
    days = 90
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_unit_leader_trait（Effect）；remove_unit_leader_trait（Effect）；replace_unit_leader_trait（Effect）；add_country_leader_trait（Effect）；remove_country_leader_trait（Effect）；add_random_valid_trait_from_unit（Effect）；has_country_leader_with_trait（Trigger）；add_timed_idea（Effect）

---

## add_to_array

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Adds an element to an array

Example:

```pdx
add_to_array = {
	array = array_name
	value = 42 #optional, if not defined adds scope
	index = 3 #optional, default is end. otherwise elements are shifted
}
```

```pdx
#shorter usage: add_to_array = { array_name = 42 }
```

Source: Effects Documentation

**相关条目**: clear_array（Effect）；resize_array（Effect）；clear_temp_array（Effect）；add_to_temp_array（Effect）；remove_from_array（Effect）；resize_temp_array（Effect）；find_lowest_in_array（Effect）；find_highest_in_array（Effect）

---

## add_to_faction

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

adds specified country to faction

```pdx
add_to_faction = GER
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: leave_faction（Effect）；create_faction（Effect）；add_faction_goal（Effect）；set_faction_name（Effect）；set_faction_rule（Effect）；dismantle_faction（Effect）；set_faction_leader（Effect）；remove_faction_goal（Effect）

---

## add_to_tech_sharing_group

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds country to technology sharing group of specified name.

Example:

```pdx
add_to_tech_sharing_group = commonwealth_research
```

Source: Effects Documentation

**相关条目**: remove_from_tech_sharing_group（Effect）；is_in_tech_sharing_group（Trigger）；modify_tech_sharing_bonus（Effect）；num_tech_sharing_groups（Trigger）；research_sharing_per_country_bonus（Modifier）；research_sharing_per_country_bonus_factor（Modifier）；has_orders_group（Dynamic Variable）

---

## add_to_temp_array

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Adds an element to a temporary array

Example:

```pdx
add_to_temp_array = {
	array = array_name
	value = 42 #optional, if not defined adds scope
	index = 3 #optional, default is end. otherwise elements are shifted
}
```

```pdx
#shorter usage: add_to_temp_array = { array_name = 42 }
```

Source: Effects Documentation

**相关条目**: add_to_temp_array（Trigger）；clear_temp_array（Effect）；resize_temp_array（Effect）；remove_from_temp_array（Effect）；clear_array（Effect）

---

## add_to_temp_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Adds a value, a variable, or a math expression to a temp variable.

### Examples

```pdx
add_to_temp_variable = { num_dogs = 42 }
```

```pdx
add_to_temp_variable = {
	num_dogs = { value = num_cats  multiply = 2 }
}
```

Source: Effects Documentation

**相关条目**: add_to_temp_variable（Trigger）；set_temp_variable（Effect）；clamp_temp_variable（Effect）；round_temp_variable（Effect）；divide_temp_variable（Effect）；modulo_temp_variable（Effect）；multiply_temp_variable（Effect）；randomize_temp_variable（Effect）

---

## add_to_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Adds a value, a variable, or a math expression to a variable.

### Examples

```pdx
add_to_variable = { num_dogs = 42 }
```

```pdx
add_to_variable = {
	num_dogs = { value = num_cats  multiply = 2 }
}
```

Source: Effects Documentation

**相关条目**: set_variable（Effect）；clamp_variable（Effect）；clear_variable（Effect）；round_variable（Effect）；divide_variable（Effect）；modulo_variable（Effect）；multiply_variable（Effect）；set_temp_variable（Effect）

---

## add_to_war

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

adds country to the specified war:

```pdx
ENG = {
	add_to_war = {
		targeted_alliance = SOV # Country to which side we want to join
		enemy = PER # Which country we want to declare war on
		hostility_reason = asked_to_join # The reason for joining the war
		single_target_only = yes # yes if we want to target only the given country and not all enemies of targeted_alliance
	}
}
```

Source: Effects Documentation

**相关条目**: declare_war_on（Effect）；set_border_war（Effect）；add_war_support（Effect）；set_war_support（Effect）；start_civil_war（Effect）；start_border_war（Effect）；cancel_border_war（Effect）；finalize_border_war（Effect）

---

## add_trait

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

add trait from specified list to character.

```pdx
add_trait = {
	character = GER_character_token # optional if inside character scope
	trait = brilliant_strategist
	slot = political_advisor #Only required for updating advisor
	ideology = fascism_ideology #Only required for updating country leader
}
```

Source: Effects Documentation

**相关条目**: remove_trait（Effect）；add_max_trait（Effect）；add_random_trait（Effect）；complete_mio_trait（Effect）；add_scientist_trait（Effect）；add_unit_leader_trait（Effect）；remove_ideas_with_trait（Effect）；add_country_leader_trait（Effect）

---

## add_unit_bonus

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Adds permanent subunit and subunit category bonuses for country.

Example:

```pdx
add_unit_bonus = {
	category_light_infantry = { # Subunit category bonuses
		soft_attack = 0.05
		name = [LOC_KEY] # Optional localization key for the bonus name
	}

	cavalry = { # Subunit bonuses
		soft_attack = 0.05
		hard_attack = 0.05
		name = [LOC_KEY] # Optional localization key for the bonus name
	}
}
```

Source: Effects Documentation

**相关条目**: add_tech_bonus（Effect）；add_mastery_bonus（Effect）；add_equipment_bonus（Effect）；add_mio_research_bonus（Effect）；set_mio_research_bonus（Effect）；steal_random_tech_bonus（Effect）；add_design_template_bonus（Effect）；modify_tech_sharing_bonus（Effect）

---

## add_unit_leader_trait

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Add trait to unit leader.

Example:

```pdx
SOV_konstantin_rokossovsky = { add_unit_leader_trait = media_personality }
```

Source: Effects Documentation

**相关条目**: remove_unit_leader_trait（Effect）；replace_unit_leader_trait（Effect）；add_timed_unit_leader_trait（Effect）；add_country_leader_trait（Effect）；remove_country_leader_trait（Effect）；add_random_valid_trait_from_unit（Effect）；has_country_leader_with_trait（Trigger）；every_unit_leader（Effect）

---

## add_unit_medal_to_latest_entry

> 路径: Effects
> **支持作用域**: Not listed
> **支持目标**: none

```pdx
add_unit_medal_to_latest_entry = { unit_medals = key }
```

Source: Effects Documentation

**相关条目**: unit_medal_effectiveness（Modifier）；add_history_entry（Effect）；add_raid_history_entry（Effect）；grant_medal_cost_factor（Modifier）；career_profile_check_medal（Trigger）；automatic_grant_medal_chance（Modifier）；create_unit（Effect）；delete_unit（Effect）

---

## add_units_to_division_template

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Add units to division template for a country. Example:

```pdx
add_units_to_division_template = {
	template_name = "Name of template" # not needed on done on specific division
	regiments = {
		infantry = 0 # (Adds infantry to first available slot on first column (x=0))
		cavalry = 2 # (Adds cavalry to first available slot on third column (x=2))
	}
	support = {
		military_police = 0 # (Adds military_police to first available slot on first (and likely only) column of supports (x=0))
	}
	regimental_support = {
		military_police = 0 # (Adds military_police to first available slot on first regiment
	}
}
```

Source: Effects Documentation

**相关条目**: division_template（Effect）；change_division_template（Effect）；set_division_template_cap（Effect）；set_division_template_lock（Effect）；clear_division_template_cap（Effect）；delete_unit_template_and_units（Effect）；create_colonial_division_template（Effect）；country_lock_all_division_template（Effect）

---

## add_victory_points

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

adds victory point to province

```pdx
add_victory_points = {
	province = 42
	value = 5
}
```

Source: Effects Documentation

**相关条目**: set_victory_points（Effect）；add_breakthrough_points（Effect）；has_breakthrough_points（Trigger）；career_profile_check_points（Trigger）；num_of_career_profile_points（Trigger）；number_of_unused_trait_points（Dynamic Variable）

---

## add_war_support

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds the war support to the country in scope. Example: add_war_support = 5

Source: Effects Documentation

**相关条目**: set_war_support（Effect）；has_war_support（Trigger）；war_support_factor（Modifier）；war_support_weekly（Modifier）；has_bombing_war_support（Trigger）；has_convoys_war_support（Trigger）

---

## ai_message

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

ai message... ?

Source: Effects Documentation

---

## air_experience

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

add air experience for country

```pdx
air_experience = 10
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: air_experience（Dynamic Variable）；has_air_experience（Trigger）；experience_gain_air（Modifier）；experience_gain_air_factor（Modifier）；army_experience（Effect）；navy_experience（Effect）；raid_add_unit_experience（Effect）

---

## annex_country

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

No description in the documentation.

```pdx
annex_country = {
    target = GER
    transfer_troops = yes
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: annex_cost_factor（Modifier）；has_annex_war_goal（Trigger）；annex_subject_cost_factor（Modifier）；country_event（Effect）；every_country（Effect）；random_country（Effect）；clr_country_flag（Effect）；set_country_flag（Effect）

---

## army_experience

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

add army experience for country

```pdx
army_experience = 10
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: army_experience（Dynamic Variable）；has_army_experience（Trigger）；experience_gain_army（Modifier）；experience_gain_army_unit（Modifier）；experience_gain_army_factor（Modifier）；army_experience_from_volunteers（Modifier）；experience_gain_army_unit_factor（Modifier）；air_experience（Effect）

---

## become_exiled_in

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Become exile in target nation. become_exiled_in = { target = TAG legitimacy = 0-100 (optional) }

```pdx
become_exiled_in = { target = <Host tag> legitimacy = <0-100> (starting legitimacy, optional) }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: has_industry_to_become_leader（Trigger）；has_manpower_to_become_leader（Trigger）；is_exiled_in（Trigger）；is_exiled_leader（Trigger）；is_exiled_leader_from（Trigger）；exiled_divisions_attack_factor（Modifier）；exiled_divisions_defense_factor（Modifier）；exiled_government_weekly_manpower（Modifier）

---

## boost_planning

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Boost planning of units that are belongs to the army group/navy of this unit leader

Source: Effects Documentation

**相关条目**: cic_construction_boost（Modifier）；boost_resistance_factor（Modifier）；boost_ideology_mission_factor（Modifier）；cic_construction_boost_factor（Modifier）；add_planning（Effect）；max_planning（Modifier）；min_planning（Trigger）；planning_level（Dynamic Variable）

---

## break_embargo

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

breaks an existing embargo from ROOT to the specified tag. Note this will only work if used on the sending country

```pdx
break_embargo = ITA
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: send_embargo（Effect）；embargo_cost_factor（Modifier）；embargo_threshold_factor（Modifier）

---

## build_railway

> 路径: Effects

（官网该条目暂无详细文档，以下为简述）
Builds/adds railway level between two provinces or along a path. Example

---

## cancel_border_war

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

cancel border war between two states

```pdx
cancel_border_war = {
    dont_fire_events = yes
    defender = 408
    attacker = 527
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: set_border_war（Effect）；start_border_war（Effect）；finalize_border_war（Effect）；set_border_war_data（Effect）；is_border_war（Trigger）；has_border_war（Trigger）；has_border_war_with（Trigger）；has_border_war_between（Trigger）

---

## cancel_purchase_contract

> 路径: Effects
> **支持作用域**: Purchase Contract
> **支持目标**: none

Cancels the scoped purchase contract.

Example:

```pdx
contract =  {cancel_purchase_contract = yes}
```

Source: Effects Documentation

**相关条目**: every_purchase_contract（Effect）；create_purchase_contract（Effect）；random_purchase_contract（Effect）；PurchaseContract（Localization Object）；any_purchase_contract（Trigger）；cancel_border_war（Effect）；cancel_resistance（Effect）；contract_contains_equipment（Trigger）

---

## cancel_resistance

> 路径: Effects
> **支持作用域**: State
> **支持目标**: any

cancels resistance activity for a core country.

use along with force_disable_resistance to disable resistance forever

Example :

```pdx
cancel_resistance = yes
```

Source: Effects Documentation

**相关条目**: cancel_border_war（Effect）；cancel_purchase_contract（Effect）；add_resistance（Effect）；set_resistance（Effect）；start_resistance（Effect）；add_resistance_target（Effect）；force_enable_resistance（Effect）；force_disable_resistance（Effect）

---

## capture_by

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: ROOT

Make the Unit Leader in scope be captured by the specified country (needs to be a general).

Optionally specify the province where the leader is held captive.

### Example

```pdx
capture_by = GER
```

```pdx
capture_by = FROM
```

```pdx
capture_by = {
	country = GER
	province = 1234
}
```

Source: Effects Documentation

**相关条目**: capture_operative（Effect）；equipment_capture（Modifier）；equipment_capture_factor（Modifier）；own_capture_chance_factor（Dynamic Variable）；intel_yield_factor_on_capture（Dynamic Variable）；equipment_capture_for_controller（Modifier）；operative_death_on_capture_chance（Modifier）；own_operative_capture_chance_factor（Modifier）

---

## capture_operative

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: THISROOTPREVFROM

Capture an operative

Can be used from a scope and a target that is either a country or a unit leader.

Examples:

```pdx
GER = {
	capture_operative = PREV  # where PREV is an operative (unit leader)
	# or    capture_operative = {
	operative = PREV
	ignore_death_chance = yes  # optional: whether the death chance on capture should be ignored
}
```

```pdx
capture_operative = { captured_by = GER } # where the scope is an unit leader
```

Source: Effects Documentation

**相关条目**: operative_death_on_capture_chance（Modifier）；own_operative_capture_chance_factor（Modifier）；enemy_operative_capture_chance_factor（Modifier）；capture_by（Effect）；equipment_capture（Modifier）；equipment_capture_factor（Modifier）；own_capture_chance_factor（Dynamic Variable）；intel_yield_factor_on_capture（Dynamic Variable）

---

## career_profile_step_missiolini

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Step completed Mussolini missions by one for the career profile

```pdx
career_profile_step_missiolini = yes
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: career_profile_check_medal（Trigger）；career_profile_check_ratio（Trigger）；career_profile_check_value（Trigger）；career_profile_check_points（Trigger）；career_profile_check_ribbon（Trigger）；num_of_career_profile_points（Trigger）；career_profile_has_player_flag（Trigger）

---

## change_division_template

> 路径: Effects
> **支持作用域**: Not listed
> **支持目标**: none

```pdx
change_division_template = "My Template Name"
```

Source: Effects Documentation

**相关条目**: division_template（Effect）；set_division_template_cap（Effect）；set_division_template_lock（Effect）；clear_division_template_cap（Effect）；add_units_to_division_template（Effect）；create_colonial_division_template（Effect）；country_lock_all_division_template（Effect）；division_has_majority_template（Trigger）

---

## change_tag_from

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Changes player to other country

```pdx
change_tag_from = ROOT
change_tag_from = var:from.country
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: remove_exile_tag（Effect）；set_cosmetic_tag（Effect）；drop_cosmetic_tag（Effect）；every_country_with_original_tag（Effect）；random_country_with_original_tag（Effect）；remove_from_array（Effect）；remove_from_faction（Effect）；recall_volunteers_from（Effect）

---

## character_list_tooltip

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Display in tooltip every character (or "random_select_amount" of random characters if specified) that fulfills the "limit" trigger.

```pdx
character_list_tooltip = {
 limit = {
        has_character_flag = SOV_targeted_for_purge_flag
    }
    random_select_amount = 4
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: random_list（Effect）；effect_tooltip（Effect）；show_mio_tooltip（Effect）；show_ideas_tooltip（Effect）；event_option_tooltip（Effect）；custom_effect_tooltip（Effect）；custom_override_tooltip（Effect）；unlock_decision_tooltip（Effect）

---

## clamp_temp_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Clamps a temp variable a variable bet ween two a values or another variables

Example:

```pdx
clamp_temp_variable = {
	var = num_dogs
	min = 0
	max = num_cats
}
```

Source: Effects Documentation

**相关条目**: clamp_temp_variable（Trigger）；clamp_variable（Effect）；set_temp_variable（Effect）；round_temp_variable（Effect）；add_to_temp_variable（Effect）；divide_temp_variable（Effect）；modulo_temp_variable（Effect）；multiply_temp_variable（Effect）

---

## clamp_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Clamps a variable between two values or variables.

Note that either min or max can be omitted.

The order in which the operations are applied is Max( Min( var, max ), min ).

An error will be logged if max < min as the result will be more often than not undesired (requires the game to run in debug mode).

Example:

```pdx
clamp_variable = {
	var = num_dogs
	min = 0
	max = num_cats
}
```

Source: Effects Documentation

**相关条目**: clamp_temp_variable（Effect）；set_variable（Effect）；clear_variable（Effect）；round_variable（Effect）；add_to_variable（Effect）；divide_variable（Effect）；modulo_variable（Effect）

---

## clear_array

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Clears the contents of array

Example:

```pdx
clear_array = array_name
```

Source: Effects Documentation

**相关条目**: add_to_array（Effect）；resize_array（Effect）；clear_temp_array（Effect）；add_to_temp_array（Effect）；remove_from_array（Effect）；resize_temp_array（Effect）；find_lowest_in_array（Effect）；find_highest_in_array（Effect）

---

## clear_division_template_cap

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Clears division cap for a division template

Example:

```pdx
clear_division_template_cap = { division_template = <name>  }
```

Source: Effects Documentation

**相关条目**: set_division_template_cap（Effect）；air_invasion_division_cap（Modifier）；naval_invasion_division_cap（Modifier）；division_template（Effect）；change_division_template（Effect）；set_division_template_lock（Effect）；add_units_to_division_template（Effect）；create_colonial_division_template（Effect）

---

## clear_global_event_target

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

clear a global event target

```pdx
clear_global_event_target = my_country
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: save_global_event_target_as（Effect）；clear_global_event_targets（Effect）；save_event_target_as（Effect）；has_event_target（Trigger）；news_event（Effect）；state_event（Effect）；country_event（Effect）；unit_leader_event（Effect）

---

## clear_global_event_targets

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

clear all global event targets

```pdx
clear_global_event_targets = yes
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: clear_global_event_target（Effect）；save_global_event_target_as（Effect）；news_event（Effect）；state_event（Effect）；country_event（Effect）；unit_leader_event（Effect）；event_option_tooltip（Effect）；save_event_target_as（Effect）

---

## clear_rule

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Cleares rule added by set_rule. In the example it will clear can_not_declare_war = yes set by set_rule :

```pdx
clear_rule = {
	can_not_declare_war = yes
}
```

Source: Effects Documentation

**相关条目**: set_rule（Effect）；set_party_rule（Effect）；set_faction_rule（Effect）；set_relation_rule（Effect）；add_relation_rule_override（Effect）；remove_relation_rule_override（Effect）；has_rule（Trigger）；has_game_rule（Trigger）

---

## clear_temp_array

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Clears the contents of a temporary array

Example:

```pdx
clear_temp_array = array_name
```

Source: Effects Documentation

**相关条目**: clear_temp_array（Trigger）；add_to_temp_array（Effect）；resize_temp_array（Effect）；remove_from_temp_array（Effect）；clear_array（Effect）

---

## clear_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Clears a variable

Example:

```pdx
clear_variable = num_dogs
```

Source: Effects Documentation

**相关条目**: set_variable（Effect）；clamp_variable（Effect）；round_variable（Effect）；add_to_variable（Effect）；divide_variable（Effect）；modulo_variable（Effect）；multiply_variable（Effect）；set_temp_variable（Effect）

---

## clr_character_flag

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

clear character flag

```pdx
clr_character_flag = <bool>
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: clr_mio_flag（Effect）；clr_state_flag（Effect）；clr_global_flag（Effect）；clr_country_flag（Effect）；clr_project_flag（Effect）；clr_unit_leader_flag（Effect）；set_character_flag（Effect）；modify_character_flag（Effect）

---

## clr_country_flag

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

clear country flag

```pdx
clr_country_flag = my_flag
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: clr_mio_flag（Effect）；clr_state_flag（Effect）；clr_global_flag（Effect）；clr_project_flag（Effect）；clr_character_flag（Effect）；clr_unit_leader_flag（Effect）；set_country_flag（Effect）；modify_country_flag（Effect）

---

## clr_global_flag

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

clear global flag

```pdx
clr_global_flag = my_flag
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: clr_mio_flag（Effect）；clr_state_flag（Effect）；clr_country_flag（Effect）；clr_project_flag（Effect）；clr_character_flag（Effect）；clr_unit_leader_flag（Effect）；set_global_flag（Effect）；modify_global_flag（Effect）

---

## clr_mio_flag

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: none

Clear the matching flag in the military industrial organization in scope.

ex:

```pdx
var:my_mio_var = {
	clr_mio_flag = my_flag
}
```

Source: Effects Documentation

**相关条目**: clr_state_flag（Effect）；clr_global_flag（Effect）；clr_country_flag（Effect）；clr_project_flag（Effect）；clr_character_flag（Effect）；clr_unit_leader_flag（Effect）；set_mio_flag（Effect）；modify_mio_flag（Effect）

---

## clr_project_flag

> 路径: Effects
> **支持作用域**: Special Project
> **支持目标**: none

clear project flag

```pdx
clr_project_flag = my_flag
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: clr_mio_flag（Effect）；clr_state_flag（Effect）；clr_global_flag（Effect）；clr_country_flag（Effect）；clr_character_flag（Effect）；clr_unit_leader_flag（Effect）；set_project_flag（Effect）；modify_project_flag（Effect）

---

## clr_state_flag

> 路径: Effects
> **支持作用域**: State
> **支持目标**: none

clear state flag

```pdx
clr_state_flag = my_flag
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: clr_mio_flag（Effect）；clr_global_flag（Effect）；clr_country_flag（Effect）；clr_project_flag（Effect）；clr_character_flag（Effect）；clr_unit_leader_flag（Effect）；set_state_flag（Effect）；modify_state_flag（Effect）

---

## clr_unit_leader_flag

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

clear unit leader flag

This effect is deprecated in favor of clr_character_flag.

```pdx
clr_unit_leader_flag = my_flag
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: set_unit_leader_flag（Effect）；modify_unit_leader_flag（Effect）；has_unit_leader_flag（Trigger）；clr_mio_flag（Effect）；clr_state_flag（Effect）；clr_global_flag（Effect）；clr_country_flag（Effect）；clr_project_flag（Effect）

---

## complete_mio_trait

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: none

Complete a trait in the military industrial organization in scope.

This effect will not take into account the current state of the trait tree and will allow you to unlock a trait even if the one before is not unlocked.

Will also add 1 size to the MIO so that size and numbers of unlocked traits are always aligned.

ex:

```pdx
var:my_mio_var = {
	complete_mio_trait = my_trait_token
	complete_mio_trait = {
		trait = my_trait_token
		show_modifiers = no # Optional, default = yes
	}
}
```

Source: Effects Documentation

**相关条目**: unlock_mio_trait_tooltip（Effect）；has_mio_trait（Trigger）；is_mio_trait_available（Trigger）；is_mio_trait_completed（Trigger）；complete_national_focus（Effect）；complete_special_project（Effect）；complete_prototype_reward_option（Effect）；add_trait（Effect）

---

## complete_national_focus

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

completes a focus for a country

```pdx
complete_national_focus = my_focus
complete_national_focus = {
  focus = GER_autonomous_organization_todt
  use_side_message = yes
  originator_name = GER_fritz_todt
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: unlock_national_focus（Effect）；uncomplete_national_focus（Effect）；complete_mio_trait（Effect）；complete_special_project（Effect）；complete_prototype_reward_option（Effect）；network_national_coverage（Trigger）；load_focus_tree（Effect）

---

## complete_prototype_reward_option

> 路径: Effects
> **支持作用域**: Special Project
> **支持目标**: none

Complete a prototype reward option for the project in scope

The effect will respect the fire only once and allowed property of prototype rewards.

ex:

```pdx
complete_prototype_reward_option =
{
	prototype_reward = my_reward
	prototyp_reward_option = my_option # Optional, if multiple choice use default one if not set
	show_modifiers = yes # Yes if the effects of the prototype reward should be shown (default no)
}
```

Source: Effects Documentation

**相关条目**: event_option_tooltip（Effect）；complete_mio_trait（Effect）；complete_national_focus（Effect）；complete_special_project（Effect）

---

## complete_special_project

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Complete a special project for the country in scope.

This effect will not take into account the current state of the project tree and will allow you to unlock a project even if the one before is not unlocked.

Since the project is not completed within a facility, the facility state and scientist effects are NOT applied.

ex:

```pdx
SOV = { complete_special_project = sp:my_project }
```

```pdx
SOV = { complete_special_project = var:my_project_var }
```

```pdx
SOV = { complete_special_project = PREV } # accepts variables and keywords
```

```pdx
SOV = {
	complete_special_project = {
		# project, scientist, state accepts variables and keywords.
		project = sp:my_project
		scientist = my_scientist # Optional if no iteration_output, default to current scientists on the project if active otherwise to none
		state = my_state # Optional if no iteration_output, default to current state of the project if active otherwise to none
		iteration_output = { # Can be a single reward or reward = option, if it contains a multiple option choice but no option specified the default will be used. The reward must be available to the project
			my_reward
			my_other_reward # multiple choice, chose the default
			my_third_reward = my_option_1 # Specified option to use
		} # Optional amount of iteration rewards
		show_modifiers = no # Optional, default = yes
	}
}
```

Source: Effects Documentation

**相关条目**: SpecialProject（Localization Object）；is_special_project_completed（Trigger）；special_project_speed_factor（Modifier）；is_special_project_being_researched（Trigger）；special_project_facility_supply_consumption_factor（Modifier）；complete_mio_trait（Effect）；complete_national_focus（Effect）；complete_prototype_reward_option（Effect）

---

## construct_building_in_random_province

> 路径: Effects
> **支持作用域**: State
> **支持目标**: none

Set facility level in a random province of state and country scope.

ex:

```pdx
GER = {
	65 = {
		construct_building_in_random_province = {
			land_facility = 1
		}
	}
}
```

Source: Effects Documentation

**相关条目**: can_construct_building（Trigger）；any_province_building_level（Trigger）；goto_province（Effect）；set_province_name（Effect）；reset_province_name（Effect）；add_province_modifier（Effect）；set_province_controller（Effect）；remove_province_modifier（Effect）

---

## country_event

> 路径: Effects

（官网该条目暂无详细文档，以下为简述）
Fires a country event.

---

## country_lock_all_division_template

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Lock all the division template at the country level. Note that you need to unlock them in the same way Can also supply the reason it is locked with localization key(You can't use 'set_division_template_lock' individually, because the lock at the country level will not be removed)Ex:country_lock_all_division_template = yescountry_lock_all_division_template = { is_locked = yes desc = LOC_KEY}

```pdx
country_lock_all_division_template = yes
country_lock_all_division_template = {
  is_locked = yes
  desc = loc_key
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: set_division_template_lock（Effect）；division_template（Effect）；change_division_template（Effect）；set_division_template_cap（Effect）；clear_division_template_cap（Effect）；add_units_to_division_template（Effect）；create_colonial_division_template（Effect）；division_has_majority_template（Trigger）

---

## create_colonial_division_template

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Create a colonial division template for overlord/owner. Available parameters are subject and division_template, where the subject parameter is the country tag for an overlords subject. And the division_template is the regular effect to create a division template.

Example.

In country scope of overlord, E.g. ROOT = ENG

```pdx
create_colonial_division_template = {
	subject = RAJ # Country tag
	division_template = {
		name = "Infantry Division"
		division_names_group = RAJ_INF_01
		...
		regiments = {
			infantry = { x = 0 y = 0 }
			infantry = { x = 0 y = 1 }
		}
	}
}
```

Source: Effects Documentation

**相关条目**: division_template（Effect）；change_division_template（Effect）；set_division_template_cap（Effect）；set_division_template_lock（Effect）；clear_division_template_cap（Effect）；add_units_to_division_template（Effect）；country_lock_all_division_template（Effect）；division_has_majority_template（Trigger）

---

## create_corps_commander

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

create corps commander for country

```pdx
create_corps_commander = {
 name = "Jean de Lattre de Tassigny"
 picture = "Portrait_France_Jean_de_Lattre_de_Tassigny.dds"
 traits = { trickster brilliant_strategist }
 skill = 4
 attack_skill = 4
 defense_skill = 2
 planning_skill = 4
 logistics_skill = 3
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_corps_commander_role（Effect）；is_corps_commander（Trigger）；add_naval_commander_role（Effect）；reseed_division_commander（Effect）；add_divisional_commander_xp（Effect）；max_commander_army_size（Modifier）；female_divisional_commander_chance（Modifier）

---

## create_country_leader

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

creates a leader and adds it to proper party in country

if a character with the same token, or the same name already exists, then just add the country leader role.

Example:

```pdx
create_country_leader = {
	name = "Leader Name"
	name = XXX_leader_name # optional, faster to find an already existing character
	desc = "LEADER_DESC_LOCALIZATION_TAG"
	picture = "Portrait_leader_name.dds" # picture = "...." also supported for backwards compatibility
	expire = "1965.1.1"
	ideology = despotism
	traits = {
		the_director
	}
}
```

Source: Effects Documentation

**相关条目**: kill_country_leader（Effect）；retire_country_leader（Effect）；add_country_leader_role（Effect）；set_country_leader_name（Effect）；add_country_leader_trait（Effect）；remove_country_leader_role（Effect）；swap_country_leader_traits（Effect）；remove_country_leader_trait（Effect）

---

## create_dynamic_country

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

creates a dynamic country and runs child effects on it. example :

```pdx
create_dynamic_country = {
	original_tag = ITA #original tag of new country
	copy_tag = ITA # if set, it will copy stuff from copy tag instead of original_tag
	#...effects to run on new country}
```

Source: Effects Documentation

**相关条目**: reserve_dynamic_country（Effect）；is_dynamic_country（Trigger）；add_dynamic_modifier（Effect）；remove_dynamic_modifier（Effect）；force_update_dynamic_modifier（Effect）；has_dynamic_modifier（Trigger）；annex_country（Effect）；country_event（Effect）

---

## create_entity

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

creates an entity on map

```pdx
create_entity = {
	entity = entity_name #gfx entry
	id = 123 # can be ommitted. if given you can use this id to access entity in later times. will replace existing entity if it exists
	var = var_name # can be ommitted. if given the id will be stored in this value so the entity can be accessed in later times
	# position can be set using following. you can specify a province/state or can enter a manual coordinate. you can do both and the coordinate will shift the state/province coordinate
	x = 42
	y = 21
	province = 123
	state = 42
	z = 3 #if wanted you can specify a z to shift height of the entity
	rotation = 1.2 # angle in radians
	scale = 10.0 # scale of entity
	min_zoom = 100.0 # min zoom needed to show entity
	visible = scripted_trigger_name # a scripted trigger name to show or hide an entity. scope is player country}
```

Source: Effects Documentation

**相关条目**: destroy_entity（Effect）；set_entity_scale（Effect）；set_entity_movement（Effect）；set_entity_position（Effect）；set_entity_rotation（Effect）；set_entity_animation（Effect）

---

## create_equipment_variant

> 路径: Effects

（官网该条目暂无详细文档，以下为简述）
Creates a new equipment variant.

---

## create_faction

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Create a faction This effect is deprecated, prefer create_faction_from_template instead.

It will use the FACTION_DEFAULT_EFFECT_TEMPLATE if the Deeper Factions DLC is enabled.

### Examples

```pdx
TAG = { # Creator's tag
	create_faction = FACTION_NAME_LOC_ID
}
```

Source: Effects Documentation

**相关条目**: leave_faction（Effect）；add_to_faction（Effect）；add_faction_goal（Effect）；set_faction_name（Effect）；set_faction_rule（Effect）；dismantle_faction（Effect）；set_faction_leader（Effect）；remove_faction_goal（Effect）

---

## create_faction_from_template

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Create a faction from a template allows for optional customization of name, icon and color.

### Examples

```pdx
TAG = { # Creator's tag
	create_faction_from_template = faction_template_id
}
```

with custom name, icon and color

```pdx
Tag = { # Creator's tag

	create_faction_from_template = {
		template = faction_template_id
		name = FACTION_NAME_LOC_ID
		icon = GFX_faction_icon
		color = { 0.5 0.5 0.5 }
	}
}
```

Source: Effects Documentation

**相关条目**: remove_from_faction（Effect）；has_faction_template（Trigger）；division_template（Effect）；change_division_template（Effect）；add_design_template_bonus（Effect）；set_division_template_cap（Effect）；set_division_template_lock（Effect）；clear_division_template_cap（Effect）

---

## create_field_marshal

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

create field marshal for country

```pdx
create_field_marshal = {
 name = "Maurice Gamelin"
 portrait_path = "GFX_portrait_FRA_maurice_gamelin"
 traits = { defensive_doctrine }
 skill = 2
 attack_skill = 1
 defense_skill = 3
 planning_skill = 2
 logistics_skill = 1
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_field_marshal_role（Effect）；is_field_marshal（Trigger）；field_officer_promotion_penalty（Modifier）

---

## create_import

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Creates trade between two countries

```pdx
create_import = {
    resource = steel
    amount = 100
    exporter = GER
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

---

## create_intelligence_agency

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

create an Intelligence Agency for the country, if it is not already done. Example:

```pdx
create_intelligence_agency = yes # creates with historical ones, if exists.
```

```pdx
create_intelligence_agency = {
	name = "M.I.B."
	icon = "GFX_intelligence_agency_logo_ita"
}
```

Source: Effects Documentation

**相关条目**: upgrade_intelligence_agency（Effect）；has_intelligence_agency（Trigger）；intelligence_agency_defense（Modifier）；intelligence_operation_speed（Modifier）；agency_upgrade_time（Modifier）；agency_upgrade_number（Trigger）；has_done_agency_upgrade（Trigger）

---

## create_navy_leader

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

create navy leader for country

```pdx
create_navy_leader = {
 name = "François Darlan"
 gfx = "GFX_portrait_FRA_francois_darlan"
 traits = { superior_tactician }
 skill = 3
 attack_skill = 2
 defense_skill = 4
 maneuvering_skill = 3
 coordination_skill = 2
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: every_navy_leader（Effect）；random_navy_leader（Effect）；is_navy_leader（Trigger）；all_navy_leader（Trigger）；any_navy_leader（Trigger）；navy_leader_cost_factor（Modifier）；navy_leader_start_level（Modifier）；assign_navy_leader_cp_cost（Modifier）

---

## create_operative_leader

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

create operative for country

```pdx
create_operative_leader = {
	bypass_recruitment = no # whether the operative is directly added to the list of available operatives
	available_to_spy_master = yes # whether the operative can be recruited by the spy master. Only makes sense if bypass_recruitment is 'no'.
	portrait_tag_override = TAG # when selectiong the portrait for the operative, consider that tag instead of the country the operative will operate for gfx = GFX_portrait_alexander_rado # specify the GFX entry that the portrait will be based on, otherwise a random one will be generated.
	# Additionally supports the common token to other create_x_leader effects
	gender = male # or female. If not defined in script a random gender will be applied.}
```

Source: Effects Documentation

**相关条目**: harm_operative_leader（Effect）；operative_leader_event（Effect）；force_operative_leader_into_hiding（Effect）；all_operative_leader（Trigger）；any_operative_leader（Trigger）；operative_leader_mission（Trigger）；operative_leader_operation（Trigger）；free_operative（Effect）

---

## create_production_license

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Creates an equipment production license. If the selection criteria fails to match a variant no license will be created.

Example:

```pdx
create_production_license = {
	target = TAG # Receiver of the license.
	cost_factor = 1.0 # Optional. Cost factor for production of the equipment.
	new_prioritised = no # Optional. Default yes. Ignore 'version' (but not 'version_name') below and instead select the latest variant.
	equipment = {
		type = small_plane_naval_bomber_airframe # The type of the variant to select. Must be specified.
		version = 1 # Optional. Default 0. Select the variant with the given version.
		version_name = "Do 22" # Optional. Select the variant with the given name.
	}
}
```

Source: Effects Documentation

**相关条目**: license_production_speed（Modifier）；license_infantry_eq_production_speed_factor（Modifier）；license_anti_tank_eq_production_speed_factor（Modifier）；license_artillery_eq_production_speed_factor（Modifier）；license_light_tank_eq_production_speed_factor（Modifier）；add_equipment_production（Effect）；has_license（Trigger）；has_any_license（Trigger）

---

## create_purchase_contract

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Creates a purchase contract between the countries.

Example:

```pdx
create_purchase_contract =
{
	seller = ENG
	buyer = RAJ
	civilian_factories = 2
	equipment = {
		type = infantry_equipment
		amount = 600
	}
	equipment = {
		type = armored_car1
		amount = 100
	}
}
```

Source: Effects Documentation

**相关条目**: every_purchase_contract（Effect）；cancel_purchase_contract（Effect）；random_purchase_contract（Effect）；PurchaseContract（Localization Object）；any_purchase_contract（Trigger）；contract_contains_equipment（Trigger）；license_purchase_cost（Modifier）；all_purchase_contracts（Trigger）

---

## create_railway_gun

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Create railway gun effect, just like in OOB, example:

```pdx
create_railway_gun = {
	equipment = railway_gun_equipment_1
	name = "Created Railway Gun" #optional
	location = 12406 #optional, created in capital otherwise
}
```

Source: Effects Documentation

**相关条目**: railway_gun_bombardment_factor（Modifier）；total_equipment_produced_railway_gun（Dynamic Variable）；build_railway（Effect）；teleport_railway_guns_to_deploy_province（Effect）；naval_heavy_gun_hit_chance_factor（Modifier）；naval_light_gun_hit_chance_factor（Modifier）；total_constructed_gun_emplacement（Dynamic Variable）；total_equipment_produced_emplacement_gun_ammo（Dynamic Variable）

---

## create_ship

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

create a ship from another country and assign it to the reserve fleet.

'creator' is optional. If not set, it will be the scoped country.

'name' is optional.

```pdx
FRA = {
	create_ship = {
		type = ship_hull_submarine_1
		equipment_variant = "S Class"
		creator = ENG
		name = "My ship name"
		amount = 5 #amount to add
	}
}
```

Source: Effects Documentation

**相关条目**: transfer_ship（Effect）；naval_ship_recovery_chance（Modifier）；navy_capital_ship_attack_factor（Modifier）；navy_capital_ship_defence_factor（Modifier）；naval_ship_recovery_chance_factor（Modifier）；total_equipment_produced_screen_ship（Dynamic Variable）；total_equipment_produced_capital_ship（Dynamic Variable）；total_equipment_produced_support_ship（Dynamic Variable）

---

## create_unit

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Create unit effect, just like in OOB, example:

```pdx
create_unit = {
	# unit detauls
	division = "name = \"1. Northern Redemption Army\" division_template = \"Redemption Army\" start_experience_factor = 0.5"
	# country to spawn unit for
	owner = MAN

	# a prov id can be specified
	prioritize_location = 12406

	# can be set to yes to be able to spawn units on enemy provs.
	allow_spawning_on_enemy_provs = no
	# province controllers can be scored using this scorer. otherwise it will prio your owned provs first, friendly provs second.
	# it will also prio provs with scores and less units firstl
	country_score = {
		base = 100

		modifier = {
			tag = MAN
			add = 100
		}
	}
	count = 1 # can be specified to spawn more than one units
	id = 42 # an id can be given to delete units later on   divisional_commander_xp = 4 # give the division commander experience on unit creation }
```

Source: Effects Documentation

**相关条目**: delete_unit（Effect）；destroy_unit（Effect）；add_unit_bonus（Effect）；every_unit_leader（Effect）；unit_leader_event（Effect）；random_unit_leader（Effect）；remove_unit_leader（Effect）；clr_unit_leader_flag（Effect）

---

## create_wargoal

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

creates wargoal for country in scope

```pdx
create_wargoal = {
    type = puppet_wargoal_focus
    target = ROOT
}
create_wargoal = {
    type = take_state_focus
    target = PREV
    generator = { 123 321 }
    expire = 90
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: remove_wargoal（Effect）；has_wargoal_against（Trigger）；generate_wargoal_tension（Modifier）；has_war_with_wargoal_against（Trigger）；is_justifying_wargoal_against（Trigger）；generate_wargoal_tension_against（Modifier）

---

## custom_effect_tooltip

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Append an extra tooltip to the effect. The tooltip is a bindable localization .

### Examples

```pdx
custom_effect_tooltip = MY_TOOLTIP # Simple loc key tooltip
```

```pdx
custom_effect_tooltip = {
	localization_key = MY_TOOLTIP # Root look key
	IMPORTANT_QUESTION = { # ID IMPORTANT_QUESTION in MY_TOOLTIP will get value:
		localization_key = MEANING_OF_LIFE # Root loc key in IMPORTANT_QUESTION
		ANSWER = "42" # ID ANSWER in IMPORTANT_QUESTION will get value 42
	}
	JUST_AS_IMPORTANT = OR_NOT # ID JUST_AS_IMPORTANT in MY_TOOLTIP will get value OR_NOT
}
```

Source: Effects Documentation

**相关条目**: custom_override_tooltip（Effect）；custom_trigger_tooltip（Trigger）；effect_tooltip（Effect）；has_custom_difficulty_setting（Trigger）；has_completed_custom_achievement（Trigger）；has_any_custom_difficulty_setting（Trigger）；has_country_custom_difficulty_setting（Trigger）

---

## custom_override_tooltip

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Executes the provided effects but with a custom tooltip surpressing all tooltips from all other effects inside this block.

The custom tooltip is a bindable localization .

### Examples

```pdx
custom_override_tooltip = {
	tooltip = MY_TOOLTIP # Simple loc key tooltip
	<other effects>
}
```

```pdx
custom_override_tooltip = {
	tooltip = {
		localization_key = MY_TOOLTIP # Root look key
		IMPORTANT_QUESTION = { # ID IMPORTANT_QUESTION in MY_TOOLTIP will get value:
			localization_key = MEANING_OF_LIFE # Root loc key in IMPORTANT_QUESTION
			ANSWER = "42" # ID ANSWER in IMPORTANT_QUESTION will get value 42
		}
		JUST_AS_IMPORTANT = OR_NOT # ID JUST_AS_IMPORTANT in MY_TOOLTIP will get value OR_NOT
	}
	<other effects>
}
```

Source: Effects Documentation

**相关条目**: custom_override_tooltip（Trigger）；custom_effect_tooltip（Effect）；custom_trigger_tooltip（Trigger）；add_relation_rule_override（Effect）；remove_relation_rule_override（Effect）；has_custom_difficulty_setting（Trigger）；has_completed_custom_achievement（Trigger）；has_any_custom_difficulty_setting（Trigger）

---

## damage_building

> 路径: Effects
> **支持作用域**: StateCountry
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Damages a building in a targeted state or province.

Example:

```pdx
damage_building = {
	type = industrial_complex
	damage = 2.4
	repair_speed_modifier = -0.5 # repair will be 50% slower until building is fully repaired
}
```

The building can also be specified through tags.

Example:

```pdx
damage_building = {
	tags = facility # can be a single tag or a { }-wrapped list of tags
	damage = 2.4
	repair_speed_modifier = -0.5 # repair will be 50% slower until building is fully repaired
}
```

The above examples will only work in state scope where buildings can be found through the scope state,

and province buildings are recursively found from that state.

You can also manually specify either a state or province:

```pdx
damage_building = {
	type = industrial_complex
	province = 500 # or a variable like var:target_province
	damage = 2.4
}
```

```pdx
damage_building = {
	type = industrial_complex
	state = 35 # or a variable like var:target_state
	damage = 2.4
}
```

If the building is a province building but only a state has been specicied, all provinces in that state will be

searched to find the first matching province building.

Source: Effects Documentation

**相关条目**: damage_units（Effect）；raid_damage_units（Effect）；remove_building（Effect）；set_building_level（Effect）；add_offsite_building（Effect）；add_building_construction（Effect）；modify_building_resources（Effect）；add_extra_state_shared_building_slots（Effect）

---

## damage_units

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

damages units for given conditions. no tooltip generated

```pdx
damage_units = {
	#specify a location
	province = 42
	state = 5
	region = 5
	limit = { always = yes } #you can add a trigger for country check
	damage = 0.5 #if defined will damage both org & str damage with this amount
	org_damage = 0.5
	str_damage = 0.5
	ratio = yes #will damage a ratio damage to total org/str of unit if set
	template = "template_name" #you can limit army templates to damage  army = yes #will damage armies
	navy = yes #will damage navies
}
```

Source: Effects Documentation

**相关条目**: raid_damage_units（Effect）；damage_building（Effect）；delete_units（Effect）；supply_units（Effect）；transfer_units_fraction（Effect）；add_units_to_division_template（Effect）；delete_unit_template_and_units（Effect）；naval_damage_factor（Modifier）

---

## deactivate_advisor

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Dismiss an advisor from their currently occupied role slot

Example:

```pdx
deactivate_advisor = GER_character_token_air_chief
```

Source: Effects Documentation

**相关条目**: deactivate_shine_on_focus（Effect）；activate_advisor（Effect）；add_advisor_role（Effect）；remove_advisor_role（Effect）；set_can_be_fired_in_advisor_role（Effect）；is_advisor（Trigger）；advisor_desc（Localization Formatter）；has_advisor_role（Trigger）

---

## deactivate_shine_on_focus

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: any

Deactivate the shine effect on the focus with the given id. The current focus cannot have it's shine effect removed.

Note that tooltips are only shown in debug mode.

### Example:

```pdx
deactivate_shine_on_focus = GER_prioritize_economic_growth
```

Source: Effects Documentation

**相关条目**: activate_shine_on_focus（Effect）；has_shine_effect_on_focus（Trigger）；deactivate_advisor（Effect）；load_focus_tree（Effect）；unlock_national_focus（Effect）；complete_national_focus（Effect）；uncomplete_national_focus（Effect）；mark_focus_tree_layout_dirty（Effect）

---

## declare_war_on

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

declares war on specified country

```pdx
declare_war_on = {
    target = GER
    type = annex_everything
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: can_declare_war_on（Trigger）；ai_strategy_declare_war（Dynamic Variable）；enemy_declare_war_tension（Modifier）；add_to_war（Effect）；set_border_war（Effect）；add_war_support（Effect）；set_war_support（Effect）；start_civil_war（Effect）

---

## delete_unit

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

delete units of a country. no tooltip is generated. example:

Example:

```pdx
delete_unit = {
	division_template = template_name # can be filtered a specific template
	id = 42 # can be filtered to a given id in create unit effect
	state = 64 # can be filtered by a given state
	disband = yes # default is no. if set to yes the game will refund equipment/manpower
}
```

Source: Effects Documentation

**相关条目**: delete_unit_template_and_units（Effect）；delete_units（Effect）；create_unit（Effect）；destroy_unit（Effect）；add_unit_bonus（Effect）；every_unit_leader（Effect）；unit_leader_event（Effect）；random_unit_leader（Effect）

---

## delete_unit_template_and_units

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Delete a template and its units

Example:

```pdx
delete_unit_template_and_units = {
	division_template = <name>
	disband = no #if yes, will refund equipment/manpower. default is no
}
```

Source: Effects Documentation

**相关条目**: delete_units（Effect）；add_units_to_division_template（Effect）；delete_unit（Effect）；is_unit_template_reserves（Trigger）；has_template_majority_unit（Trigger）；has_template_containing_unit（Trigger）；has_template_ai_majority_unit（Trigger）；damage_units（Effect）

---

## delete_units

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: any

deletes units that uses a specific template :

```pdx
delete_units = {
	division_template = "Template Name"
	disband = no # if yes, equipment will be returned to country equipment. default is no
}
```

Source: Effects Documentation

**相关条目**: delete_unit_template_and_units（Effect）；delete_unit（Effect）；damage_units（Effect）；supply_units（Effect）；raid_damage_units（Effect）；transfer_units_fraction（Effect）；add_units_to_division_template（Effect）；num_units（Trigger）

---

## demote_leader

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Demotes field marshal to general

```pdx
demote_leader = yes
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: party_leader（Effect）；promote_leader（Effect）；set_leader_name（Effect）；every_army_leader（Effect）；every_navy_leader（Effect）；every_unit_leader（Effect）；unit_leader_event（Effect）；create_navy_leader（Effect）

---

## destroy_entity

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

destroys an existing entity

```pdx
destroy_entity = 123 #id
```

Source: Effects Documentation

**相关条目**: destroy_unit（Effect）；destroy_ships（Effect）；create_entity（Effect）；set_entity_scale（Effect）；set_entity_movement（Effect）；set_entity_position（Effect）；set_entity_rotation（Effect）；set_entity_animation（Effect）

---

## destroy_ships

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Destroys ships of specified country and amount

Example:

```pdx
ENG={
	destroy_ships = {
		type=light_cruiser
		count=all #or number
	}
}
```

Source: Effects Documentation

**相关条目**: destroy_unit（Effect）；destroy_entity（Effect）；num_ships（Dynamic Variable）；ships_in_area（Trigger）；num_ships_with_type（Dynamic Variable）；ships_in_state_ports（Trigger）

---

## destroy_unit

> 路径: Effects
> **支持作用域**: Not listed
> **支持目标**: none

destroy currently scoped unit

```pdx
destroy_unit = yes
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: destroy_ships（Effect）；destroy_entity（Effect）；create_unit（Effect）；delete_unit（Effect）；add_unit_bonus（Effect）；every_unit_leader（Effect）；unit_leader_event（Effect）；random_unit_leader（Effect）

---

## diplomatic_relation

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Set up a diplomatic relation between two nations. Example:

```pdx
diplomatic_relation = {
	country = POR #target country
	relation = military_access #type of relation
	active = yes #yes to add relation, no to cancel existing one
}
```

Source: Effects Documentation

**相关条目**: diplomatic_pressure_mission_factor（Modifier）；set_relation_rule（Effect）；add_relation_modifier（Effect）；remove_relation_modifier（Effect）；add_relation_rule_override（Effect）；remove_relation_rule_override（Effect）；has_relation_modifier（Trigger）

---

## dismantle_faction

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

dismantle faction led by the current country

```pdx
dismantle_faction = yes
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: leave_faction（Effect）；add_to_faction（Effect）；create_faction（Effect）；add_faction_goal（Effect）；set_faction_name（Effect）；set_faction_rule（Effect）；set_faction_leader（Effect）；remove_faction_goal（Effect）

---

## divide_temp_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Divides a temp variable by a value, another variable, or a math expression .

`if_zero` specifies the value to assign if the divisor is zero (default is zero).

### Examples

```pdx
divide_temp_variable = { num_dogs = 2 }
```

```pdx
divide_temp_variable = {
	var = num_dogs
	value = 2
	if_zero = 0
}
```

```pdx
divide_temp_variable = {
	num_dogs = { value = num_cats  add = 1 }
}
```

Source: Effects Documentation

**相关条目**: divide_temp_variable（Trigger）；divide_variable（Effect）；set_temp_variable（Effect）；clamp_temp_variable（Effect）；round_temp_variable（Effect）；add_to_temp_variable（Effect）；modulo_temp_variable（Effect）；multiply_temp_variable（Effect）

---

## divide_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Divides a variable by a value, another variable, or a math expression .

### Examples

```pdx
divide_variable = { num_dogs = 2 }
```

```pdx
divide_variable = {
	num_dogs = { value = num_cats  add = 1 }
}
```

Source: Effects Documentation

**相关条目**: divide_temp_variable（Effect）；set_variable（Effect）；clamp_variable（Effect）；clear_variable（Effect）；round_variable（Effect）；add_to_variable（Effect）；modulo_variable（Effect）

---

## division_template

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

add a division template to country

```pdx
division_template = {
    name = "Test"
    is_locked = yes
    division_cap = 3
    division_names_group = USA_INF_01
    priority = 0
    template_counter = 0
    regiments = {
        infantry = { x = 0 y = 0 }
        infantry = { x = 0 y = 1 }
        infantry = { x = 0 y = 2 }
        infantry = { x = 0 y = 3 }
    }
    regimental_support = {
        field_guns = { x = 0 y = 0 }
    }
    support = {
        military_police = { x = 0 y = 0 }
    }
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: change_division_template（Effect）；set_division_template_cap（Effect）；set_division_template_lock（Effect）；clear_division_template_cap（Effect）；add_units_to_division_template（Effect）；create_colonial_division_template（Effect）；country_lock_all_division_template（Effect）；division_has_majority_template（Trigger）

---

## drop_cosmetic_tag

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Drops country cosmetic tag.

Example:

```pdx
INS = { drop_cosmetic_tag }
```

Source: Effects Documentation

**相关条目**: set_cosmetic_tag（Effect）；has_cosmetic_tag（Trigger）；num_nukes_left_to_drop（Trigger）；change_tag_from（Effect）；remove_exile_tag（Effect）；every_country_with_original_tag（Effect）；random_country_with_original_tag（Effect）

---

## effect_tooltip

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

Shows just tooltip of effects

```pdx
effect_tooltip = {
    declare_war_on = {
        target = FRA
    }
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: custom_effect_tooltip（Effect）；show_mio_tooltip（Effect）；show_ideas_tooltip（Effect）；event_option_tooltip（Effect）；character_list_tooltip（Effect）；custom_override_tooltip（Effect）；unlock_decision_tooltip（Effect）；activate_mission_tooltip（Effect）

---

## end_exile

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Ends the exile of of the current scope's country

```pdx
end_exile = yes
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: end_puppet（Effect）；remove_exile_tag（Effect）；is_exile_host（Trigger）；is_hosting_exile（Trigger）；exile_manpower_factor（Modifier）；is_government_in_exile（Trigger）

---

## end_puppet

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Stops specefied country being a puppet of current country

```pdx
end_puppet = GER
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: end_exile（Effect）；puppet（Effect）；release_puppet（Effect）；release_puppet_on_controlled（Effect）；is_puppet（Trigger）；is_puppet_of（Trigger）；puppet_cost_factor（Modifier）

---

## event_option_tooltip

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Shows the tooltip text of an event option in other tooltips(root and from scopes are swapped).

Example:

```pdx
event_option_tooltip = mtg_usa_civil_war_fascists.1.a
```

Source: Effects Documentation

**相关条目**: complete_prototype_reward_option（Effect）；news_event（Effect）；state_event（Effect）；country_event（Effect）；unit_leader_event（Effect）；save_event_target_as（Effect）；operative_leader_event（Effect）；clear_global_event_target（Effect）

---

## every_active_scientist

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Executes children effects on every active scientist (or "random_select_amount" of random character if specified) of the country in scope, that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching character with display_individual_scopes.

ex:

```pdx
GER = {
	every_active_scientist = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		include_invisible = yes # Optional - default = no
		display_individual_scopes = yes # Optional - default = no
		... character scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: random_active_scientist（Effect）；is_active_scientist（Trigger）；all_active_scientist（Trigger）；any_active_scientist（Trigger）；has_active_rule（Trigger）；has_active_mission（Trigger）；has_active_resistance（Trigger）；has_mio_policy_active（Trigger）

---

## every_allied_country

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on every Allied Country different from the one in scope (or `random_select_amount` of random country if specified) that fulfills the `limit` trigger.

`tooltip` can be added to override tooltip title (supports bindable localization ).

By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.

### Example

```pdx
ENG = {
	every_allied_country = {
		tooltip = my_loc_key # Optional bindable localization
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		limit = my_limit_trigger # Optional
		... country scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: random_allied_country（Effect）；all_allied_country（Trigger）；any_allied_country（Trigger）；ai_attitude_allied_weight（Dynamic Variable）；annex_country（Effect）；country_event（Effect）；every_country（Effect）；random_country（Effect）

---

## every_army_leader

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on every Army Leader (or "random_select_amount" of random leader if specified) of the country in scope, that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

ex:

```pdx
GER = {
	every_army_leader = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		include_invisible = yes # Optional - default = no
		... character scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: random_army_leader（Effect）；global_every_army_leader（Effect）；is_army_leader（Trigger）；all_army_leader（Trigger）；any_army_leader（Trigger）；army_leader_cost_factor（Modifier）；army_leader_start_level（Modifier）；assign_army_leader_cp_cost（Modifier）

---

## every_character

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on every Character (or "random_select_amount" of random character if specified) of the country in scope, that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching character with display_individual_scopes.

ex:

```pdx
GER = {
	every_unit_leader = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		include_invisible = yes # Optional - default = no
		display_individual_scopes = yes # Optional - default = no
		... character scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: random_character（Effect）；retire_character（Effect）；promote_character（Effect）；recruit_character（Effect）；clr_character_flag（Effect）；generate_character（Effect）；set_character_flag（Effect）；set_character_name（Effect）

---

## every_collection_element

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Applies arbitrary effects to all elements of a collection. To learn more about collections,

see the documentation in "common/collections"

### General example

```pdx
every_collection_element = {
	input = {
		input = collection_id # This can be a collection name or an inline definition of a collection
		limit = {
			# Trigger - limit effect execution to a subset of elements
		}
	}
	# Effects to be executed
}
```

### Scoped example

```pdx
TAG = { # Some collections require a scope
	every_collection_element = {
		input = {
			input = country:faction_members # for this collection, country scope is required
			limit = {
				# Trigger - limit effect execution to a subset of elements
			}
		}
		# Effects to be executed
	}
}
```

Source: Effects Documentation

**相关条目**: any_collection_element（Trigger）；collection NAME（Collection Input）；collection_size（Trigger）；collection_contains（Trigger）；count_in_collection（Trigger）；all_collection_elements（Trigger）；has_resources_in_collection（Trigger）

---

## every_controlled_state

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on every State controlled by the country in scope (or "random_select_amount" of random state if specified) that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching state with display_individual_scopes.

ex:

```pdx
SOV = {
	every_controlled_state = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... state scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: random_controlled_state（Effect）；random_owned_controlled_state（Effect）；all_controlled_state（Trigger）；any_controlled_state（Trigger）；release_on_controlled（Effect）；release_puppet_on_controlled（Effect）；is_controlled_by（Trigger）；controlled_states（Dynamic Variable）

---

## every_core_state

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on every core State of the country in scope (or "random_select_amount" of random state if specified) that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching state with display_individual_scopes.

ex:

```pdx
SOV = {
	every_core_state = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... state scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: add_state_core（Effect）；random_core_state（Effect）；remove_state_core（Effect）；all_core_state（Trigger）；any_core_state（Trigger）；add_core_of（Effect）；remove_core_of（Effect）；is_core_of（Trigger）

---

## every_country

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Executes children effects on every Country (or "random_select_amount" of random country if specified) that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.

ex:

```pdx
every_country = {
	tooltip = my_loc_key # Optional
	random_select_amount = 3 # Optional
	display_individual_scopes = yes # Optional - default = no
	... country scope effects ...
}
```

Source: Effects Documentation

**相关条目**: annex_country（Effect）；country_event（Effect）；random_country（Effect）；clr_country_flag（Effect）；set_country_flag（Effect）；every_enemy_country（Effect）；every_other_country（Effect）；kill_country_leader（Effect）

---

## every_country_division

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on every Division of the country in scope (or "random_select_amount" of random divisions if specified) that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching division with display_individual_scopes.

ex:

```pdx
SOV = {
	every_country_division = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... division scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: random_country_division（Effect）；country_lock_all_division_template（Effect）；any_country_division（Trigger）；division_template（Effect）；every_state_division（Effect）；random_state_division（Effect）；change_division_template（Effect）；reseed_division_commander（Effect）

---

## every_country_with_original_tag

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on a all countries with original tag (or "random_select_amount" of random country if specified) that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.

ex:

```pdx
every_country_with_original_tag = {
	original_tag_to_check = ENG # the effect will only run on countries that has this original tag
	tooltip = my_loc_key # Optional
	random_select_amount = 3 # Optional
	display_individual_scopes = yes # Optional - default = no
	... country scope effects ...
}
```

Source: Effects Documentation

**相关条目**: random_country_with_original_tag（Effect）；all_country_with_original_tag（Trigger）；any_country_with_original_tag（Trigger）；any_country_with_original_tag_of（Trigger）；any_other_country_with_original_tag_of（Trigger）；is_leading_volunteer_group_with_original_country（Trigger）；original_tag（Trigger）

---

## every_enemy_country

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on every enemy Country of the country in scope (or "random_select_amount" of random country if specified) that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.

ex:

```pdx
SOV = {
	every_enemy_country = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... country scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: random_enemy_country（Effect）；all_enemy_country（Trigger）；any_enemy_country（Trigger）；enemy_attrition（Modifier）；enemy_local_supplies（Modifier）；enemy_army_speed_factor（Modifier）；has_enemy_naval_control（Trigger）；enemy_declare_war_tension（Modifier）

---

## every_faction_member

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on every faction member of the country's faction in scope (if country does not have a faction it will only work on itself) (or "random_select_amount" of random country if specified) that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.

ex:

```pdx
SOV = {
	every_faction_member = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... country scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: set_faction_member_upgrade_min（Effect）；leave_faction（Effect）；add_to_faction（Effect）；create_faction（Effect）；add_faction_goal（Effect）；set_faction_name（Effect）；set_faction_rule（Effect）；dismantle_faction（Effect）

---

## every_military_industrial_organization

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on every Military Industrial Organisation (or "random_select_amount" of random MIOs if specified) of the country in scope, that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching MIO with display_individual_scopes.

ex:

```pdx
GER = {
	every_military_industrial_organization = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		include_invisible = yes # Optional - default = no
		display_individual_scopes = yes # Optional - default = no
		... MIO scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: random_military_industrial_organization（Effect）；unlock_military_industrial_organization_tooltip（Effect）；is_military_industrial_organization（Trigger）；all_military_industrial_organization（Trigger）；any_military_industrial_organization（Trigger）；has_military_industrial_organization（Trigger）；military_industrial_organization_funds_gain（Modifier）；military_industrial_organization_policy_cost（Modifier）

---

## every_navy_leader

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on every Navy Leader (or "random_select_amount" of random leader if specified) of the country in scope, that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching unit leader with display_individual_scopes.

ex:

```pdx
GER = {
	every_navy_leader = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		include_invisible = yes # Optional - default = no
		display_individual_scopes = yes # Optional - default = no
		... character scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: create_navy_leader（Effect）；random_navy_leader（Effect）；is_navy_leader（Trigger）；all_navy_leader（Trigger）；any_navy_leader（Trigger）；navy_leader_cost_factor（Modifier）；navy_leader_start_level（Modifier）；assign_navy_leader_cp_cost（Modifier）

---

## every_neighbor_country

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on every neighbor Country of the country in scope (or "random_select_amount" of random country if specified) that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.

ex:

```pdx
SOV = {
	every_neighbor_country = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... country scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: random_neighbor_country（Effect）；all_neighbor_country（Trigger）；any_neighbor_country（Trigger）；any_home_area_neighbor_country（Trigger）；every_neighbor_state（Effect）；random_neighbor_state（Effect）；is_neighbor_of（Trigger）；all_neighbor_state（Trigger）

---

## every_neighbor_state

> 路径: Effects
> **支持作用域**: State
> **支持目标**: none

Executes children effects on every State neighboring the state in scope (or "random_select_amount" of random state if specified) that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching state with display_individual_scopes.

ex:

```pdx
42 = {
	every_neighbor_state = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... state scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: random_neighbor_state（Effect）；all_neighbor_state（Trigger）；any_neighbor_state（Trigger）；every_neighbor_country（Effect）；random_neighbor_country（Effect）；is_neighbor_of（Trigger）；all_neighbor_country（Trigger）；any_neighbor_country（Trigger）

---

## every_occupied_country

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on every occupied Country by the country in scope (or "random_select_amount" of random country if specified) that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.

ex:

```pdx
SOV = {
	every_occupied_country = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... country scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: random_occupied_country（Effect）；all_occupied_country（Trigger）；any_occupied_country（Trigger）；occupied_country_tag（Trigger）；occupied_countries（Dynamic Variable）；num_occupied_states（Trigger）；occupied_operative_recruitment_chance（Modifier）

---

## every_operative

> 路径: Effects
> **支持作用域**: CountryOperation
> **支持目标**: none

Executes children effects on every operative (or "random_select_amount" of random operatives if specified) that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching operative with display_individual_scopes.

ex:

```pdx
GER = {
	every_operative = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... character scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: free_operative（Effect）；kill_operative（Effect）；turn_operative（Effect）；random_operative（Effect）；capture_operative（Effect）；free_random_operative（Effect）；harm_operative_leader（Effect）；operative_leader_event（Effect）

---

## every_other_country

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on every Country different from the one in scope (or "random_select_amount" of random country if specified) that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.

ex:

```pdx
SOV = {
	every_other_country = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... country scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: random_other_country（Effect）；all_other_country（Trigger）；any_other_country（Trigger）；any_other_country_of（Trigger）；any_other_country_with_original_tag_of（Trigger）；total_constructed_other（Dynamic Variable）；can_guarantee_other_ideologies（Modifier）；annex_country（Effect）

---

## every_owned_state

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on every State owned by the country in scope (or "random_select_amount" of random state if specified) that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching state with display_individual_scopes.

ex:

```pdx
SOV = {
	every_owned_state = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... state scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: random_owned_state（Effect）；random_owned_controlled_state（Effect）；all_owned_state（Trigger）；any_owned_state（Trigger）；is_owned_by（Trigger）；owned_states（Dynamic Variable）；neighbors_owned（Dynamic Variable）

---

## every_possible_country

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Executes children effects on every Country (or "random_select_amount" of random country if specified) that fulfills the "limit" trigger.

Difference with every_country is that it includes countries not yet present on the map.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.

ex:

```pdx
every_possible_country = {
	tooltip = my_loc_key # Optional
	random_select_amount = 3 # Optional
	display_individual_scopes = yes # Optional - default = no
	... country scope effects ...
}
```

Source: Effects Documentation

**相关条目**: game all_possible_countries（Collection Input）；annex_country（Effect）；country_event（Effect）；every_country（Effect）；random_country（Effect）；clr_country_flag（Effect）；set_country_flag（Effect）；every_enemy_country（Effect）

---

## every_purchase_contract

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Executes children effects on every purchase contract (or "random_select_amount" of random purchase contracts if specified) of the country in scope, that fulfills the "limit" trigger.

tooltip = key need to be added to override the tooltip title.

By default the effects are only displayed once, you may display them for each matching purchase contract with display_individual_scopes.

ex:

```pdx
GER = {
	every_military_industrial_organization = {
		limit = { ... contract scope triggers ... }
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... Purchase Contract scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: cancel_purchase_contract（Effect）；create_purchase_contract（Effect）；random_purchase_contract（Effect）；PurchaseContract（Localization Object）；any_purchase_contract（Trigger）；contract_contains_equipment（Trigger）；license_purchase_cost（Modifier）；all_purchase_contracts（Trigger）

---

## every_scientist

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Executes children effects on every scientist (or "random_select_amount" of random character if specified) of the country in scope, that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching character with display_individual_scopes.

ex:

```pdx
GER = {
	every_scientist = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		include_invisible = yes # Optional - default = no
		display_individual_scopes = yes # Optional - default = no
		... character scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: add_scientist_xp（Effect）；random_scientist（Effect）；add_scientist_role（Effect）；add_scientist_level（Effect）；add_scientist_trait（Effect）；remove_scientist_role（Effect）；every_active_scientist（Effect）；random_active_scientist（Effect）

---

## every_state

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Executes children effects on every State (or "random_select_amount" of random state if specified) that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching state with display_individual_scopes.

ex:

```pdx
every_state = {
	tooltip = my_loc_key # Optional
	random_select_amount = 3 # Optional
	display_individual_scopes = yes # Optional - default = no
	... state scope effects ...
}
```

Source: Effects Documentation

**相关条目**: goto_state（Effect）；state_event（Effect）；random_state（Effect）；add_state_core（Effect）；clr_state_flag（Effect）；set_state_flag（Effect）；set_state_name（Effect）；transfer_state（Effect）

---

## every_state_division

> 路径: Effects
> **支持作用域**: State
> **支持目标**: CAPITAL

Executes children effects on every Division currently in the state in scope (or "random_select_amount" of random divisions if specified) that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching division with display_individual_scopes.

ex:

```pdx
SOV = {
	every_state_division = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... division scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: random_state_division（Effect）；any_state_division（Trigger）；division_template（Effect）；every_country_division（Effect）；random_country_division（Effect）；change_division_template（Effect）；reseed_division_commander（Effect）；set_division_template_cap（Effect）

---

## every_subject_country

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on every subject Country of the country in scope (or "random_select_amount" of random country if specified) that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.

ex:

```pdx
SOV = {
	every_subject_country = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... country scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: random_subject_country（Effect）；any_subject_country（Trigger）；is_subject（Trigger）；has_subject（Trigger）；is_subject_of（Trigger）；all_subject_countries（Trigger）；annex_subject_cost_factor（Modifier）；autonomy_gain_ll_to_subject（Modifier）

---

## every_unit_leader

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on every Unit Leader (or "random_select_amount" of random leader if specified) of the country in scope, that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching unit leader with display_individual_scopes.

ex:

```pdx
GER = {
	every_unit_leader = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		include_invisible = yes # Optional - default = no
		display_individual_scopes = yes # Optional - default = no
		... character scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: unit_leader_event（Effect）；random_unit_leader（Effect）；remove_unit_leader（Effect）；clr_unit_leader_flag（Effect）；set_unit_leader_flag（Effect）；add_unit_leader_trait（Effect）；modify_unit_leader_flag（Effect）；remove_unit_leader_role（Effect）

---

## execute_operation_coordinated_strike

> 路径: Effects
> **支持作用域**: Operation
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Special effect for executing the Coordinated Strike Operation. amount determines how often the simulation is run

```pdx
execute_operation_coordinated_strike = {
    amount = 12
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: port_strike（Modifier）；naval_strike（Modifier）；naval_strike_attack_factor（Modifier）；naval_strike_agility_factor（Modifier）；naval_strike_targetting_factor（Modifier）；strike_force_movement_org_loss（Modifier）；add_operation_token（Effect）；remove_operation_token（Effect）

---

## finalize_border_war

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

finalizes border war between two states, wins or cancels it

```pdx
finalize_border_war = {
    attacker_win = yes
    attacker = 527
    defender = 408
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: set_border_war（Effect）；start_border_war（Effect）；cancel_border_war（Effect）；set_border_war_data（Effect）；is_border_war（Trigger）；has_border_war（Trigger）；has_border_war_with（Trigger）；has_border_war_between（Trigger）

---

## find_highest_in_array

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

Runs a loop on for each element of an array, finds the highest value and stores result in temp variables

Example:

```pdx
find_highest_in_array = {
	array = array_name
	value = value_name #optional (default 'v') highest value in array will be stored in this temp variable
	index = index_name #optional (default 'i') index of highest value in array will be stored in this temp variable
}
```

Source: Effects Documentation

**相关条目**: find_highest_in_array（Trigger）；find_lowest_in_array（Effect）；get_highest_scored_country（Effect）；get_highest_scored_country_temp（Effect）；highest_party_ideology（Dynamic Variable）；highest_party_popularity（Dynamic Variable）

---

## find_lowest_in_array

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

Runs a loop on for each element of an array, finds the lowest value and stores result in temp variables

Example:

```pdx
find_lowest_in_array = {
	array = array_name
	value = value_name #optional (default 'v') lowest value in array will be stored in this temp variable
	index = index_name #optional (default 'i') index of lowest value in array will be stored in this temp variable
}
```

Source: Effects Documentation

**相关条目**: find_lowest_in_array（Trigger）；find_highest_in_array（Effect）；clear_array（Effect）；add_to_array（Effect）；resize_array（Effect）；clear_temp_array（Effect）；add_to_temp_array（Effect）

---

## for_each_loop

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

Runs a loop on for each element of an array

Example:

```pdx
for_each_loop = {
	array = array_name
	value = value_name #optional (default 'v') current value in array will be stored in this temp variable
	index = index_name #optional (default 'i') current index in array will be stored in this temp variable
	break = break_name #optional (default 'break') set this temp variable to non zero to break the loop
	#effect 1
	#effect 2 ...
}
```

Source: Effects Documentation

**相关条目**: for_each_scope_loop（Effect）；for_loop_effect（Effect）；while_loop_effect（Effect）

---

## for_each_scope_loop

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

Runs a loop on for each element of an array and changes scope to current element in each iteration

Example:

```pdx
for_each_scope_loop = {
	array = array_name
	break = break_name #optional (default 'break') set this temp variable to non zero to break the loop
	tooltip = loc #if defined, the effect will output a tooltip for sub effects using this localization as title
	#effect 1
	#effect 2 ...
}
```

Source: Effects Documentation

**相关条目**: for_each_loop（Effect）；for_loop_effect（Effect）；while_loop_effect（Effect）；random_scope_in_array（Effect）；Scope（Localization Object）；game scope（Collection Input）；scope_exists（Trigger）

---

## for_loop_effect

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

Runs a same effects through a loop. example will run the effects for value_name = -3, 0, 3, 6, 9 and then terminate

Example:

```pdx
for_loop_effect = {
	start = -3 (default 0) start value of loop
	end = 10 (default 0) end value of loop
	compare = less_than_or_equals (default less_than) comparison type between start and end val
	add = 3 (default 1) value to add to current value after each iteration
	value = value_name #optional (default 'v') current value of iteration will be stored in this temp variable
	break = break_name #optional (default 'break') set this temp variable to non zero to break the loop
	#effect 1
	#effect 2 ...
}
```

Source: Effects Documentation

**相关条目**: while_loop_effect（Effect）；for_each_loop（Effect）；for_each_scope_loop（Effect）；meta_effect（Effect）；sound_effect（Effect）；hidden_effect（Effect）；effect_tooltip（Effect）；scoped_sound_effect（Effect）

---

## force_disable_resistance

> 路径: Effects
> **支持作用域**: State
> **支持目标**: any

force disables resistance for scoped state. :

```pdx
force_disable_resistance = GER # same as occupier = GER
```

```pdx
force_disable_resistance = {
	clear = no #if yes, will clear previously disabled resistance
	occupier = GER #if set, the resistance will be disabled when the occupier is GER
	occupied = ENG #if set, the resistance will be disabled if the occupier country is target
}
```

Source: Effects Documentation

**相关条目**: force_enable_resistance（Effect）；disable_strategic_redeployment（Modifier）；disable_strategic_redeployment_for_controller（Modifier）；force_update_map_mode（Effect）；force_update_dynamic_modifier（Effect）；force_operative_leader_into_hiding（Effect）；set_division_force_allow_recruiting（Effect）；has_deployed_air_force_size（Trigger）

---

## force_enable_resistance

> 路径: Effects
> **支持作用域**: State
> **支持目标**: any

force enables resistance for scoped state. the resistance will be active even if other conditions doesn't satisfy (even if it is core or resistance check trigger is false) :

```pdx
force_enable_resistance = GER # same as occupier = GER
```

```pdx
force_enable_resistance = {
	clear = no #if yes, will clear previously set resistance
	occupier = GER #if set, the resistance will be enabled when the occupier is GER
	occupied = ENG #if set, the resistance will be enabled if the occupier country is target
}
```

Source: Effects Documentation

**相关条目**: force_disable_resistance（Effect）；force_update_map_mode（Effect）；force_update_dynamic_modifier（Effect）；force_operative_leader_into_hiding（Effect）；set_division_force_allow_recruiting（Effect）；has_deployed_air_force_size（Trigger）；strike_force_movement_org_loss（Modifier）；ai_strategy_force_defend_ally_borders（Dynamic Variable）

---

## force_operative_leader_into_hiding

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Force an operative into hiding, preventing him from performing mission. The specified values is subject to modifiers

```pdx
force_operative_leader_into_hiding = 12
```

Source: Effects Documentation

**相关条目**: own_operative_forced_into_hiding_time_factor（Modifier）；enemy_operative_forced_into_hiding_time_factor（Modifier）；own_forced_into_hiding_time_factor（Dynamic Variable）；harm_operative_leader（Effect）；operative_leader_event（Effect）；create_operative_leader（Effect）；all_operative_leader（Trigger）；any_operative_leader（Trigger）

---

## force_update_dynamic_modifier

> 路径: Effects
> **支持作用域**: StateCountryCharacterSpecial Project
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

updates the modifiers in current scope (use if you don't want to wait for daily update to update them):

```pdx
force_update_dynamic_modifier = yes
```

Source: Effects Documentation

**相关条目**: force_update_map_mode（Effect）；add_dynamic_modifier（Effect）；remove_dynamic_modifier（Effect）；has_dynamic_modifier（Trigger）；create_dynamic_country（Effect）；reserve_dynamic_country（Effect）；is_dynamic_country（Trigger）；force_enable_resistance（Effect）

---

## force_update_map_mode

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

force rebuilds map mode. no tooltip generated.

```pdx
force_update_map_mode = {
	limit = { always = yes } # limit to check against player
	mapmode = scripted_map_mode_name
```

Source: Effects Documentation

**相关条目**: force_update_dynamic_modifier（Effect）；force_enable_resistance（Effect）；force_disable_resistance（Effect）；force_operative_leader_into_hiding（Effect）；set_division_force_allow_recruiting（Effect）；has_deployed_air_force_size（Trigger）；strike_force_movement_org_loss（Modifier）；ai_strategy_force_defend_ally_borders（Dynamic Variable）

---

## free_operative

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: THISROOTPREVFROM

Free an operative

Can be used from a scope and a target that is either a country or a unit leader.

```pdx
GER = { free_operative = PREV } # where PREV is an operative (unit leader)
```

```pdx
free_operative = { captured_by = GER } # where the scope is an unit leader
```

Source: Effects Documentation

**相关条目**: free_random_operative（Effect）；num_free_operative_slots（Trigger）；free_building_slots（Trigger）；industry_free_repair_factor（Modifier）；kill_operative（Effect）；turn_operative（Effect）；every_operative（Effect）

---

## free_random_operative

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: any

Free a random captured operative of a certain tag by a certain tag

Can be used from a country scope of the operative in question.

`all` is optional, default value is no - if set to yes it will free all operatives captured by the target country

```pdx
GER = { free_random_operative = { all = yes captured_by = ENG } }
```

Source: Effects Documentation

**相关条目**: free_operative（Effect）；num_free_operative_slots（Trigger）；free_building_slots（Trigger）；industry_free_repair_factor（Modifier）；kill_operative（Effect）；turn_operative（Effect）；every_operative（Effect）

---

## gain_xp

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: any

Grant experience to the scoped in unit leader. Cannot be used to remove experience.

The unit leader is promoted to the next skill level if applicable.

Example:

```pdx
gain_xp = 5
```

Source: Effects Documentation

**相关条目**: add_mio_funds_gain_factor（Effect）；set_mio_funds_gain_factor（Effect）；fuel_gain（Modifier）；autonomy_gain（Modifier）；base_fuel_gain（Modifier）；compliance_gain（Modifier）；fuel_gain_factor（Modifier）；command_power_gain（Modifier）

---

## generate_character

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: any

Generates a character. Use in every_country in order to generates one copy of the character per country satisfying the limit conditions.

```pdx
every_country = {
	limit = { OR = { original_tag = KOR original_tag = SER original_tag = ICE } }
	generate_character = { #create + recruit
		token_base = army_chief_defensive_1 # mandatory, character token will be token_base
		name = "Character's Name" # optional, no name provided means random name for each generated character
		# then whatever you would put when writing character
		advisor = {
			idea_token = ac # full idea token will be token_base_idea_token (to ensure unicity). optional, slot will be used if missing.
			slot = army_chief
			allowed = { original_tag = PREV }
			traits = { army_chief_defensive_1 }
		}
	}
}
```

Source: Effects Documentation

**相关条目**: generate_scientist_character（Effect）；generate_wargoal_tension（Modifier）；generate_wargoal_tension_against（Modifier）；every_character（Effect）；random_character（Effect）；retire_character（Effect）；promote_character（Effect）；recruit_character（Effect）

---

## generate_scientist_character

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Generate a new character with a scientist role and recruit it in the country in scope.

Examples:

```pdx
SOV = {
	generate_scientist_character = {
		portrait = GFX_portrait # optional - random portrait by default
		portrait_tag_override = CHI # optional - accepts variable and keyword - only relevant if using random portrait - by default use country in scope
		gender = male / female # optional - by default random gender
		skills = {
			# optional array
			# same format as in scientist role in character DB
			# by default all skills are at 1
			specialization_token = 2
		}
		traits = { trait_token } # optional array
	}
}
```

Source: Effects Documentation

**相关条目**: generate_character（Effect）；generate_wargoal_tension（Modifier）；generate_wargoal_tension_against（Modifier）；every_character（Effect）；random_character（Effect）；retire_character（Effect）；promote_character（Effect）；recruit_character（Effect）

---

## get_highest_scored_country

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

calculates the highest scored country that is defined in a country scorer and sets it to a temp variable. Example:

```pdx
get_highest_scored_country = {
	scorer = scorer_id
	var = var_name # temp variable name that the result will be stored. default is highest_scored_country
}
```

Source: Effects Documentation

**相关条目**: get_highest_scored_country_temp（Effect）；get_sorted_scored_countries（Effect）；get_sorted_scored_countries_temp（Effect）；find_highest_in_array（Effect）；highest_party_ideology（Dynamic Variable）

---

## get_highest_scored_country_temp

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

calculates the highest scored country that is defined in a country scorer and sets it to a variable. Example:

```pdx
get_highest_scored_country_temp = {
	scorer = scorer_id
	var = var_name # variable name that the result will be stored. default is highest_scored_country
}
```

Source: Effects Documentation

**相关条目**: get_highest_scored_country_temp（Trigger）；get_highest_scored_country（Effect）；get_sorted_scored_countries_temp（Effect）；get_sorted_scored_countries（Effect）；find_highest_in_array（Effect）；highest_party_ideology（Dynamic Variable）

---

## get_sorted_scored_countries

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

calculates & sorts all countries in a country scorer and stores them and their scores in arrays. Example:

```pdx
get_sorted_scored_countries = {
	scorer = scorer_id # id that is used in country scorer  array = array_name # a name to store sorted countries as an array (default to sorted_country_list)
	scores = array_name # corresponding score array for countries stored in array (default to country_list_scores)
}
```

Source: Effects Documentation

**相关条目**: get_sorted_scored_countries_temp（Effect）；get_highest_scored_country（Effect）；get_highest_scored_country_temp（Effect）；countries（Dynamic Variable）；core_countries（Dynamic Variable）；game all_countries（Collection Input）

---

## get_sorted_scored_countries_temp

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

calculates & sorts all countries in a country scorer and stores them and their scores in temp arrays. Example:

```pdx
get_sorted_scored_countries_temp = {
	scorer = scorer_id # id that is used in country scorer  array = array_name # a name to store sorted countries as a temp array (default to sorted_country_list)
	scores = array_name # corresponding score temp array for countries stored in array (default to country_list_scores)
}
```

Source: Effects Documentation

**相关条目**: get_sorted_scored_countries_temp（Trigger）；get_sorted_scored_countries（Effect）；get_highest_scored_country_temp（Effect）；get_highest_scored_country（Effect）；countries（Dynamic Variable）；core_countries（Dynamic Variable）；game all_countries（Collection Input）

---

## get_supply_vehicles

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

sets a variable to the number of supply vehicles in stockpile or that are needed. example

```pdx
get_supply_vehicles = {
	var = num_vehicles #variable to set
	type = truck #can be truck or train
	need = yes #default no. If yes, gets the number of needed vehicles
}
```

Source: Effects Documentation

**相关条目**: get_supply_vehicles_temp（Effect）；supply_units（Effect）；supply_factor（Modifier）；no_supply_grace（Modifier）；supply_node_range（Modifier）；num_of_supply_nodes（Trigger）

---

## get_supply_vehicles_temp

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

sets a temp variable to the number of supply vehicles in stockpile or that are needed. example

```pdx
get_supply_vehicles_temp = {
	var = num_vehicles #variable to set
	type = truck #can be truck or train
	need = yes #default no. If yes, gets the number of needed vehicles
}
```

Source: Effects Documentation

**相关条目**: get_supply_vehicles_temp（Trigger）；get_supply_vehicles（Effect）；supply_units（Effect）；clear_temp_array（Effect）；add_to_temp_array（Effect）；resize_temp_array（Effect）；set_temp_variable（Effect）；clamp_temp_variable（Effect）

---

## give_guarantee

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

guarantees specified country

```pdx
give_guarantee = GER
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: give_market_access（Effect）；give_military_access（Effect）；give_resource_rights（Effect）；guarantee_cost（Modifier）；guarantee_tension（Modifier）；can_guarantee_other_ideologies（Modifier）

---

## give_market_access

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Gives market access to the specified country.

Example:

```pdx
FRA =  {
	give_market_access = BRA  # France and Brazil will now have market access to each other
}
```

Source: Effects Documentation

**相关条目**: give_military_access（Effect）；has_market_access_with（Trigger）；give_guarantee（Effect）；give_resource_rights（Effect）；has_military_access_to（Trigger）；gives_military_access_to（Trigger）

---

## give_military_access

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

gives military access to the specified country

```pdx
give_military_access = GER
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: give_market_access（Effect）；has_military_access_to（Trigger）；gives_military_access_to（Trigger）；give_guarantee（Effect）；give_resource_rights（Effect）；has_market_access_with（Trigger）；set_faction_military_unlocked（Effect）；every_military_industrial_organization（Effect）

---

## give_resource_rights

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Gives rights to take resources from specified state.

```pdx
give_resource_rights = {
	receiver = <TAG> # accepts keyword or variable
	state = <id> # accepts keyword or variable
	resources = {<Resource Name>} # [optional] If provided, only gives rights to the prodived resources.
	If not provided gives rights to all resources in the states.
}
```

Source: Effects Documentation

**相关条目**: remove_resource_rights（Effect）；give_guarantee（Effect）；give_market_access（Effect）；give_military_access（Effect）；has_resources_rights（Trigger）；add_resource（Effect）；resource（Dynamic Variable）

---

## global_every_army_leader

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on every Army Leader (or "random_select_amount" of random leader if specified) for EVERY COUNTRY, that fulfills the "limit" trigger.

Better to use every_army_leader if you know the country to search in.

tooltip=key can be added to override tooltip title.

By default the effects are only displayed once, you may display them for each matching unit leader with display_individual_scopes.

```pdx
global_every_army_leader = {
	tooltip = my_loc_key # Optional
	random_select_amount = 3 # Optional
	include_invisible = yes # Optional - default = no
	display_individual_scopes = yes # Optional - default = no
	... character scope effects ...
}
```

Source: Effects Documentation

**相关条目**: every_army_leader（Effect）；random_army_leader（Effect）；is_army_leader（Trigger）；all_army_leader（Trigger）；any_army_leader（Trigger）；army_leader_cost_factor（Modifier）；army_leader_start_level（Modifier）；assign_army_leader_cp_cost（Modifier）

---

## goto_province

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Goes to stated province.

```pdx
goto_province = 325
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: goto_state（Effect）；set_province_name（Effect）；reset_province_name（Effect）；add_province_modifier（Effect）；set_province_controller（Effect）；remove_province_modifier（Effect）；strategic_province_location（Effect）；set_state_province_controller（Effect）

---

## goto_state

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Goes to stated state.

```pdx
goto_state = 1
goto_state = var:some_state
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: goto_province（Effect）；every_state（Effect）；state_event（Effect）；random_state（Effect）；add_state_core（Effect）；clr_state_flag（Effect）；set_state_flag（Effect）；set_state_name（Effect）

---

## harm_operative_leader

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Harm an operative. The specified value is subject to modifiers.

```pdx
harm_operative_leader = 12
```

Source: Effects Documentation

**相关条目**: operative_leader_event（Effect）；create_operative_leader（Effect）；force_operative_leader_into_hiding（Effect）；all_operative_leader（Trigger）；any_operative_leader（Trigger）；operative_leader_mission（Trigger）；operative_leader_operation（Trigger）；free_operative（Effect）

---

## hidden_effect

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Effect not shown in tooltips

Source: Effects Documentation

**相关条目**: hidden_trigger（Trigger）；meta_effect（Effect）；sound_effect（Effect）；effect_tooltip（Effect）；for_loop_effect（Effect）；while_loop_effect（Effect）；scoped_sound_effect（Effect）；custom_effect_tooltip（Effect）

---

## hold_election

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Immediately holds an election in the target country

```pdx
hold_election = ROOT
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: days_until_next_election（Dynamic Variable）

---

## if

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

a conditional effect

Source: Effects Documentation

**相关条目**: if（Trigger）

---

## inherit_technology

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Copies over technology state from target

```pdx
inherit_technology = CAN
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: set_technology（Effect）；mark_technology_tree_layout_dirty（Effect）；technology（Dynamic Variable）；is_researching_technology（Trigger）

---

## injure_scientist_for_days

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Injure a scientist for x amount of days to a scientist character in scope.

ex:

```pdx
my_character = {
	injure_scientist_for_days = 12
}
```

Source: Effects Documentation

**相关条目**: add_days_remove（Effect）；add_days_mission_timeout（Effect）；num_days（Dynamic Variable）；days_mission_timeout（Dynamic Variable）；days_decision_timeout（Dynamic Variable）；air_invasion_prep_days（Modifier）；days_since_capitulated（Trigger）

---

## kill_country_leader

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

kills a country leader and removes him completely, making the next in line the new party and country leader

```pdx
kill_country_leader = yes
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: kill_ideology_leader（Effect）；kill_operative（Effect）；create_country_leader（Effect）；retire_country_leader（Effect）；add_country_leader_role（Effect）；set_country_leader_name（Effect）；add_country_leader_trait（Effect）；remove_country_leader_role（Effect）

---

## kill_ideology_leader

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

removes a ideology leader as leader of his party, making the next in line the new party leader

```pdx
kill_ideology_leader = communism
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: kill_country_leader（Effect）；retire_ideology_leader（Effect）；set_country_leader_ideology（Effect）；has_country_leader_ideology（Trigger）；kill_operative（Effect）；has_ideology（Trigger）；ideology_groups（Dynamic Variable）；has_ideology_group（Trigger）

---

## kill_operative

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: THISROOTPREVFROM

Kills an operative. This will temporarily lock the slot they occupy

Examples:

```pdx
GER = {
	kill_operative = PREV  # where PREV is an operative (unit leader)
	# or
	kill_operative = {
		operative = PREV
	}
}
```

```pdx
kill_operative = { killed_by = GER } # where the scope is an unit leader
```

Source: Effects Documentation

**相关条目**: kill_country_leader（Effect）；kill_ideology_leader（Effect）；free_operative（Effect）；turn_operative（Effect）；every_operative（Effect）；random_operative（Effect）；capture_operative（Effect）；free_random_operative（Effect）

---

## launch_nuke

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

launch nuke at a state. usage :

```pdx
launch_nuke = {
	provinve = 42 #will nuke this province if specified
	state = 42 #use either province or state. if state is used it will prefer enemies first while picking a province to nuke. otherwise it will pick one of the neutrals
	controller = GER #if state and controller is specified, the effect will pick a province that is controlled by this tag
	use_nuke = yes #will consume nuke if specified
	nuke_type = nuclear_bomb # type of nuke to use (e.g. nuclear_bomb, thermonuclear_bomb etc.)
}
```

Source: Effects Documentation

---

## leave_faction

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Country leaves the faction

```pdx
leave_faction = yes
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_to_faction（Effect）；create_faction（Effect）；add_faction_goal（Effect）；set_faction_name（Effect）；set_faction_rule（Effect）；dismantle_faction（Effect）；set_faction_leader（Effect）；remove_faction_goal（Effect）

---

## load_focus_tree

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Sets what focus tree a country uses, retains finished shared focuses. Parameters:

- `keep_completed`: if set to yes (default no), then all completed focuses in the previous focus tree that exists in

the new focus tree will be kept as completed.

- `copy_completed_from` if is set to a valid country, then all completed focuses from that country will be marked as completed

in the new focus tree.

### Examples

```pdx
load_focus_tree = {
	tree = persian_focus_tree
	copy_completed_from = PER
}
```

Source: Effects Documentation

**相关条目**: mark_focus_tree_layout_dirty（Effect）；has_focus_tree（Trigger）；load_oob（Effect）；select_tech_tree_icon_origin（Effect）；mark_technology_tree_layout_dirty（Effect）；unlock_national_focus（Effect）；activate_shine_on_focus（Effect）；complete_national_focus（Effect）

---

## load_oob

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Immediately loads an Order of Battle (OOB) file.

Example:

```pdx
load_oob = "ENG_1936"
```

Source: Effects Documentation

**相关条目**: load_focus_tree（Effect）；set_oob（Effect）；set_air_oob（Effect）；set_keyed_oob（Effect）；set_naval_oob（Effect）

---

## log

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Print message to game.log, console (if visible) and history logger (if running. you can use category|log to specify a category), Can be localized

```pdx
log = "myVariable: [?myVariable]"
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: log（Trigger）

---

## mark_focus_tree_layout_dirty

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: any

Forces the refresh of the tree layout for the scoped country

```pdx
mark_focus_tree_layout_dirty = yes
```

Source: Effects Documentation

**相关条目**: mark_technology_tree_layout_dirty（Effect）；load_focus_tree（Effect）；has_focus_tree（Trigger）；select_tech_tree_icon_origin（Effect）；unlock_national_focus（Effect）；activate_shine_on_focus（Effect）；complete_national_focus（Effect）；deactivate_shine_on_focus（Effect）

---

## mark_technology_tree_layout_dirty

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: any

Forces the refresh of the hidden technologies for the scoped country

```pdx
mark_technology_tree_layout_dirty = yes
```

Source: Effects Documentation

**相关条目**: mark_focus_tree_layout_dirty（Effect）；set_technology（Effect）；inherit_technology（Effect）；load_focus_tree（Effect）；select_tech_tree_icon_origin（Effect）；technology（Dynamic Variable）；is_researching_technology（Trigger）；has_focus_tree（Trigger）

---

## meta_effect

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

meta effects can be used for building effects from strings and running them. following example will give Germany 42 pp:

```pdx
meta_effect = {
	text = {
		[COUNTRY] = {
			add_political_power = [POW]
		}
	}
	COUNTRY = "GER"
	POW = 42
	debug = no #set to yes if you want to see what game actually executes
}
```

Source: Effects Documentation

**相关条目**: meta_trigger（Trigger）；sound_effect（Effect）；hidden_effect（Effect）；effect_tooltip（Effect）；for_loop_effect（Effect）；while_loop_effect（Effect）；scoped_sound_effect（Effect）；custom_effect_tooltip（Effect）

---

## modify_building_resources

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Modifies resource output of specific building for this country only

Example:

```pdx
modify_building_resources = {
	building = radar_station
	resource = oil
	amount = 2
}
```

Source: Effects Documentation

**相关条目**: local_resources（Modifier）；has_resources_amount（Trigger）；has_resources_rights（Trigger）；local_resources_factor（Modifier）；state_resources_factor（Modifier）；has_resources_in_country（Trigger）；has_resources_in_collection（Trigger）；resources_to_overlord_factor（Modifier）

---

## modify_character_flag

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

modify character flag. Only modifies if flag already exists.

Example:

```pdx
_modify_character_flag_ = { flag = <name> value = <number> }
```

Source: Effects Documentation

**相关条目**: clr_character_flag（Effect）；set_character_flag（Effect）；has_character_flag（Trigger）；every_character（Effect）；random_character（Effect）；retire_character（Effect）；promote_character（Effect）；recruit_character（Effect）

---

## modify_country_flag

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

modify country flag. Only modifies if flag already exists.

Example:

```pdx
modify_country_flag = { flag = <name> value = <number> }
```

Source: Effects Documentation

**相关条目**: clr_country_flag（Effect）；set_country_flag（Effect）；has_country_flag（Trigger）；clr_mio_flag（Effect）；set_mio_flag（Effect）；clr_state_flag（Effect）；set_state_flag（Effect）；clr_global_flag（Effect）

---

## modify_global_flag

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

modify global flag. Only modifies if flag already exists.

Example:

```pdx
modify_global_flag = { flag = <name> value = <number> }
```

Source: Effects Documentation

**相关条目**: clr_global_flag（Effect）；set_global_flag（Effect）；has_global_flag（Trigger）；global_every_army_leader（Effect）；clear_global_event_target（Effect）；clear_global_event_targets（Effect）；save_global_event_target_as（Effect）；global_building_slots（Modifier）

---

## modify_mio_flag

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: none

Modify the matching flag in the military industrial organization in scope. Happens only if the flag already exists.

ex:

```pdx
var:my_mio_var = {
	modify_mio_flag = {
		flag = my_flag
		value = 5 (optional, default = 0. Will be added to the current value)
		days = 13 (optional, default = 0. if > 0, the flag will be deleted after this number of days)
	}
}
```

Source: Effects Documentation

**相关条目**: clr_mio_flag（Effect）；set_mio_flag（Effect）；has_mio_flag（Trigger）；clr_state_flag（Effect）；set_state_flag（Effect）；clr_global_flag（Effect）；set_global_flag（Effect）；clr_country_flag（Effect）

---

## modify_project_flag

> 路径: Effects
> **支持作用域**: Special Project
> **支持目标**: none

modify project flag. Only modifies if flag already exists.

Example:

```pdx
modify_facility_flag = { flag = <name> value = <number> }
```

Source: Effects Documentation

**相关条目**: clr_project_flag（Effect）；set_project_flag（Effect）；has_project_flag（Trigger）；complete_special_project（Effect）；add_project_progress_ratio（Effect）；raid_reduce_project_progress_ratio（Effect）；SpecialProject（Localization Object）；is_special_project_completed（Trigger）

---

## modify_state_flag

> 路径: Effects
> **支持作用域**: State
> **支持目标**: none

modify state flag. Only modifies if flag already exists.

Example:

```pdx
modify_state_flag = { flag = <name> value = <number> }
```

Source: Effects Documentation

**相关条目**: clr_state_flag（Effect）；set_state_flag（Effect）；has_state_flag（Trigger）；clr_mio_flag（Effect）；set_mio_flag（Effect）；clr_global_flag（Effect）；modify_mio_flag（Effect）；set_global_flag（Effect）

---

## modify_tech_sharing_bonus

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Modify country bonus for specified technology sharing group.

Example:

```pdx
modify_tech_sharing_bonus  = { id = commonwealth_research bonus = 0.2 }
```

Source: Effects Documentation

**相关条目**: add_to_tech_sharing_group（Effect）；remove_from_tech_sharing_group（Effect）；num_tech_sharing_groups（Trigger）；is_in_tech_sharing_group（Trigger）；research_sharing_per_country_bonus（Modifier）；research_sharing_per_country_bonus_factor（Modifier）；add_tech_bonus（Effect）

---

## modify_timed_idea

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Modify amount of days of a timed idea for the country in scope

ex:

```pdx
SOV = {
	modify_timed_idea = {
		idea = my_idea_id
		days = 5
		# Add 5 days to the my_idea_id time-limit
	}
	modify_timed_idea = {
		idea = my_idea_id
		days = -5
		# Subtract 5 days to the my_idea_id time-limit
	}
	modify_timed_idea = {
		idea = my_idea_id
		years = 1
		months = 2
		days = variable_name
		# NB: at least 1 of year/month/days is mandatory
		# NB: accept integer or variables
		# NB: tooltip will use the same year/month/day format as input
	}
}
```

Source: Effects Documentation

**相关条目**: add_timed_idea（Effect）；add_timed_unit_leader_trait（Effect）；has_idea（Trigger）；idea_desc（Localization Formatter）；idea_name（Localization Formatter）；has_idea_with_trait（Trigger）；has_allowed_idea_with_traits（Trigger）；has_available_idea_with_traits（Trigger）

---

## modify_unit_leader_flag

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

modify unit leader flag. Only modifies if flag already exists.

Example:

```pdx
_modify_unit_leader_flag_ = { flag = <name> value = <number> }
```

This effect is deprecated in favor of modify_character_flag.

Source: Effects Documentation

**相关条目**: clr_unit_leader_flag（Effect）；set_unit_leader_flag（Effect）；has_unit_leader_flag（Trigger）；every_unit_leader（Effect）；unit_leader_event（Effect）；random_unit_leader（Effect）；remove_unit_leader（Effect）；add_unit_leader_trait（Effect）

---

## modulo_temp_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

modulos a temp variable with another. Example:

```pdx
modulo_temp_variable = {
	var = variable_to_modulo
	value = divisior
}
```

Source: Effects Documentation

**相关条目**: modulo_temp_variable（Trigger）；modulo_variable（Effect）；set_temp_variable（Effect）；clamp_temp_variable（Effect）；round_temp_variable（Effect）；add_to_temp_variable（Effect）；divide_temp_variable（Effect）；multiply_temp_variable（Effect）

---

## modulo_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

modulos a variable with another. Example:

```pdx
modulo_variable = {
	var = variable_to_modulo
	value = divisior
}
```

Source: Effects Documentation

**相关条目**: modulo_temp_variable（Effect）；set_variable（Effect）；clamp_variable（Effect）；clear_variable（Effect）；round_variable（Effect）；add_to_variable（Effect）；divide_variable（Effect）

---

## multiply_temp_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Multiplies a temp variable by a value, another variable, or a math expression .

### Examples

```pdx
multiply_temp_variable = { num_dogs = 2 }
```

```pdx
multiply_temp_variable = {
	num_dogs = { value = num_cats  add = 1 }
}
```

Source: Effects Documentation

**相关条目**: multiply_temp_variable（Trigger）；multiply_variable（Effect）；set_temp_variable（Effect）；clamp_temp_variable（Effect）；round_temp_variable（Effect）；add_to_temp_variable（Effect）；divide_temp_variable（Effect）；modulo_temp_variable（Effect）

---

## multiply_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Multiplies a variable by a value, another variable, or a math expression .

### Examples

```pdx
multiply_variable = { num_dogs = 2 }
```

```pdx
multiply_variable = {
	num_dogs = { value = num_cats  add = 1 }
}
```

Source: Effects Documentation

**相关条目**: multiply_temp_variable（Effect）；set_variable（Effect）；clamp_variable（Effect）；clear_variable（Effect）；round_variable（Effect）；add_to_variable（Effect）；divide_variable（Effect）

---

## navy_experience

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

add naval experience for country

```pdx
navy_experience = 10
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: navy_experience（Dynamic Variable）；has_navy_experience（Trigger）；experience_gain_navy（Modifier）；experience_gain_navy_unit（Modifier）；experience_gain_navy_factor（Modifier）；experience_gain_navy_unit_factor（Modifier）；air_experience（Effect）；army_experience（Effect）

---

## news_event

> 路径: Effects

（官网该条目暂无详细文档，以下为简述）
Fires a news event.

---

## operative_leader_event

> 路径: Effects

（官网该条目暂无详细文档，以下为简述）
Fires a operative leader event for owner country.

---

## party_leader

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on random characters that fulfills the "limit" trigger.

Has to use has_ideology in limit to determine the party (with ideology group)

tooltip=key can be added to override tooltip title

```pdx
party_leader = {
	limit = { has_ideology = communism }
	set_character_flag = whatever_flag
}
```

Source: Effects Documentation

**相关条目**: set_party_name（Effect）；set_party_rule（Effect）；set_political_party（Effect）；party_popularity（Dynamic Variable）；party_popularity_100（Dynamic Variable）；highest_party_ideology（Dynamic Variable）；highest_party_popularity（Dynamic Variable）；current_party_ideology_group（Dynamic Variable）

---

## play_song

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Plays song from database

```pdx
play_song = "general_peace_1"
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: scoped_play_song（Effect）

---

## print_variables

> 路径: Effects
> **支持作用域**: StateCountryCharacter
> **支持目标**: none

prints all variables in scope and temp variables to a file

Example:

```pdx
print_variables = {
	file = log_file
	text = header_text
	append = yes
	print_global = yes
	var_list = { a b c } #optional
}
```

Source: Effects Documentation

**相关条目**: print_variables（Trigger）

---

## promote_character

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

promotes character to the head of their political party.If this is the ruling party, the character becomes country leader.if the character has several country leader role (i.e. several ideologies), then it is mandatory to provide the ideology to promote.

Example in country scope or scripted effects:

```pdx
promote_character = GER_erwin_rommel
```

```pdx
promote_character = {
	character = GER_erwin_rommel
	ideology = nazism
}
```

Example in character scope:

```pdx
promote_character = yes
```

```pdx
promote_character = nazism
```

```pdx
promote_character = {
	ideology = nazism
}
```

Source: Effects Documentation

**相关条目**: promote_leader（Effect）；promote_officer_to_general（Effect）；promote_cost_factor（Modifier）；every_character（Effect）；random_character（Effect）；retire_character（Effect）；recruit_character（Effect）；clr_character_flag（Effect）

---

## promote_leader

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

promotes general to field marshal

```pdx
promote_leader = yes
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: promote_character（Effect）；promote_officer_to_general（Effect）；promote_cost_factor（Modifier）；party_leader（Effect）；demote_leader（Effect）；set_leader_name（Effect）；every_army_leader（Effect）；every_navy_leader（Effect）

---

## promote_officer_to_general

> 路径: Effects
> **支持作用域**: Not listed
> **支持目标**: none

Promote the officer of the division to a general.

Example:

```pdx
promote_officer_to_general = yes # yes/no is ignored
```

Source: Effects Documentation

**相关条目**: promote_leader（Effect）；promote_character（Effect）；has_officer_name（Trigger）；field_officer_promotion_penalty（Modifier）；is_general_captured（Trigger）；promote_cost_factor（Modifier）；has_any_captured_general（Trigger）；has_any_general_captured_by（Trigger）

---

## puppet

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Puppets specified country. By default, cancels the puppets existing war relations.

Example 1:

```pdx
ENG = {
	puppet = ITA
}
```

Example 2:

```pdx
ENG = {
	puppet = {
		target = ITA
		end_wars = yes  # Optional, default yes. Will not cancel non-civil wars if set to no.
		end_civil_wars = yes  # Optional, default yes. Will not cancel civil wars if set to no.
	}
}
```

Source: Effects Documentation

**相关条目**: end_puppet（Effect）；release_puppet（Effect）；release_puppet_on_controlled（Effect）；is_puppet（Trigger）；is_puppet_of（Trigger）；puppet_cost_factor（Modifier）

---

## raid_add_unit_experience

> 路径: Effects
> **支持作用域**: Raid Instance
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Give experience to the units performing the raid (raid instance scope).

Will give experience to any type of unit assigned to the raid, e.g. divisions or air wings.

The value defines the progress towards the max level, e.g. 0.2 = gain 20% of the experience needed to reach max level.

Can use either an explicit value or a variable

ex.

```pdx
raid_add_unit_experience = 0.2
```

Source: Effects Documentation

**相关条目**: experience_gain_army_unit（Modifier）；experience_gain_navy_unit（Modifier）；experience_gain_army_unit_factor（Modifier）；experience_gain_navy_unit_factor（Modifier）；raid_damage_units（Effect）；add_raid_history_entry（Effect）；raid_reduce_project_progress_ratio（Effect）；naval_commando_raid_distance（Modifier）

---

## raid_damage_units

> 路径: Effects
> **支持作用域**: Raid Instance
> **支持目标**: none

Damage the units performing the raid in scope (the attackers inflict losses).

Damage is applied to ground units while damage to plane is defined as the amount of planes lost.

If 'ratio = yes', then all damage / losses are applied as a fraction of the current amount.

For units, damage can be defined through one value 'damage' or separately through 'org_damage' and 'str_damage'

ex:

```pdx
# Apply 50% damage to units
raid_damage_units = {
	damage = 0.5
	ratio = yes
}
```

```pdx
# Apply 10 strength loss and 20 organization loss to units
raid_damage_units = {
	org_damage = 20
	str_damage = 10
}
```

```pdx
# Lose 40% of all planes
raid_damage_units = {
	plane_loss = 0.4
	ratio = yes
}
```

```pdx
# Lose 5 planes
raid_damage_units = {
	plane_loss = 5
}
```

Source: Effects Documentation

**相关条目**: damage_units（Effect）；add_raid_history_entry（Effect）；raid_add_unit_experience（Effect）；raid_reduce_project_progress_ratio（Effect）；naval_commando_raid_distance（Modifier）；damage_building（Effect）；delete_units（Effect）；supply_units（Effect）

---

## raid_reduce_project_progress_ratio

> 路径: Effects
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Reduce progress to the special project in state. Root scope is raid instance scope.

The input value is a ratio of the total needed progress to complete the special project, i.e. a decimal number between 0 and 1.

ex:

```pdx
# Root scope is raid
state = {
	raid_reduce_project_progress_ratio = 0.1 # Reduces the project progress by 10%
}
```

Source: Effects Documentation

**相关条目**: add_project_progress_ratio（Effect）；compare_autonomy_progress_ratio（Trigger）；reduce_focus_completion_cost（Effect）；raid_damage_units（Effect）；add_raid_history_entry（Effect）；raid_add_unit_experience（Effect）；naval_commando_raid_distance（Modifier）

---

## random

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

a random effect

Source: Effects Documentation

---

## random_active_scientist

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Executes children effects on random scientists that fulfills the "limit" trigger. tooltip=key can be added to override tooltip title

```pdx
random_active_scientist = { … }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: every_active_scientist（Effect）；is_active_scientist（Trigger）；all_active_scientist（Trigger）；any_active_scientist（Trigger）；has_active_rule（Trigger）；has_active_mission（Trigger）；has_active_resistance（Trigger）；has_mio_policy_active（Trigger）

---

## random_allied_country

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on a random Allied Country different from the one in scope that fulfills the `limit` trigger.

`tooltip` can be used to override tooltip title (supports bindable localization ).

### Example

```pdx
ENG = {
	random_allied_country = {
		tooltip = my_loc_key # Optional bindable localization
		limit = my_limit_trigger # Optional
		... country scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: every_allied_country（Effect）；all_allied_country（Trigger）；any_allied_country（Trigger）；ai_attitude_allied_weight（Dynamic Variable）；annex_country（Effect）；country_event（Effect）；every_country（Effect）；random_country（Effect）

---

## random_army_leader

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on a random Army Leader of the country in scope, that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

ex:

```pdx
GER = {
	random_army_leader = {
		tooltip = my_loc_key # Optional
		include_invisible = yes # Optional - default = no
		... character scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: every_army_leader（Effect）；global_every_army_leader（Effect）；is_army_leader（Trigger）；all_army_leader（Trigger）；any_army_leader（Trigger）；army_leader_cost_factor（Modifier）；army_leader_start_level（Modifier）；assign_army_leader_cp_cost（Modifier）

---

## random_character

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on random characters that fulfills the "limit" trigger. tooltip=key can be added to override tooltip title

```pdx
random_character = { … }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: every_character（Effect）；retire_character（Effect）；promote_character（Effect）；recruit_character（Effect）；clr_character_flag（Effect）；generate_character（Effect）；set_character_flag（Effect）；set_character_name（Effect）

---

## random_controlled_state

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on random controlled state that fulfills the "limit" trigger.

```pdx
prioritize = { <stateID> <stateID> } to pick those states first if they fulfull the limit
```

Source: Effects Documentation

**相关条目**: every_controlled_state（Effect）；random_owned_controlled_state（Effect）；all_controlled_state（Trigger）；any_controlled_state（Trigger）；release_on_controlled（Effect）；release_puppet_on_controlled（Effect）；is_controlled_by（Trigger）；controlled_states（Dynamic Variable）

---

## random_core_state

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on random core state that fulfills the "limit" trigger.

```pdx
prioritize = { <stateID> <stateID> } to pick those states first if they fulfull the limit
```

Source: Effects Documentation

**相关条目**: add_state_core（Effect）；every_core_state（Effect）；remove_state_core（Effect）；all_core_state（Trigger）；any_core_state（Trigger）；add_core_of（Effect）；remove_core_of（Effect）；is_core_of（Trigger）

---

## random_country

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Executes children effects on random country that fulfills the "limit" trigger.

```pdx
random_country = { … }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: annex_country（Effect）；country_event（Effect）；every_country（Effect）；clr_country_flag（Effect）；set_country_flag（Effect）；every_enemy_country（Effect）；every_other_country（Effect）；kill_country_leader（Effect）

---

## random_country_division

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on a random division that fulfill the "limit" trigger. tooltip=key can be added to override tooltip title

```pdx
random_country_division = { … }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: every_country_division（Effect）；country_lock_all_division_template（Effect）；any_country_division（Trigger）；division_template（Effect）；every_state_division（Effect）；random_state_division（Effect）；change_division_template（Effect）；reseed_division_commander（Effect）

---

## random_country_with_original_tag

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Executes children effects on a random country with original tag. Example:

```pdx
random_country_with_original_tag = {
	original_tag_to_check = ENG # the effect will only run on countries that has this original tag
	limit = { always = yes } # a limit can be defined to limit scopes
	# ... effects to execute
}
```

Source: Effects Documentation

**相关条目**: every_country_with_original_tag（Effect）；all_country_with_original_tag（Trigger）；any_country_with_original_tag（Trigger）；any_country_with_original_tag_of（Trigger）；any_other_country_with_original_tag_of（Trigger）；is_leading_volunteer_group_with_original_country（Trigger）；original_tag（Trigger）

---

## random_enemy_country

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on random enemy country that fulfills the "limit" trigger.

```pdx
random_enemy_country = { … }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: every_enemy_country（Effect）；all_enemy_country（Trigger）；any_enemy_country（Trigger）；enemy_attrition（Modifier）；enemy_local_supplies（Modifier）；enemy_army_speed_factor（Modifier）；has_enemy_naval_control（Trigger）；enemy_declare_war_tension（Modifier）

---

## random_list

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Picks a random effect from the list based on the weight associated.

The weight can be a variable valid in the current scope.

Example:

```pdx
random_list = {
	# enable logging the dice role in game.log
	log = yes
	seed = var_name/const/random #if specified, it will use this seed instead of scope seed for picking a random
	# some effect with an associated weight
	10 = { add_political_power=10 }
	10 = { add_political_power=100 }
	some_var = { add_political_power=1000 }
}
```

Source: Effects Documentation

**相关条目**: character_list_tooltip（Effect）

---

## random_military_industrial_organization

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on a random Military Industrial Organisation of the country in scope, that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

ex:

```pdx
GER = {
	random_military_industrial_organization = {
		tooltip = my_loc_key # Optional
		include_invisible = yes # Optional - default = no
		... MIO scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: every_military_industrial_organization（Effect）；unlock_military_industrial_organization_tooltip（Effect）；is_military_industrial_organization（Trigger）；all_military_industrial_organization（Trigger）；any_military_industrial_organization（Trigger）；has_military_industrial_organization（Trigger）；military_industrial_organization_funds_gain（Modifier）；military_industrial_organization_policy_cost（Modifier）

---

## random_navy_leader

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on a random Navy Leader of the country in scope, that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

ex:

```pdx
GER = {
	random_navy_leader = {
		tooltip = my_loc_key # Optional
		include_invisible = yes # Optional - default = no
		... character scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: every_navy_leader（Effect）；create_navy_leader（Effect）；is_navy_leader（Trigger）；all_navy_leader（Trigger）；any_navy_leader（Trigger）；navy_leader_cost_factor（Modifier）；navy_leader_start_level（Modifier）；assign_navy_leader_cp_cost（Modifier）

---

## random_neighbor_country

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on random neighbor country that fulfills the "limit" trigger.

```pdx
random_neighbor_country = { … }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: every_neighbor_country（Effect）；all_neighbor_country（Trigger）；any_neighbor_country（Trigger）；any_home_area_neighbor_country（Trigger）；every_neighbor_state（Effect）；random_neighbor_state（Effect）；is_neighbor_of（Trigger）；all_neighbor_state（Trigger）

---

## random_neighbor_state

> 路径: Effects
> **支持作用域**: State
> **支持目标**: none

Executes children effects on random neighbor state that fulfills the "limit" trigger.

```pdx
random_neighbor_state = { … }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: every_neighbor_state（Effect）；all_neighbor_state（Trigger）；any_neighbor_state（Trigger）；every_neighbor_country（Effect）；random_neighbor_country（Effect）；is_neighbor_of（Trigger）；all_neighbor_country（Trigger）；any_neighbor_country（Trigger）

---

## random_occupied_country

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on random occupied country that fulfills the "limit" trigger.

```pdx
random_occupied_country = { … }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: every_occupied_country（Effect）；all_occupied_country（Trigger）；any_occupied_country（Trigger）；occupied_country_tag（Trigger）；occupied_countries（Dynamic Variable）；num_occupied_states（Trigger）；occupied_operative_recruitment_chance（Modifier）

---

## random_operative

> 路径: Effects
> **支持作用域**: CountryOperation
> **支持目标**: none

Executes children effects on a random operatives that fulfills the "limit" trigger.

```pdx
random_operative = { … }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: free_operative（Effect）；kill_operative（Effect）；turn_operative（Effect）；every_operative（Effect）；capture_operative（Effect）；free_random_operative（Effect）；harm_operative_leader（Effect）；operative_leader_event（Effect）

---

## random_other_country

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Executes children effects on random country that fulfills the "limit" trigger. Excludes current country

```pdx
random_other_country = { … }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: every_other_country（Effect）；all_other_country（Trigger）；any_other_country（Trigger）；any_other_country_of（Trigger）；any_other_country_with_original_tag_of（Trigger）；total_constructed_other（Dynamic Variable）；can_guarantee_other_ideologies（Modifier）；annex_country（Effect）

---

## random_owned_controlled_state

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on random owned and controlled state that fulfills the "limit" trigger.

```pdx
prioritize = { <stateID> <stateID> } to pick those states first if they fulfull the limit
```

Source: Effects Documentation

**相关条目**: owned_controlled_states（Dynamic Variable）；is_owned_and_controlled_by（Trigger）；num_owned_controlled_states（Dynamic Variable）；every_owned_state（Effect）；random_owned_state（Effect）；every_controlled_state（Effect）；random_controlled_state（Effect）；all_owned_state（Trigger）

---

## random_owned_state

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on random owned state that fulfills the "limit" trigger.

```pdx
prioritize = { <stateID> <stateID> } to pick those states first if they fulfull the limit
```

Source: Effects Documentation

**相关条目**: every_owned_state（Effect）；random_owned_controlled_state（Effect）；all_owned_state（Trigger）；any_owned_state（Trigger）；is_owned_by（Trigger）；owned_states（Dynamic Variable）；neighbors_owned（Dynamic Variable）

---

## random_purchase_contract

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on a random purchase contract of the country in scope, that fulfills the "limit" trigger.

tooltip = key need to be added to override the tooltip title.

ex:

```pdx
GER = {
	random_purchase_contract = {
		limit = { ... contract scope triggers ... }
		tooltip = my_loc_key # Optional
		... Purchase Contract scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: every_purchase_contract（Effect）；cancel_purchase_contract（Effect）；create_purchase_contract（Effect）；PurchaseContract（Localization Object）；any_purchase_contract（Trigger）；contract_contains_equipment（Trigger）；license_purchase_cost（Modifier）；all_purchase_contracts（Trigger）

---

## random_scientist

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Executes children effects on random scientists that fulfills the "limit" trigger. tooltip=key can be added to override tooltip title

```pdx
random_scientist = { … }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: every_scientist（Effect）；add_scientist_xp（Effect）；add_scientist_role（Effect）；add_scientist_level（Effect）；add_scientist_trait（Effect）；remove_scientist_role（Effect）；every_active_scientist（Effect）；random_active_scientist（Effect）

---

## random_scope_in_array

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

Runs the effect for a random element in array

Example:

```pdx
random_scope_in_array = {
	array = array_name
	limit = { ... trigger ... } a trigger to limit scopes
	break = break_name #optional (default 'break') set this temp variable to non zero to break the loop
	#effect 1
	#effect 2 ...
}
```

Source: Effects Documentation

**相关条目**: for_each_scope_loop（Effect）；Scope（Localization Object）；game scope（Collection Input）；scope_exists（Trigger）；clear_array（Effect）；add_to_array（Effect）；resize_array（Effect）；clear_temp_array（Effect）

---

## random_state

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Executes children effects on a random state that fulfills the "limit

```pdx
trigger.

State ids can be specified with the
```

prioritize" attribute and they will be

picked first if they fulfill the trigger.

```pdx
random_state = {
    prioritize = { 123 321 } #optional
    …    #effects to run
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: goto_state（Effect）；every_state（Effect）；state_event（Effect）；add_state_core（Effect）；clr_state_flag（Effect）；set_state_flag（Effect）；set_state_name（Effect）；transfer_state（Effect）

---

## random_state_division

> 路径: Effects
> **支持作用域**: State
> **支持目标**: CAPITAL

Executes children effects on a random division that fulfill the "limit" trigger on a state. tooltip=key can be added to override tooltip title

```pdx
random_state_division = { … }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: every_state_division（Effect）；any_state_division（Trigger）；division_template（Effect）；every_country_division（Effect）；random_country_division（Effect）；change_division_template（Effect）；reseed_division_commander（Effect）；set_division_template_cap（Effect）

---

## random_subject_country

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes child effects on random subject country that fulfills the limit.

```pdx
random_subject_country = { … }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: every_subject_country（Effect）；any_subject_country（Trigger）；is_subject（Trigger）；has_subject（Trigger）；is_subject_of（Trigger）；all_subject_countries（Trigger）；annex_subject_cost_factor（Modifier）；autonomy_gain_ll_to_subject（Modifier）

---

## random_unit_leader

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Executes children effects on a random Unit Leader of the country in scope, that fulfills the "limit" trigger.

tooltip=key can be added to override tooltip title.

ex:

```pdx
GER = {
	random_unit_leader = {
		tooltip = my_loc_key # Optional
		include_invisible = yes # Optional - default = no
		... character scope effects ...
	}
}
```

Source: Effects Documentation

**相关条目**: every_unit_leader（Effect）；unit_leader_event（Effect）；remove_unit_leader（Effect）；clr_unit_leader_flag（Effect）；set_unit_leader_flag（Effect）；add_unit_leader_trait（Effect）；modify_unit_leader_flag（Effect）；remove_unit_leader_role（Effect）

---

## randomize_temp_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Randomize a temporary variable

```pdx
randomize_temp_variable = num_dogs
```

```pdx
# which is equivalient to
randomize_temp_variable = {
	var = num_dogs
	distribution = uniform
}
```

```pdx
# which is equivalent to
randomize_temp_variable = {
	var = num_dogs
	distribution = uniform
	min = 0
	max = 1
}
```

```pdx
# also allow for binomial distribution (with N=2)randomize_temp_variable = {
var = num_dogs
```

```pdx
distribution = binomial
```

```pdx
min = 0               # optional
```

```pdx
max = 10              # required if min is specified
```

```pdx
# also allow for the poisson distributionrandomize_temp_variable = {
var = num_dogs
```

```pdx
distribution = poisson
```

```pdx
lambda = 10           # required
```

```pdx
min = 10              # optional
```

Source: Effects Documentation

**相关条目**: randomize_variable（Effect）；set_temp_variable（Effect）；clamp_temp_variable（Effect）；round_temp_variable（Effect）；add_to_temp_variable（Effect）；divide_temp_variable（Effect）；modulo_temp_variable（Effect）；multiply_temp_variable（Effect）

---

## randomize_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

refer to randomize_temp_variable

Source: Effects Documentation

**相关条目**: randomize_temp_variable（Effect）；randomize_weather（Effect）；set_variable（Effect）；clamp_variable（Effect）；clear_variable（Effect）；round_variable（Effect）；add_to_variable（Effect）；divide_variable（Effect）

---

## randomize_weather

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

Randomize weather effect

```pdx
randomize_weather = 12345
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: randomize_variable（Effect）；randomize_temp_variable（Effect）；air_weather_penalty（Modifier）；navy_weather_penalty（Modifier）；is_fighting_in_weather（Trigger）

---

## recall_attache

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Scope country recalls attache from target country. Example: GER = { recall_attache = CHI } means Germany recalls attache from China.

Source: Effects Documentation

**相关条目**: recall_volunteers_from（Effect）；has_attache（Trigger）；has_attache_from（Trigger）

---

## recall_volunteers_from

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

The scoped in country recall the volunteers sent to the target country.

Example:

```pdx
# FRA recalls the volunteers it sent to SPR
FRA = { recall_volunteers_from = SPR }
```

Source: Effects Documentation

**相关条目**: has_volunteers_amount_from（Trigger）；army_experience_from_volunteers（Modifier）；recall_attache（Effect）；send_volunteers_tension（Modifier）；ai_strategy_send_volunteers_desire（Dynamic Variable）；change_tag_from（Effect）；remove_from_array（Effect）；remove_from_faction（Effect）

---

## recruit_character

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Attach a character to a country. Must be in country scope.

Example:

```pdx
GER = { recruit_character = GER_Character_token }
```

Source: Effects Documentation

**相关条目**: has_manpower_for_recruit_change_to（Trigger）；every_character（Effect）；random_character（Effect）；retire_character（Effect）；promote_character（Effect）；clr_character_flag（Effect）；generate_character（Effect）；set_character_flag（Effect）

---

## reduce_focus_completion_cost

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Reduce the cost needed to complete a specific focus. The cost accepts script constants . The focus can be a uniform list or a single token.

Example:

```pdx
reduce_focus_completion_cost = {
	focus = focus_to_be_reduced
	cost = 15
}
```

Source: Effects Documentation

**相关条目**: raid_reduce_project_progress_ratio（Effect）；deal_completion（Trigger）；load_focus_tree（Effect）；unlock_national_focus（Effect）；activate_shine_on_focus（Effect）；complete_national_focus（Effect）；deactivate_shine_on_focus（Effect）；uncomplete_national_focus（Effect）

---

## release

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

releases specified country as a puppet using your owned states

```pdx
release = GER
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: release_puppet（Effect）；release_autonomy（Effect）；release_on_controlled（Effect）；release_from_captivity（Effect）；release_puppet_on_controlled（Effect）；release_captured_generals_from（Effect）

---

## release_autonomy

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

releases specified country with specified level of autonomy.

Example:

```pdx
ENG = {
	release_autonomy = {
		target = RAJ
		autonomy_state = autonomy_puppet
		freedom_level = 0.5
		release_non_owned_controlled = yes # default no. if yes you will release states you only control as well  force_change_controller_for_non_ally_controlled = yes # default = no. if yes it will change the controller of the states you or your allies don't control (ie if an enemy occupying it, the ownership will change but not controller) }
	}
```

Source: Effects Documentation

**相关条目**: release（Effect）；release_puppet（Effect）；release_on_controlled（Effect）；release_from_captivity（Effect）；release_puppet_on_controlled（Effect）；release_captured_generals_from（Effect）；set_autonomy（Effect）；add_autonomy_ratio（Effect）

---

## release_captured_generals_from

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Makes the scoped country release all captured generals from the specified country kept in the specified province.

If no province is specified, all generals are released.

### Example

```pdx
release_captured_generals_from = {
	target = GER
	province = <province> (optional)
}
```

```pdx
release_captured_generals_from = FROM
```

Source: Effects Documentation

**相关条目**: release_from_captivity（Effect）；release（Effect）；release_puppet（Effect）；release_autonomy（Effect）；release_on_controlled（Effect）；release_puppet_on_controlled（Effect）；can_be_captured（Trigger）；is_general_captured（Trigger）

---

## release_from_captivity

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Releases the scoped army leader from captivity. Has no effect if the leader is not captured.

### Example

```pdx
var:target_leader = { release_from_captivity = yes }
```

Source: Effects Documentation

**相关条目**: release_captured_generals_from（Effect）；release（Effect）；release_puppet（Effect）；release_autonomy（Effect）；release_on_controlled（Effect）；release_puppet_on_controlled（Effect）；change_tag_from（Effect）；remove_from_array（Effect）

---

## release_on_controlled

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

releases specified country as a puppet using your owned or controlled states

```pdx
release_on_controlled = GER
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: release_puppet_on_controlled（Effect）；release（Effect）；release_puppet（Effect）；release_autonomy（Effect）；release_from_captivity（Effect）；release_captured_generals_from（Effect）；every_controlled_state（Effect）；random_controlled_state（Effect）

---

## release_puppet

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

releases specified country as puppet using states you own

```pdx
release_puppet = GER
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: release_puppet_on_controlled（Effect）；puppet（Effect）；end_puppet（Effect）；release（Effect）；release_autonomy（Effect）；release_on_controlled（Effect）；release_from_captivity（Effect）；release_captured_generals_from（Effect）

---

## release_puppet_on_controlled

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

releases specified country as puppet using states you own or control

```pdx
release_puppet_on_controlled = GER
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: release_puppet（Effect）；release_on_controlled（Effect）；puppet（Effect）；end_puppet（Effect）；release（Effect）；release_autonomy（Effect）；release_from_captivity（Effect）；release_captured_generals_from（Effect）

---

## remove_advisor_role

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

remove advisor role to character

Example:

```pdx
remove_advisor_role = {
	character = "GER_Character_Token" # optional if inside character scope
	slot = air_chief}
```

Source: Effects Documentation

**相关条目**: add_advisor_role（Effect）；set_can_be_fired_in_advisor_role（Effect）；has_advisor_role（Trigger）；add_scientist_role（Effect）；remove_scientist_role（Effect）；add_field_marshal_role（Effect）；add_country_leader_role（Effect）；remove_unit_leader_role（Effect）

---

## remove_all_power_balance_modifiers

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

removes all static modifiers from power balance

Example:

```pdx
remove_all_power_balance_modifiers = {
	id = power_balance_id
}
```

Source: Effects Documentation

**相关条目**: set_power_balance（Effect）；remove_power_balance（Effect）；set_power_balance_gfx（Effect）；add_power_balance_value（Effect）；add_power_balance_modifier（Effect）；remove_power_balance_modifier（Effect）；has_power_balance（Trigger）；power_balance_daily（Modifier）

---

## remove_building

> 路径: Effects
> **支持作用域**: StateCountry
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Removes a building in a targeted state or province.

Example:

```pdx
remove_building = {
	type = air_base
	level = 1 # how many levels to remove
	state = 32 # or a variable like var:target_state
}
```

The building can also be specified through tags.

Example:

```pdx
remove_building = {
	tags = facility # can be a single tag or a { }-wrapped list of tags
	level = 1 # how many levels to remove
	province = 500 # or a variable like var:target_province
}
```

You can manually specify either a state or province as per the examples above. Both values and variables are supported.

The effect can also be called without specifying province or state if used within a state scope:

```pdx
remove_building = {
	type = air_base
	level = 1 # how many levels to remove
}
```

In this case, the building type must be a state building.

Note that this effect will NOT recursively find province buildings from a state when no province has been specified.

Source: Effects Documentation

**相关条目**: damage_building（Effect）；set_building_level（Effect）；add_offsite_building（Effect）；add_building_construction（Effect）；modify_building_resources（Effect）；add_extra_state_shared_building_slots（Effect）；construct_building_in_random_province（Effect）；Building（Localization Object）

---

## remove_civil_war_target

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Removes a country as a civil war target (removed from both sides)

Example:

```pdx
remove_civil_war_target = TAG
```

Source: Effects Documentation

**相关条目**: add_civil_war_target（Effect）；start_civil_war（Effect）；has_civil_war（Trigger）；civil_war_involvement_tension（Modifier）；save_event_target_as（Effect）；add_resistance_target（Effect）；remove_resistance_target（Effect）；clear_global_event_target（Effect）

---

## remove_claim_by

> 路径: Effects
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Removes state claim by country.

```pdx
remove_claim_by = SOV
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_claim_by（Effect）；add_state_claim（Effect）；remove_state_claim（Effect）；any_claim（Trigger）；ai_strategy_ignore_claim（Dynamic Variable）；army_claim_attack_factor（Modifier）；army_claim_defence_factor（Modifier）

---

## remove_contested_owner

> 路径: Effects
> **支持作用域**: StateCountry
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Removes a contested owner to a state.

The effect can be used either from a country or a state scope and accepts the other as parameter.

The effect is localized with a localization environment containing `Country` and `State`.

### Example

The following example has the same end result and localization.

```pdx
42 = {
	remove_contested_owner = GER
}
```

```pdx
GER = {
	remove_contested_owner = 42
}
```

Standard scope accessors can also be used:

### Assuming current scope is a state and FROM is a country scope

```pdx
remove_contested_owner = FROM
```

Source: Effects Documentation

**相关条目**: add_contested_owner（Effect）；has_contested_owner（Trigger）；set_state_owner（Effect）；set_state_owner_to（Effect）；owner（Dynamic Variable）；is_owner_neighbor_of（Trigger）

---

## remove_core_of

> 路径: Effects
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Removes state as core of country

```pdx
remove_core_of = SOV
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_core_of（Effect）；add_state_core（Effect）；every_core_state（Effect）；random_core_state（Effect）；remove_state_core（Effect）；is_core_of（Trigger）；core_states（Dynamic Variable）；all_core_state（Trigger）

---

## remove_country_leader_role

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

Remove country leader role from character.

Example:

```pdx
remove_country_leader_role = {
	character = "GER_Character_Token" # optional if inside character scope
	ideology = socialism
}
```

Source: Effects Documentation

**相关条目**: add_country_leader_role（Effect）；remove_unit_leader_role（Effect）；kill_country_leader（Effect）；create_country_leader（Effect）；retire_country_leader（Effect）；set_country_leader_name（Effect）；add_country_leader_trait（Effect）；swap_country_leader_traits（Effect）

---

## remove_country_leader_trait

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

Remove country leader trait from the scoped character or scoped country's leader.

In scoped character, will need to give the ideology if the character has several country leader roles.

Example 1:

```pdx
SOV_joseph_stalin = { remove_country_leader_trait = underage_monarch }
```

Example 2:

```pdx
HUN_miklos_horthy = { remove_country_leader_trait = { ideology = oligarchism trait = anti_communist } }
```

Example 3:

```pdx
SOV = { remove_country_leader_trait = underage_monarch }
```

Source: Effects Documentation

**相关条目**: add_country_leader_trait（Effect）；has_country_leader_with_trait（Trigger）；add_unit_leader_trait（Effect）；remove_unit_leader_trait（Effect）；replace_unit_leader_trait（Effect）；add_timed_unit_leader_trait（Effect）；kill_country_leader（Effect）；create_country_leader（Effect）

---

## remove_decision

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Remove specified active decision for scope country - Does not run the remove_effect or put the decision on cooldown. Ignores fire_only_once

```pdx
remove_decision = GER_MEPO
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: activate_decision（Effect）；unlock_decision_tooltip（Effect）；remove_targeted_decision（Effect）；activate_targeted_decision（Effect）；remove_decision_on_cooldown（Effect）；unlock_decision_category_tooltip（Effect）；has_decision（Trigger）；days_decision_timeout（Dynamic Variable）

---

## remove_decision_on_cooldown

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Removes decision on cooldown to reactivate or remove.

Example:

```pdx
remove_decision_on_cooldown = some_decision_here
```

Source: Effects Documentation

**相关条目**: add_mio_policy_cooldown（Effect）；set_mio_policy_cooldown（Effect）；naval_torpedo_cooldown_factor（Modifier）；military_industrial_organization_policy_cooldown（Modifier）；remove_decision（Effect）；activate_decision（Effect）；unlock_decision_tooltip（Effect）；remove_targeted_decision（Effect）

---

## remove_dynamic_modifier

> 路径: Effects
> **支持作用域**: StateCountryCharacterSpecial Project
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

removes a dynamic modifier from the containing scope (country / state / unit-leader / special-project).

example :

```pdx
remove_dynamic_modifier = {
	modifier = dynamic_modifier_name
	scope = GER # optional, must match the scope input used in add_dynamic_modifier (if any)
}
```

Source: Effects Documentation

**相关条目**: add_dynamic_modifier（Effect）；force_update_dynamic_modifier（Effect）；has_dynamic_modifier（Trigger）；create_dynamic_country（Effect）；reserve_dynamic_country（Effect）；is_dynamic_country（Trigger）；add_state_modifier（Effect）；add_opinion_modifier（Effect）

---

## remove_exile_tag

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

remove exile tag from scope unit leader. remove_exile_tag = yes

```pdx
remove_exile_tag = yes
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: end_exile（Effect）；is_exile_host（Trigger）；is_hosting_exile（Trigger）；exile_manpower_factor（Modifier）；is_government_in_exile（Trigger）；change_tag_from（Effect）；set_cosmetic_tag（Effect）；drop_cosmetic_tag（Effect）

---

## remove_faction_goal

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Remove a goal from the current's country faction.

### Examples

```pdx
TAG = {
	remove_faction_goal = faction_goal_id
}
```

Source: Effects Documentation

**相关条目**: add_faction_goal（Effect）；add_faction_goal_slot（Effect）；has_faction_goal（Trigger）；faction_goal_fulfillment（Trigger）；has_completed_faction_goal（Trigger）；has_annex_war_goal（Trigger）；has_completed_goal（Trigger）；justify_war_goal_time（Modifier）

---

## remove_from_array

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Removes an element from an array using value or index

Example:

```pdx
remove_from_array = {
	array = array_name
	value = 42 #optional, use index or this. if neither it removes last element
	index = 3 #optional, use value or this. if neither it removes last element
}
```

```pdx
#shorter usage: remove_from_array = { array_name = 42 }
```

Source: Effects Documentation

**相关条目**: remove_from_temp_array（Effect）；clear_array（Effect）；add_to_array（Effect）；resize_array（Effect）；clear_temp_array（Effect）；add_to_temp_array（Effect）；resize_temp_array（Effect）

---

## remove_from_faction

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

removes specified country from faction

```pdx
remove_from_faction = GER
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: create_faction_from_template（Effect）；change_tag_from（Effect）；remove_from_array（Effect）；recall_volunteers_from（Effect）；release_from_captivity（Effect）；remove_from_temp_array（Effect）；subtract_from_variable（Effect）；subtract_from_temp_variable（Effect）

---

## remove_from_tech_sharing_group

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Removes country from technology sharing group of specified name.

Example:

```pdx
remove_from_tech_sharing_group = commonwealth_research
```

Source: Effects Documentation

**相关条目**: add_to_tech_sharing_group（Effect）；is_in_tech_sharing_group（Trigger）；modify_tech_sharing_bonus（Effect）；num_tech_sharing_groups（Trigger）；research_sharing_per_country_bonus（Modifier）；research_sharing_per_country_bonus_factor（Modifier）；has_orders_group（Dynamic Variable）

---

## remove_from_temp_array

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Removes an element from a temporary array using value or index

Example:

```pdx
remove_from_temp_array = {
	array = array_name
	value = 42 #optional, use index or this. if neither it removes last element
	index = 3 #optional, use value or this. if neither it removes last element
}
```

```pdx
#shorter usage: remove_from_temp_array = { array_name = 42 }
```

Source: Effects Documentation

**相关条目**: remove_from_temp_array（Trigger）；remove_from_array（Effect）；clear_temp_array（Effect）；add_to_temp_array（Effect）；resize_temp_array（Effect）；subtract_from_temp_variable（Effect）

---

## remove_ideas

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

remove idea(s) from country

```pdx
remove_ideas = my_idea
remove_ideas = {
    my_idea_1
    my_idea_2
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_ideas（Effect）；swap_ideas（Effect）；show_ideas_tooltip（Effect）；remove_ideas_with_trait（Effect）；disabled_ideas（Modifier）；amount_taken_ideas（Trigger）

---

## remove_ideas_with_trait

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Remove all ideas with specified trait from country

```pdx
remove_ideas_with_trait = motorized_equipment_manufacturer
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: has_idea_with_trait（Trigger）；has_country_leader_with_trait（Trigger）；add_ideas（Effect）；swap_ideas（Effect）；remove_ideas（Effect）；show_ideas_tooltip（Effect）；disabled_ideas（Modifier）；amount_taken_ideas（Trigger）

---

## remove_mission

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Removes mission without running complete or timeout effects.

Example:

```pdx
remove_mission = some_mission_here
```

Source: Effects Documentation

**相关条目**: activate_mission（Effect）；activate_mission_tooltip（Effect）；add_days_mission_timeout（Effect）；has_active_mission（Trigger）；days_mission_timeout（Dynamic Variable）；air_mission_efficiency（Modifier）；naval_mission_xp_factor（Modifier）；operative_leader_mission（Trigger）

---

## remove_operation_token

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Remove a specific token against against another country

```pdx
remove_operation_token = {
	tag = GER
	token = some_token_id
}
```

Source: Effects Documentation

**相关条目**: add_operation_token（Effect）；has_operation_token（Trigger）；execute_operation_coordinated_strike（Effect）；Operation（Localization Object）；operation_cost（Modifier）；operation_type（Dynamic Variable）；operation_state（Dynamic Variable）；is_operation_type（Trigger）

---

## remove_opinion_modifier

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: any

Remove opinion modifier from target

```pdx
remove_opinion_modifier = {
    target = GER
    modifier = faction_traitor
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_opinion_modifier（Effect）；reverse_add_opinion_modifier（Effect）；has_opinion_modifier（Trigger）；opinion（Dynamic Variable）；has_opinion（Trigger）；opinion_gain_monthly（Modifier）；trade_opinion_factor（Modifier）；opinion_gain_monthly_factor（Modifier）

---

## remove_power_balance

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

removes power balance from country

Example:

```pdx
remove_power_balance = {
	id = power_balance_id
}
```

Source: Effects Documentation

**相关条目**: set_power_balance（Effect）；set_power_balance_gfx（Effect）；add_power_balance_value（Effect）；add_power_balance_modifier（Effect）；remove_power_balance_modifier（Effect）；remove_all_power_balance_modifiers（Effect）；has_power_balance（Trigger）；power_balance_daily（Modifier）

---

## remove_power_balance_modifier

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

removes static modifier from power balance

Example:

```pdx
remove_power_balance_modifier = {
	id = power_balance_id
	modifier = static_modifier_id # this must be defined in the static modifier database
}
```

Source: Effects Documentation

**相关条目**: add_power_balance_modifier（Effect）；has_power_balance_modifier（Trigger）；set_power_balance（Effect）；remove_power_balance（Effect）；set_power_balance_gfx（Effect）；add_power_balance_value（Effect）；remove_all_power_balance_modifiers（Effect）；has_power_balance（Trigger）

---

## remove_province_modifier

> 路径: Effects
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Removes a static modifiers to specified province

```pdx
remove_province_modifier = {
	static_modifiers = { mod_1 mod_2 }
	Select 1 province:
	province = 500
	Or use:
	province = {
		id = 500 id = 501 id = 502 (evaluate for specified provinces)
		all_provinces (includes all in current state)
		limit_to_coastal (only coastal provinces)
		limit_to_border (only provinces bordering different country)
		limit_to_naval_base (only provinces with a naval base)
		limit_to_victory_point (only provinces with a VP)
	}
}
```

Source: Effects Documentation

**相关条目**: add_province_modifier（Effect）；goto_province（Effect）；set_province_name（Effect）；reset_province_name（Effect）；set_province_controller（Effect）；strategic_province_location（Effect）；set_state_province_controller（Effect）；construct_building_in_random_province（Effect）

---

## remove_relation_modifier

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THIS

Removes a static modifier between current scope and target

Example:

```pdx
add_relation_modifier = {
	target = TAG # target of the relation
	modifier = static_modifier_name_here #Name of the modifier added
}
```

Source: Effects Documentation

**相关条目**: add_relation_modifier（Effect）；has_relation_modifier（Trigger）；set_relation_rule（Effect）；diplomatic_relation（Effect）；add_relation_rule_override（Effect）；remove_relation_rule_override（Effect）；add_state_modifier（Effect）；add_dynamic_modifier（Effect）

---

## remove_relation_rule_override

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THIS

Removes an override rule to the country's relation to other countries.The desc key can be used to supply a custom description for the effect when a named trigger is used as key

Alternative 1:

```pdx
remove_relation_rule_override = {
	target = GER # [Required] Target country can_not_declare_war = yes
}
```

Alternative 2:

```pdx
remove_relation_rule_override = {
	trigger = is_democratic_country # [Required] Named trigger can_not_declare_war = yes
}
```

Source: Effects Documentation

**相关条目**: add_relation_rule_override（Effect）；set_relation_rule（Effect）；custom_override_tooltip（Effect）；diplomatic_relation（Effect）；add_relation_modifier（Effect）；remove_relation_modifier（Effect）；set_rule（Effect）

---

## remove_resistance_target

> 路径: Effects
> **支持作用域**: State
> **支持目标**: any

removes a previously added resistance target using its id. No tooltips are generated.:

```pdx
remove_resistance_target = 42
```

Source: Effects Documentation

**相关条目**: add_resistance_target（Effect）；resistance_target（Trigger）；resistance_target_on_our_occupied_states（Modifier）；add_civil_war_target（Effect）；save_event_target_as（Effect）；remove_civil_war_target（Effect）

---

## remove_resource_rights

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Remove resource right to state for scope country. remove_resource_rights = ID

```pdx
ENG = { remove_resource_rights = 477 }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: give_resource_rights（Effect）；has_resources_rights（Trigger）；add_resource（Effect）；resource（Dynamic Variable）；resource_consumed（Dynamic Variable）；resource_exported（Dynamic Variable）；resource_imported（Dynamic Variable）

---

## remove_scientist_role

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

Remove the scientist role from a character.The character can come from the scope or from an input parameter.

The scientist role format is the same as in the character DB.

Except the visible trigger - a scientist role created via effect cannot have triggers.

Examples:

```pdx
# From character scope
my_character = {
	remove_scientist_role = yes
}
```

```pdx
# From country scope
SOV = {
	remove_scientist_role = {
		character = my_character / var:my_char_var / PREV # accepts variables and keywords
	}
}
```

Source: Effects Documentation

**相关条目**: add_scientist_role（Effect）；add_advisor_role（Effect）；remove_advisor_role（Effect）；add_field_marshal_role（Effect）；add_country_leader_role（Effect）；remove_unit_leader_role（Effect）；add_corps_commander_role（Effect）；add_naval_commander_role（Effect）

---

## remove_state_claim

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

remove claim on state

```pdx
remove_state_claim = 345
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_state_claim（Effect）；add_claim_by（Effect）；remove_claim_by（Effect）；any_claim（Trigger）；ai_strategy_ignore_claim（Dynamic Variable）；army_claim_attack_factor（Modifier）；army_claim_defence_factor（Modifier）；goto_state（Effect）

---

## remove_state_core

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

remove core on state

```pdx
remove_state_core = 345
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_state_core（Effect）；every_core_state（Effect）；random_core_state（Effect）；all_core_state（Trigger）；any_core_state（Trigger）；add_core_of（Effect）；remove_core_of（Effect）；is_core_of（Trigger）

---

## remove_state_resistance_compliance_modifier

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

removes either a resistance or compliance modifier from a state.

Can only use modifiers from the resistance_modifiers.txt/compliance_modifiers.txt that are marked as is_dynamic = yes

#### Example

```pdx
remove_state_resistance_compliance_modifier  = {
	modifier = dynamic_modifier_name
	state = 738
}
```

Source: Effects Documentation

**相关条目**: add_state_resistance_compliance_modifier（Effect）；add_state_modifier（Effect）；building_state_modifier（Localization Formatter）；add_compliance（Effect）；set_compliance（Effect）；compliance（Trigger）；compliance_gain（Modifier）

---

## remove_targeted_decision

> 路径: Effects
> **支持作用域**: StateCountry
> **支持目标**: none

Removes targeted decisions or mission.

Example:

```pdx
remove_targeted_decision = { target = TAG decision = decision_id_here
```

Source: Effects Documentation

**相关条目**: activate_targeted_decision（Effect）；targeted_legitimacy_daily（Modifier）；remove_decision（Effect）；activate_decision（Effect）；unlock_decision_tooltip（Effect）；remove_decision_on_cooldown（Effect）；unlock_decision_category_tooltip（Effect）；has_decision（Trigger）

---

## remove_trait

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

remove trait from specified list to character.

```pdx
remove_trait = {
	character = GER_character_token # optional if inside character scope
	trait = brilliant_strategist
	slot = political_advisor #Only required for updating advisor
	ideology = fascism_ideology #Only required for updating country leader
}
```

Source: Effects Documentation

**相关条目**: add_trait（Effect）；add_max_trait（Effect）；add_random_trait（Effect）；complete_mio_trait（Effect）；add_scientist_trait（Effect）；add_unit_leader_trait（Effect）；remove_ideas_with_trait（Effect）；add_country_leader_trait（Effect）

---

## remove_unit_leader

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

remove a unit leader ( remove_unit_leader=ID )

```pdx
remove_unit_leader = 70
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: every_unit_leader（Effect）；unit_leader_event（Effect）；random_unit_leader（Effect）；clr_unit_leader_flag（Effect）；set_unit_leader_flag（Effect）；add_unit_leader_trait（Effect）；modify_unit_leader_flag（Effect）；remove_unit_leader_role（Effect）

---

## remove_unit_leader_role

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

Remove unit leader role to character

Example:

```pdx
remove_corps_commander_role = {
	character = GER_Character_token
}
```

```pdx
remove_corps_commander_role = yes # inside a character scope
```

Source: Effects Documentation

**相关条目**: add_country_leader_role（Effect）；remove_country_leader_role（Effect）；every_unit_leader（Effect）；unit_leader_event（Effect）；random_unit_leader（Effect）；remove_unit_leader（Effect）；clr_unit_leader_flag（Effect）；set_unit_leader_flag（Effect）

---

## remove_unit_leader_trait

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Remove trait from unit leader

Example:

```pdx
SOV_konstantin_rokossovsky = { remove_unit_leader_trait = media_personality }
```

Source: Effects Documentation

**相关条目**: add_unit_leader_trait（Effect）；replace_unit_leader_trait（Effect）；add_timed_unit_leader_trait（Effect）；add_country_leader_trait（Effect）；remove_country_leader_trait（Effect）；add_random_valid_trait_from_unit（Effect）；has_country_leader_with_trait（Trigger）；every_unit_leader（Effect）

---

## remove_wargoal

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

removes war goal type targetting nation targetExample:

```pdx
remove_wargoal = {
	type = take_state
	target = FRA
}
```

Source: Effects Documentation

**相关条目**: create_wargoal（Effect）；has_wargoal_against（Trigger）；generate_wargoal_tension（Modifier）；has_war_with_wargoal_against（Trigger）；is_justifying_wargoal_against（Trigger）；generate_wargoal_tension_against（Modifier）

---

## replace_unit_leader_trait

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

add trait to unit leader

```pdx
replace_unit_leader_trait = {
    trait = old_guard
    replace = brilliant_strategist
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_unit_leader_trait（Effect）；remove_unit_leader_trait（Effect）；add_timed_unit_leader_trait（Effect）；add_country_leader_trait（Effect）；remove_country_leader_trait（Effect）；add_random_valid_trait_from_unit（Effect）；has_country_leader_with_trait（Trigger）；every_unit_leader（Effect）

---

## reseed_division_commander

> 路径: Effects
> **支持作用域**: Not listed
> **支持目标**: none

reseed_division_commander = 9999 [Debug & Testing Effect]

```pdx
reseed_division_commander = 760
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: create_corps_commander（Effect）；add_corps_commander_role（Effect）；add_naval_commander_role（Effect）；add_divisional_commander_xp（Effect）；is_corps_commander（Trigger）；max_commander_army_size（Modifier）；female_divisional_commander_chance（Modifier）；division_template（Effect）

---

## reserve_dynamic_country

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: any

reserves a dynamic country so it won't be recycled for civil wars. A dynamic country with no owned states must be reserved after it is created and unreserved once it is no longer going to be used. example :

```pdx
reserve_dynamic_country = yes
```

```pdx
reserve_dynamic_country = no
```

Source: Effects Documentation

**相关条目**: create_dynamic_country（Effect）；is_dynamic_country（Trigger）；add_dynamic_modifier（Effect）；remove_dynamic_modifier（Effect）；force_update_dynamic_modifier（Effect）；has_dynamic_modifier（Trigger）；annex_country（Effect）；country_event（Effect）

---

## reset_province_name

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

reset name of a province back to localization one.

```pdx
reset_province_name = 325
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: reset_state_name（Effect）；set_province_name（Effect）；set_party_name（Effect）；set_state_name（Effect）；set_leader_name（Effect）；set_faction_name（Effect）；set_mio_name_key（Effect）；set_character_name（Effect）

---

## reset_state_name

> 路径: Effects
> **支持作用域**: State
> **支持目标**: none

```pdx
reset_state_name = yes
```

Resets the current states name to the original one

Source: Effects Documentation

**相关条目**: reset_province_name（Effect）；set_state_name（Effect）；set_party_name（Effect）；set_leader_name（Effect）；set_faction_name（Effect）；set_mio_name_key（Effect）；set_province_name（Effect）；set_character_name（Effect）

---

## resize_array

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Resizes array

Example:

```pdx
resize_array = {
	array = array_name
	value = 42 #optional, if not specified and array grows the new elements are set to this (default 0)
	size = 3 #if higher than old size, new elements are added to end. otherwise last elements are removed to match to new size
}
```

```pdx
#shorter usage: resize_array = { array_name = 3 }
```

Source: Effects Documentation

**相关条目**: resize_temp_array（Effect）；clear_array（Effect）；add_to_array（Effect）；clear_temp_array（Effect）；add_to_temp_array（Effect）；remove_from_array（Effect）；find_lowest_in_array（Effect）

---

## resize_temp_array

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Resizes a temp array

Example:

```pdx
resize_temp_array = {
	array = array_name
	value = 42 #optional, if not specified and array grows the new elements are set to this (default 0)
	size = 3 #if higher than old size, new elements are added to end. otherwise last elements are removed to match to new size
}
```

```pdx
#shorter usage: resize_temp_array = { array_name = 3 }
```

Source: Effects Documentation

**相关条目**: resize_temp_array（Trigger）；resize_array（Effect）；clear_temp_array（Effect）；add_to_temp_array（Effect）；remove_from_temp_array（Effect）

---

## retire

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Retires character, use in character scope

```pdx
retire = yes
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: retire_character（Effect）；retire_country_leader（Effect）；retire_ideology_leader（Effect）

---

## retire_character

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Un-assigns a character from a nation and all its corresponding jobs, advisor, unit leader, country leader

Example:

```pdx
retire_character = GER_Character_Token
```

Source: Effects Documentation

**相关条目**: retire（Effect）；retire_country_leader（Effect）；retire_ideology_leader（Effect）；every_character（Effect）；random_character（Effect）；promote_character（Effect）；recruit_character（Effect）；clr_character_flag（Effect）

---

## retire_country_leader

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

retires a country leader and removes him as leader of his party, making the next in line the new party and country leader

```pdx
retire_country_leader = yes
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: retire_ideology_leader（Effect）；kill_country_leader（Effect）；create_country_leader（Effect）；add_country_leader_role（Effect）；set_country_leader_name（Effect）；add_country_leader_trait（Effect）；remove_country_leader_role（Effect）；swap_country_leader_traits（Effect）

---

## retire_ideology_leader

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

kills a ideology leader and removes him completely, making the next in line the new party leader

```pdx
retire_ideology_leader = fascism
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: retire_country_leader（Effect）；kill_ideology_leader（Effect）；set_country_leader_ideology（Effect）；has_country_leader_ideology（Trigger）；retire（Effect）；retire_character（Effect）；has_ideology（Trigger）；ideology_groups（Dynamic Variable）

---

## reverse_add_opinion_modifier

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: any

Add opinion modifier(s) to target(s)

```pdx
reverse_add_opinion_modifier = {
    target = GER
    modifier = faction_traitor
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_opinion_modifier（Effect）；remove_opinion_modifier（Effect）；has_opinion_modifier（Trigger）；opinion（Dynamic Variable）；has_opinion（Trigger）；opinion_gain_monthly（Modifier）；trade_opinion_factor（Modifier）；opinion_gain_monthly_factor（Modifier）

---

## round_temp_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Rounds a temporary variable

Example:

```pdx
round_temp_variable = num_dogs
```

Source: Effects Documentation

**相关条目**: round_temp_variable（Trigger）；round_variable（Effect）；set_temp_variable（Effect）；clamp_temp_variable（Effect）；add_to_temp_variable（Effect）；divide_temp_variable（Effect）；modulo_temp_variable（Effect）；multiply_temp_variable（Effect）

---

## round_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Rounds a variable

Example:

```pdx
round_variable = num_dogs
```

Source: Effects Documentation

**相关条目**: round_temp_variable（Effect）；set_variable（Effect）；clamp_variable（Effect）；clear_variable（Effect）；add_to_variable（Effect）；divide_variable（Effect）；modulo_variable（Effect）

---

## save_event_target_as

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

save an event target

```pdx
capital_scope = {
    save_event_target_as = my_state
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: save_global_event_target_as（Effect）；clear_global_event_target（Effect）；has_event_target（Trigger）；news_event（Effect）；state_event（Effect）；country_event（Effect）；unit_leader_event（Effect）；event_option_tooltip（Effect）

---

## save_global_event_target_as

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

save a global event target

```pdx
random_other_country = {
    save_global_event_target_as = my_country
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: save_event_target_as（Effect）；clear_global_event_target（Effect）；clear_global_event_targets（Effect）；has_event_target（Trigger）；news_event（Effect）；state_event（Effect）；country_event（Effect）；unit_leader_event（Effect）

---

## scoped_play_song

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Plays song from database only on in current scope's player

```pdx
scoped_play_song = "general_peace_1"
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: play_song（Effect）；scoped_sound_effect（Effect）

---

## scoped_sound_effect

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Plays sound effect only on in current scope's player

```pdx
scoped_sound_effect = "boom"
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: sound_effect（Effect）；scoped_play_song（Effect）；meta_effect（Effect）；hidden_effect（Effect）；effect_tooltip（Effect）；for_loop_effect（Effect）；while_loop_effect（Effect）；custom_effect_tooltip（Effect）

---

## select_tech_tree_icon_origin

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Override tech tree to use other countries icons

Source: Effects Documentation

**相关条目**: set_mio_icon（Effect）；can_select_trait（Trigger）；load_focus_tree（Effect）；mark_focus_tree_layout_dirty（Effect）；mark_technology_tree_layout_dirty（Effect）；has_focus_tree（Trigger）；add_tech_bonus（Effect）；steal_random_tech_bonus（Effect）

---

## send_embargo

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

embargos specified tag

```pdx
send_embargo = ITA
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: break_embargo（Effect）；embargo_cost_factor（Modifier）；embargo_threshold_factor（Modifier）；send_equipment（Effect）；send_equipment_fraction（Effect）；send_volunteer_size（Modifier）；send_volunteer_factor（Modifier）；send_volunteers_tension（Modifier）

---

## send_equipment

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Sends to target scope specified amount of equipment.

```pdx
send_equipment = {
    equipment = infantry_equipment
    amount = 100
    target = GER
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: send_equipment_fraction（Effect）；send_embargo（Effect）；send_volunteer_size（Modifier）；send_volunteer_factor（Modifier）；send_volunteers_tension（Modifier）；send_volunteer_divisions_required（Modifier）；ai_strategy_send_volunteers_desire（Dynamic Variable）；add_equipment_bonus（Effect）

---

## send_equipment_fraction

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Sends to target scope specified fraction of equipment.

Example:

```pdx
send_equipment_fraction = {
	target = FROM
	value = 0.3 # Clamped in code to the range [0,1].
}
```

Source: Effects Documentation

**相关条目**: set_equipment_fraction（Effect）；send_equipment（Effect）；transfer_units_fraction（Effect）；send_embargo（Effect）；send_volunteer_size（Modifier）；send_volunteer_factor（Modifier）；send_volunteers_tension（Modifier）；send_volunteer_divisions_required（Modifier）

---

## set_air_oob

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Registers an Order of Battle (OOB) file to be loaded for a country at game start, replacing any previously registered OOB (with key "air") on that country.

Only intended to be used within history files.

Example:

```pdx
set_air_oob = "ENG_1936_Air"
```

Source: Effects Documentation

**相关条目**: set_oob（Effect）；load_oob（Effect）；set_keyed_oob（Effect）；set_naval_oob（Effect）；air_experience（Effect）；air_chief（Dynamic Variable）；air_intel（Dynamic Variable）；is_air_chief（Trigger）

---

## set_autonomy

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

makes autonomy of specified level and country.

Example:

```pdx
set_autonomy = {
	target=ENG
	autonomy_state = autonomy_puppet
	freedom_level=0.5
	end_wars  = yes # default yes. will not cancel non-civil wars if set to no
	end_civil_wars = yes # default yes. will not cancel civil wars if set to no
}
```

Source: Effects Documentation

**相关条目**: release_autonomy（Effect）；add_autonomy_ratio（Effect）；add_autonomy_score（Effect）；autonomy_gain（Modifier）；autonomy_ratio（Dynamic Variable）；has_autonomy_state（Trigger）；autonomy_gain_trade（Modifier）；autonomy_gain_warscore（Modifier）

---

## set_border_war

> 路径: Effects
> **支持作用域**: State
> **支持目标**: none

starts a border war in a state with neighbouring state that also has border war

```pdx
set_border_war = yes
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: start_border_war（Effect）；cancel_border_war（Effect）；finalize_border_war（Effect）；set_border_war_data（Effect）；is_border_war（Trigger）；has_border_war（Trigger）；has_border_war_with（Trigger）；has_border_war_between（Trigger）

---

## set_border_war_data

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

update border war properties

```pdx
set_border_war_data = {
    attacker = 527
    defender = 408
    defender_modifier = 0.15
    combat_width = 100
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: set_border_war（Effect）；start_border_war（Effect）；cancel_border_war（Effect）；finalize_border_war（Effect）；is_border_war（Trigger）；has_border_war（Trigger）；has_border_war_with（Trigger）；has_border_war_between（Trigger）

---

## set_building_level

> 路径: Effects
> **支持作用域**: State
> **支持目标**: none

Sets specific level of a building construction for amount of levels in specified state or province

```pdx
set_building_level = {
    type = infrastructure
    level = 10
    instant_build = yes
}
set_building_level = {
    type = bunker
    level = 3
    province = {
        all_provinces = yes
        limit_to_border = yes
        level < 3
    }
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: damage_building（Effect）；remove_building（Effect）；add_offsite_building（Effect）；add_building_construction（Effect）；modify_building_resources（Effect）；add_extra_state_shared_building_slots（Effect）；construct_building_in_random_province（Effect）；Building（Localization Object）

---

## set_can_be_fired_in_advisor_role

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

Set the value (yes/no) to the "can be fired" flag in Advisor Role. When set to No, the advisor cannot be fired once hired.

Example:

```pdx
some_country_scope = {
	set_can_be_fired_in_advisor_role = {
		character = my_character_token # or keyword, variable...
		slot = political_advisor # mandatory if the character has several advisor role
		value = no
	}
}
```

```pdx
some_character_scope = {
	set_can_be_fired_in_advisor_role = {
		slot = political_advisor # mandatory if the character has several advisor role
		value = no
	}
}
```

Source: Effects Documentation

**相关条目**: advisor_can_be_fired（Trigger）；add_advisor_role（Effect）；remove_advisor_role（Effect）；has_advisor_role（Trigger）；add_scientist_role（Effect）；remove_scientist_role（Effect）；add_field_marshal_role（Effect）；add_country_leader_role（Effect）

---

## set_capital

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

move capital to state

Example:

```pdx
set_capital = {
	state = 1234
	remember_old_capital = no #default = yes
}
```

Source: Effects Documentation

**相关条目**: capital（Dynamic Variable）；is_capital（Trigger）；navy_capital_ship_attack_factor（Modifier）；navy_capital_ship_defence_factor（Modifier）；total_equipment_produced_capital_ship（Dynamic Variable）；navy_capital_ship_attack_factor_against（Modifier）；navy_capital_ship_defence_factor_against（Modifier）

---

## set_character_flag

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

set character flag

```pdx
set_character_flag = my_flag
set_character_flag = {
    flag = my_flag
    days = 123
    value = 1
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: clr_character_flag（Effect）；modify_character_flag（Effect）；has_character_flag（Trigger）；every_character（Effect）；random_character（Effect）；retire_character（Effect）；promote_character（Effect）；recruit_character（Effect）

---

## set_character_name

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

"set name for the target character. Either localization key or direct name.

example:

```pdx
set_character_name = {
	character = my_character # optional, use if not in a character scope
	name = my_name # either loc key or direct name
}
```

```pdx
my_character = {
	set_character_name = my_name # only possible in character scope
}
```

Source: Effects Documentation

**相关条目**: character_name（Localization Formatter）；set_party_name（Effect）；set_state_name（Effect）；set_leader_name（Effect）；reset_state_name（Effect）；set_faction_name（Effect）；set_mio_name_key（Effect）；set_province_name（Effect）

---

## set_collaboration

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Sets the collaboration in a target country with our currently scoped country

```pdx
GER = {
	set_collaboration = {
		target = POL
		value = 0.3
	}
}
```

Source: Effects Documentation

**相关条目**: add_collaboration（Effect）；has_collaboration（Trigger）

---

## set_compliance

> 路径: Effects
> **支持作用域**: State
> **支持目标**: any

set compliance of a state. Example: set_compliance = 30

Source: Effects Documentation

**相关条目**: add_compliance（Effect）；add_state_resistance_compliance_modifier（Effect）；remove_state_resistance_compliance_modifier（Effect）；compliance（Trigger）；compliance_gain（Modifier）；core_compliance（Trigger）

---

## set_cosmetic_tag

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Sets country cosmetic tag.

Example:

```pdx
INS = { set_cosmetic_tag = IN1 }
```

Source: Effects Documentation

**相关条目**: drop_cosmetic_tag（Effect）；has_cosmetic_tag（Trigger）；change_tag_from（Effect）；remove_exile_tag（Effect）；every_country_with_original_tag（Effect）；random_country_with_original_tag（Effect）；tag（Trigger）；original_tag（Trigger）

---

## set_country_flag

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

set country flag

```pdx
set_country_flag = my_flag
set_country_flag = {
    flag = my_flag
    days = 123
    value = 1
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: clr_country_flag（Effect）；modify_country_flag（Effect）；has_country_flag（Trigger）；clr_mio_flag（Effect）；set_mio_flag（Effect）；clr_state_flag（Effect）；set_state_flag（Effect）；clr_global_flag（Effect）

---

## set_country_leader_description

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: any

changes the description of country leader. no tooltip is generated

```pdx
set_country_leader_name = {
	ideology = neutrality # can be ommitted. if so it will change the portrait of current ruler
	desc = "DESC_KEY"
}
```

Source: Effects Documentation

**相关条目**: set_leader_description（Effect）；kill_country_leader（Effect）；create_country_leader（Effect）；retire_country_leader（Effect）；add_country_leader_role（Effect）；set_country_leader_name（Effect）；add_country_leader_trait（Effect）；remove_country_leader_role（Effect）

---

## set_country_leader_ideology

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

change the ideology of active leader

```pdx
set_country_leader_ideology = socialism
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: has_country_leader_ideology（Trigger）；kill_ideology_leader（Effect）；retire_ideology_leader（Effect）；kill_country_leader（Effect）；create_country_leader（Effect）；retire_country_leader（Effect）；add_country_leader_role（Effect）；set_country_leader_name（Effect）

---

## set_country_leader_name

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: any

changes the name of country leader. no tooltip is generated

```pdx
set_country_leader_name = {
	ideology = neutrality # can be ommitted. if so it will change the name of current ruler
	name = "James Boned"
}
```

Source: Effects Documentation

**相关条目**: set_leader_name（Effect）；kill_country_leader（Effect）；create_country_leader（Effect）；retire_country_leader（Effect）；add_country_leader_role（Effect）；add_country_leader_trait（Effect）；remove_country_leader_role（Effect）；swap_country_leader_traits（Effect）

---

## set_country_leader_portrait

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: any

changes the portrait of country leader. no tooltip is generated

```pdx
set_country_leader_name = {
	ideology = neutrality # can be ommitted. if so it will change the portrait of current ruler
	portrait = "GFX_portrait_italy_emperor_mussolini"
}
```

Source: Effects Documentation

**相关条目**: set_leader_portrait（Effect）；kill_country_leader（Effect）；create_country_leader（Effect）；retire_country_leader（Effect）；add_country_leader_role（Effect）；set_country_leader_name（Effect）；add_country_leader_trait（Effect）；remove_country_leader_role（Effect）

---

## set_demilitarized_zone

> 路径: Effects
> **支持作用域**: State
> **支持目标**: none

sets the demilitarized status for currently scoped state

```pdx
set_demilitarized_zone = yes
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: is_demilitarized_zone（Trigger）；pc_does_state_stack_demilitarized（Trigger）

---

## set_division_force_allow_recruiting

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Force allows division recruiting for a division template

Example:

```pdx
set_division_force_allow_recruiting = { division_template = <name> force_allow_recruiting = <bool (default:yes)> }
```

Source: Effects Documentation

**相关条目**: game_rules_allow_achievements（Trigger）；force_update_map_mode（Effect）；force_enable_resistance（Effect）；force_disable_resistance（Effect）；force_update_dynamic_modifier（Effect）；force_operative_leader_into_hiding（Effect）；division_template（Effect）；every_state_division（Effect）

---

## set_division_template_cap

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Set division cap for a division template

Example:

```pdx
set_division_template_cap = { division_template = <name> division_cap = <int (default:1)> }
```

Source: Effects Documentation

**相关条目**: clear_division_template_cap（Effect）；air_invasion_division_cap（Modifier）；naval_invasion_division_cap（Modifier）；division_template（Effect）；change_division_template（Effect）；set_division_template_lock（Effect）；add_units_to_division_template（Effect）；create_colonial_division_template（Effect）

---

## set_division_template_lock

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Set lock status for a division template

Example:

```pdx
set_division_template_lock = { division_template = <name> is_locked = <bool (default:true)> }
```

Source: Effects Documentation

**相关条目**: country_lock_all_division_template（Effect）；division_template（Effect）；change_division_template（Effect）；set_division_template_cap（Effect）；clear_division_template_cap（Effect）；add_units_to_division_template（Effect）；create_colonial_division_template（Effect）；division_has_majority_template（Trigger）

---

## set_entity_animation

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

sets the rotation of existing entity

```pdx
set_entity_animation = {
	id = 123 # id of entity
	animation = "shoot_lasers"
}
```

Source: Effects Documentation

**相关条目**: create_entity（Effect）；destroy_entity（Effect）；set_entity_scale（Effect）；set_entity_movement（Effect）；set_entity_position（Effect）；set_entity_rotation（Effect）

---

## set_entity_movement

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

sets the position & rotation of an existing entity using two coordinates

```pdx
set_entity_movement = {
	id = 123 # id of entity
	start = {
		# position can be set using following
		x = 42
		y = 21
		province = 123
		state = 42
		z = 3 #if wanted you can specify a z to shift height of the entity
	}
	target = {
		# position can be set using following
		x = 42
		y = 21
		province = 123
		state = 42
		z = 3 #if wanted you can specify a z to shift height of the entity
	}
	ratio = 0.5 # a ratio in between 0 - 1. the entity is positioned in between start & target position using this ratio
	rotation = 1.2 # angle in radio, entity is rotated using the direction and this angle is added after that
}
```

Source: Effects Documentation

**相关条目**: strike_force_movement_org_loss（Modifier）；create_entity（Effect）；destroy_entity（Effect）；set_entity_scale（Effect）；set_entity_position（Effect）；set_entity_rotation（Effect）；set_entity_animation（Effect）

---

## set_entity_position

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

sets the position of existing entity

```pdx
set_entity_position = {
	id = 123 # id of entity
	# position can be set using following
	x = 42
	y = 21
	province = 123
	state = 42
	z = 3 #if wanted you can specify a z to shift height of the entity
}
```

Source: Effects Documentation

**相关条目**: create_entity（Effect）；destroy_entity（Effect）；set_entity_scale（Effect）；set_entity_movement（Effect）；set_entity_rotation（Effect）；set_entity_animation（Effect）

---

## set_entity_rotation

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

sets the rotation of existing entity

```pdx
set_entity_rotation = {
	id = 123 # id of entity
	rotation = 0.23 # angle in radians
}
```

Source: Effects Documentation

**相关条目**: create_entity（Effect）；destroy_entity（Effect）；set_entity_scale（Effect）；set_entity_movement（Effect）；set_entity_position（Effect）；set_entity_animation（Effect）

---

## set_entity_scale

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

sets the scale of existing entity

```pdx
set_entity_scale = {
	id = 123 # id of entity
	scale = 5.0
}
```

Source: Effects Documentation

**相关条目**: energy_scale_per_trade_factory_export_factor（Modifier）；create_entity（Effect）；destroy_entity（Effect）；set_entity_movement（Effect）；set_entity_position（Effect）；set_entity_rotation（Effect）；set_entity_animation（Effect）

---

## set_equipment_fraction

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Modify all equipments by factor

```pdx
set_equipment_fraction = 0.5
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: send_equipment_fraction（Effect）；transfer_units_fraction（Effect）；send_equipment（Effect）；add_equipment_bonus（Effect）；add_equipment_subsidy（Effect）；add_equipment_production（Effect）；create_equipment_variant（Effect）；add_equipment_to_stockpile（Effect）

---

## set_equipment_version_number

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Changes current version number for a given equipment type to N.

The next equipment variant created from that type will have version number N+1.

#### Example

```pdx
set_equipment_version_number = {
	type = small_plane_airframe_1
	version = 4
}
```

Source: Effects Documentation

**相关条目**: send_equipment（Effect）；add_equipment_bonus（Effect）；add_equipment_subsidy（Effect）；set_equipment_fraction（Effect）；send_equipment_fraction（Effect）；add_equipment_production（Effect）；create_equipment_variant（Effect）；add_equipment_to_stockpile（Effect）

---

## set_faction_leader

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

set current country as leader of its faction

```pdx
set_faction_leader = yes
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: faction_leader（Dynamic Variable）；is_faction_leader（Trigger）；leave_faction（Effect）；add_to_faction（Effect）；create_faction（Effect）；add_faction_goal（Effect）；set_faction_name（Effect）；set_faction_rule（Effect）

---

## set_faction_manifest

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Changes current country's faction manifest, the previous manifest is removed.

### Examples

```pdx
TAG = {
	set_faction_manifest = faction_goal_id
}
```

Source: Effects Documentation

**相关条目**: faction_manifest_fulfillment（Trigger）；leave_faction（Effect）；add_to_faction（Effect）；create_faction（Effect）；add_faction_goal（Effect）；set_faction_name（Effect）；set_faction_rule（Effect）

---

## set_faction_member_upgrade_min

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Set a faction's minimal requirements for an faction member upgrade group

### Examples

```pdx
TAG = {
	set_faction_upgrade_min = {
		upgrade = TOKEN_TO_FACTION_MEMBER_UPGRADE
	}
}
```

Source: Effects Documentation

**相关条目**: every_faction_member（Effect）；set_faction_upgrade（Effect）；faction_upgrade_level（Trigger）；upgrade_intelligence_agency（Effect）；agency_upgrade_time（Modifier）；agency_upgrade_number（Trigger）；has_done_agency_upgrade（Trigger）

---

## set_faction_military_unlocked

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Sets wheter the current countries faction can make changes to the faction research section

### Examples

```pdx
TAG = {
	_set_faction_military_unlocked = yes
}
```

Source: Effects Documentation

**相关条目**: has_faction_military_unlocked（Trigger）；set_faction_research_unlocked（Effect）；has_faction_research_unlocked（Trigger）；number_of_unlocked_traits（Dynamic Variable）；give_military_access（Effect）；every_military_industrial_organization（Effect）；random_military_industrial_organization（Effect）；unlock_military_industrial_organization_tooltip（Effect）

---

## set_faction_name

> 路径: Effects
> **支持作用域**: StateCountry
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

set_faction_name = NEW_LOC_KEY. Sets the faction name to whatever the new key localises to.

```pdx
set_faction_name = SOME_LOC_KEY
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: set_party_name（Effect）；set_state_name（Effect）；set_leader_name（Effect）；reset_state_name（Effect）；set_mio_name_key（Effect）；set_province_name（Effect）；set_character_name（Effect）；reset_province_name（Effect）

---

## set_faction_research_unlocked

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Sets wheter the current countries faction can make changes to the faction research section

### Examples

```pdx
TAG = {
	set_faction_research_unlocked = yes
}
```

Source: Effects Documentation

**相关条目**: has_faction_research_unlocked（Trigger）；set_faction_military_unlocked（Effect）；has_faction_military_unlocked（Trigger）；number_of_unlocked_traits（Dynamic Variable）；add_research_slot（Effect）；set_research_slots（Effect）；add_mio_research_bonus（Effect）；set_mio_research_bonus（Effect）

---

## set_faction_rule

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Set a rule on the country's faction

### Examples

```pdx
TAG = {
	set_faction_rule = rule_id
}
```

Source: Effects Documentation

**相关条目**: set_rule（Effect）；clear_rule（Effect）；set_party_rule（Effect）；set_relation_rule（Effect）；add_relation_rule_override（Effect）；remove_relation_rule_override（Effect）；has_rule（Trigger）；has_game_rule（Trigger）

---

## set_faction_spymaster

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

set current country as spy master of its faction

```pdx
set_faction_spymaster = yes
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: is_spymaster（Trigger）；leave_faction（Effect）；add_to_faction（Effect）；create_faction（Effect）；add_faction_goal（Effect）；set_faction_name（Effect）；set_faction_rule（Effect）；dismantle_faction（Effect）

---

## set_faction_upgrade

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Set either a member upgrade for the specified tag

### Examples

```pdx
TAG = {
	set_faction_upgrade = token
}
```

Source: Effects Documentation

**相关条目**: set_faction_member_upgrade_min（Effect）；faction_upgrade_level（Trigger）；upgrade_intelligence_agency（Effect）；agency_upgrade_time（Modifier）；agency_upgrade_number（Trigger）；has_done_agency_upgrade（Trigger）；equipment_upgrade_xp_cost（Modifier）

---

## set_fuel

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

set fuel for country

```pdx
set_fuel = 400
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_fuel（Effect）；set_fuel_ratio（Effect）；fuel_k（Dynamic Variable）；has_fuel（Trigger）；max_fuel（Modifier）；fuel_cost（Modifier）；fuel_gain（Modifier）；fuel_ratio（Trigger）

---

## set_fuel_ratio

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Set country's current fuel ratio relative to its capacity

```pdx
set_fuel_ratio = 0.5
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: fuel_ratio（Trigger）；add_fuel（Effect）；set_fuel（Effect）；add_autonomy_ratio（Effect）；add_project_progress_ratio（Effect）；add_faction_influence_ratio（Effect）；raid_reduce_project_progress_ratio（Effect）

---

## set_garrison_strength

> 路径: Effects
> **支持作用域**: State
> **支持目标**: any

set initial garrison strength. Example: set_garrison_strength = 0.5

Source: Effects Documentation

**相关条目**: garrison_manpower_need（Trigger）；required_garrison_factor（Modifier）；resistance_damage_to_garrison（Modifier）；resistance_garrison_penetration_chance（Modifier）；resistance_damage_to_garrison_on_our_occupied_states（Modifier）；unit_strength（Trigger）；strength_ratio（Trigger）

---

## set_global_flag

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

set global flag

```pdx
set_global_flag = my_flag
set_global_flag = {
    flag = my_flag
    days = 123
    value = 1
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: clr_global_flag（Effect）；modify_global_flag（Effect）；has_global_flag（Trigger）；global_every_army_leader（Effect）；clear_global_event_target（Effect）；clear_global_event_targets（Effect）；save_global_event_target_as（Effect）；global_building_slots（Modifier）

---

## set_grand_doctrine

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Activate (unlock and assign) the specified grand doctrine

### Examples

```pdx
GER = {
	set_grand_doctrine = mobile_warfare
}
```

Source: Effects Documentation

**相关条目**: has_any_grand_doctrine（Trigger）；set_sub_doctrine（Effect）；add_doctrine_cost_reduction（Effect）；has_doctrine（Trigger）；land_doctrine_level（Trigger）；air_doctrine_cost_factor（Modifier）；land_doctrine_cost_factor（Modifier）

---

## set_keyed_oob

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Registers an Order of Battle (OOB) file to be loaded for a country at game start, replacing any previously registered OOB (with the given key) on that country.

Only intended to be used within history files.

Example:

```pdx
set_keyed_oob = {
	key = naval
	name = "ENG_1936_Naval"
}
```

Source: Effects Documentation

**相关条目**: set_oob（Effect）；load_oob（Effect）；set_air_oob（Effect）；set_naval_oob（Effect）

---

## set_leader_description

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: any

changes the description of unit leader. no tooltip is generated

```pdx
set_leader_description = "DESC_KEY"
```

Source: Effects Documentation

**相关条目**: set_country_leader_description（Effect）；party_leader（Effect）；demote_leader（Effect）；promote_leader（Effect）；set_leader_name（Effect）；every_army_leader（Effect）；every_navy_leader（Effect）；every_unit_leader（Effect）

---

## set_leader_name

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: any

changes the name of unit leader. no tooltip is generated

```pdx
set_leader_name = "James Boned"
```

Source: Effects Documentation

**相关条目**: set_country_leader_name（Effect）；set_party_name（Effect）；set_state_name（Effect）；reset_state_name（Effect）；set_faction_name（Effect）；set_mio_name_key（Effect）；set_province_name（Effect）；set_character_name（Effect）

---

## set_leader_portrait

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: any

changes the portrait of unit leader. no tooltip is generated

```pdx
set_leader_portrait = "GFX_portrait_italy_emperor_mussolini"
```

Source: Effects Documentation

**相关条目**: set_country_leader_portrait（Effect）；party_leader（Effect）；demote_leader（Effect）；promote_leader（Effect）；set_leader_name（Effect）；every_army_leader（Effect）；every_navy_leader（Effect）；every_unit_leader（Effect）

---

## set_legitimacy

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

set_legitimacy = 10. Sets legitimacy on scope country to specified value. Value has to be 0-100.

```pdx
set_legitimacy = 10
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_legitimacy（Effect）；legitimacy（Dynamic Variable）；has_legitimacy（Trigger）；legitimacy_daily（Modifier）；legitimacy_gain_factor（Modifier）；targeted_legitimacy_daily（Modifier）

---

## set_major

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Sets mandatory major country flag. A country can still become a major if their industry is strong enough and they are not a subject.

Example:

```pdx
DEN = { set_major = yes }
```

Source: Effects Documentation

**相关条目**: is_major（Trigger）；has_war_with_major（Trigger）；army_attack_against_major_factor（Modifier）；army_defence_against_major_factor（Modifier）；army_breakthrough_against_major_factor（Modifier）；justify_war_goal_when_in_major_war_time（Modifier）

---

## set_mio_design_team_assign_cost

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Set the daily PP cost to assign to research in the military industrial organization in scope.

This changes the base value. Modifiers will still apply over it.

Input value cannot be negative.

ex:

```pdx
mio:my_mio = {
	set_mio_design_team_assign_cost = 0.3
	set_mio_design_team_assign_cost = var:my_number_var
}
```

Source: Effects Documentation

**相关条目**: add_mio_design_team_assign_cost（Effect）；military_industrial_organization_design_team_assign_cost（Modifier）；add_mio_design_team_change_cost（Effect）；set_mio_design_team_change_cost（Effect）；military_industrial_organization_design_team_change_cost（Modifier）；add_mio_industrial_manufacturer_assign_cost（Effect）；set_mio_industrial_manufacturer_assign_cost（Effect）；add_design_template_bonus（Effect）

---

## set_mio_design_team_change_cost

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Set the XP cost to change MIO in equipment designer for the military industrial organization in scope.

This changes the base value. Modifiers will still apply over it.

Input value cannot be negative.

ex:

```pdx
mio:my_mio = {
	set_mio_design_team_change_cost = 3
	set_mio_design_team_change_cost = var:my_number_var
}
```

Source: Effects Documentation

**相关条目**: add_mio_design_team_assign_cost（Effect）；add_mio_design_team_change_cost（Effect）；set_mio_design_team_assign_cost（Effect）；military_industrial_organization_design_team_assign_cost（Modifier）；military_industrial_organization_design_team_change_cost（Modifier）；add_design_template_bonus（Effect）；has_design_based_on（Trigger）；<Equipment>_design_cost_factor（Modifier）

---

## set_mio_flag

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: none

Set flag in the military industrial organization in scope.

ex:

```pdx
var:my_mio_var = {
	set_mio_flag = my_flag
	set_mio_flag = {
		flag = my_flag (mandatory)
		value = 3 (optional, default = 1)
		days = 12 (optional, default = 0. if > 0, the flag will be deleted after this number of days)
	}
}
```

Source: Effects Documentation

**相关条目**: clr_mio_flag（Effect）；modify_mio_flag（Effect）；has_mio_flag（Trigger）；clr_state_flag（Effect）；set_state_flag（Effect）；clr_global_flag（Effect）；set_global_flag（Effect）；clr_country_flag（Effect）

---

## set_mio_funds

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Set the amount of funds for the military industrial organization in scope.

Input value cannot be negative.

If the new total funds go over the Size Up limit, the MIO will gain size(s).

ex:

```pdx
var:my_mio_var = {
	set_mio_funds = 100
	set_mio_funds = var:my_number_var
}
```

Source: Effects Documentation

**相关条目**: add_mio_funds（Effect）；add_mio_funds_gain_factor（Effect）；set_mio_funds_gain_factor（Effect）；funds（Dynamic Variable）；military_industrial_organization_funds_gain（Modifier）；add_mio_size（Effect）；clr_mio_flag（Effect）；set_mio_flag（Effect）

---

## set_mio_funds_gain_factor

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Set the factor applied when gaining funds in the military industrial organization in scope.

This changes the base value. Modifiers will still apply over it.

Input value cannot be negative.

ex:

```pdx
mio:my_mio = {
	set_mio_funds_gain_factor = 0.9
	set_mio_funds_gain_factor = var:my_number_var
}
```

Source: Effects Documentation

**相关条目**: add_mio_funds_gain_factor（Effect）；add_mio_funds（Effect）；set_mio_funds（Effect）；military_industrial_organization_funds_gain（Modifier）；funds（Dynamic Variable）；add_mio_size（Effect）；clr_mio_flag（Effect）；set_mio_flag（Effect）

---

## set_mio_icon

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Set the icon GFX for the military industrial organization in scope.

ex:

```pdx
mio:my_mio = {
	set_mio_icon = MY_NEW_MIO_ICON_GFX
}
```

Source: Effects Documentation

**相关条目**: select_tech_tree_icon_origin（Effect）；add_mio_size（Effect）；clr_mio_flag（Effect）；set_mio_flag（Effect）；add_mio_funds（Effect）；set_mio_funds（Effect）；modify_mio_flag（Effect）；set_mio_name_key（Effect）

---

## set_mio_industrial_manufacturer_assign_cost

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Set the daily PP cost to assign to production line in the military industrial organization in scope.

This changes the base value. Modifiers will still apply over it.

Input value cannot be negative.

ex:

```pdx
mio:my_mio = {
	set_mio_industrial_manufacturer_assign_cost = 0.3
	set_mio_industrial_manufacturer_assign_cost = var:my_number_var
}
```

Source: Effects Documentation

**相关条目**: add_mio_industrial_manufacturer_assign_cost（Effect）；military_industrial_organization_industrial_manufacturer_assign_cost（Modifier）；military_industrial_organization_design_team_assign_cost（Modifier）；add_mio_design_team_assign_cost（Effect）；set_mio_design_team_assign_cost（Effect）；assign_army_leader_cp_cost（Modifier）；assign_navy_leader_cp_cost（Modifier）；can_assign_supportive_scientist_to_faction（Trigger）

---

## set_mio_name_key

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Set the localisation key used to generate the name of the military industrial organization in scope.

The localisation key may be a scripted localisation (triggers evaluated in MIO scope).

ex:

```pdx
mio:my_mio = {
	set_mio_name_key = MY_NEW_MIO_NAME_KEY
}
```

Source: Effects Documentation

**相关条目**: set_party_name（Effect）；set_state_name（Effect）；set_leader_name（Effect）；reset_state_name（Effect）；set_faction_name（Effect）；set_province_name（Effect）；set_character_name（Effect）；reset_province_name（Effect）

---

## set_mio_policy_cooldown

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Set the base cooldown (in days) after attaching a policy in the MIO policy, found in country in scope with input policy

token. This changes the base value. Modifiers will still apply over it.

Input value cannot be negative.

ex:

```pdx
SOV = {
	set_mio_policy_cooldown = {
		policy = my_policy_token
		value = 3
	}
	set_mio_policy_cooldown = {
		policy = my_policy_token
		value = var:my_number_var
	}
}
```

Source: Effects Documentation

**相关条目**: add_mio_policy_cooldown（Effect）；military_industrial_organization_policy_cooldown（Modifier）；add_mio_policy_cost（Effect）；set_mio_policy_cost（Effect）；unlock_mio_policy_tooltip（Effect）；has_mio_policy（Trigger）；has_mio_policy_active（Trigger）；remove_decision_on_cooldown（Effect）

---

## set_mio_policy_cost

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Set the base cost (in PP) for attaching a policy in the MIO policy, found in country in scope with input policy

token. This changes the base value. Modifiers will still apply over it.

Input value cannot be negative.

ex:

```pdx
SOV = {
	set_mio_policy_cost = {
		policy = my_policy_token
		value = 3
	}
	set_mio_policy_cost = {
		policy = my_policy_token
		value = var:my_number_var
	}
}
```

Source: Effects Documentation

**相关条目**: add_mio_policy_cost（Effect）；add_mio_policy_cooldown（Effect）；set_mio_policy_cooldown（Effect）；unlock_mio_policy_tooltip（Effect）；has_mio_policy（Trigger）；has_mio_policy_active（Trigger）；ai_strategy_occupation_policy（Dynamic Variable）；military_industrial_organization_policy_cost（Modifier）

---

## set_mio_research_bonus

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Set the research bonus in the military industrial organization in scope.

This changes the base value. Modifiers will still apply over it.

Input value cannot be negative.

ex:

```pdx
mio:my_mio = {
	set_mio_research_bonus = 0.3
	set_research_bonus = var:my_number_var
}
```

Source: Effects Documentation

**相关条目**: add_mio_research_bonus（Effect）；research_bonus（Dynamic Variable）；scientist_research_bonus_factor（Modifier）；research_sharing_per_country_bonus（Modifier）；research_sharing_per_country_bonus_factor（Modifier）；military_industrial_organization_research_bonus（Modifier）；has_mio_research_category（Trigger）；add_research_slot（Effect）

---

## set_mio_size_up_requirement_factor

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Set to the factor applied to funds required to size up in the military industrial organization in scope.

This changes the base value. Modifiers will still apply over it.

Input value cannot be negative.

ex:

```pdx
mio:my_mio = {
	set_mio_size_up_requirement_factor = 0.9
	set_mio_size_up_requirement_factor = var:my_number_var
}
```

Source: Effects Documentation

**相关条目**: add_mio_size_up_requirement_factor（Effect）；military_industrial_organization_size_up_requirement（Modifier）；add_mio_size（Effect）；has_mio_size（Trigger）；air_manpower_requirement_factor（Modifier）；size（Dynamic Variable）；has_army_size（Trigger）；has_navy_size（Trigger）

---

## set_mio_task_capacity

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Set the maximum task capacity in the military industrial organization in scope.

This changes the base value. Modifiers will still apply over it.

Input value cannot be negative.

If the capacity is reduced and the MIO becomes over-assigned, the current tasks will be allowed.

It's only later that the player will feel the new restrictions.

ex:

```pdx
mio:my_mio = {
	set_mio_task_capacity = 3
	set_mio_task_capacity = var:my_number_var
}
```

Source: Effects Documentation

**相关条目**: add_mio_task_capacity（Effect）；max_task_capacity（Dynamic Variable）；military_industrial_organization_task_capacity（Modifier）；is_mio_assigned_to_task（Trigger）；transport_capacity（Modifier）；naval_invasion_capacity（Modifier）；army_fuel_capacity_factor（Modifier）；industrial_capacity_factory（Modifier）

---

## set_nationality

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

Transfer from one country to another for the character in scope.

Note that this is not related to operative nationalities added via add_nationality.

Note that for operative, this will temporarily lock their slot on the country of origin.

Examples:

```pdx
SOV = { # origin country
	my_character = {
		set_nationality = POL # target country
	}
	SOV = { # origin country
		set_nationality = {
			target_country = POL
			character = my_character
		}
	}
```

Source: Effects Documentation

**相关条目**: add_nationality（Effect）；has_nationality（Trigger）

---

## set_naval_oob

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Registers an Order of Battle (OOB) file to be loaded for a country at game start, replacing any previously registered OOB (with key "naval") on that country.

Only intended to be used within history files.

Example:

```pdx
set_naval_oob = "ENG_1936_Naval"
```

Source: Effects Documentation

**相关条目**: set_oob（Effect）；load_oob（Effect）；set_air_oob（Effect）；set_keyed_oob（Effect）；add_naval_commander_role（Effect）；naval_morale（Modifier）；naval_strike（Modifier）；naval_attrition（Modifier）

---

## set_occupation_law

> 路径: Effects
> **支持作用域**: StateCountry
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Sets the occupation law for an occupied country, occupied state, or the default occupation law of an occupying country.

- If THIS is a country and it's the same as the PREV country, then THIS's default law is set.

- If THIS is a country and it's different from the PREV country, then PREV's country law override for THIS is set.

- If THIS is a state, then PREV's state law override for THIS is set.

The token default_law is used to remove a country or state override, or to set a country's default law to the law defined with starting_law=yes.

Example:

```pdx
GER = { set_occupation_law = foreign_civilian_oversight }
```

```pdx
GER = { POL = { set_occupation_law = default_law } }
```

```pdx
GER = { 123 = { set_occupation_law = military_governor_occupation } }
```

Source: Effects Documentation

**相关条目**: set_occupation_law_where_available（Effect）；occupation_law（Trigger）；has_occupation_modifier（Trigger）；has_core_occupation_modifier（Trigger）；ai_strategy_occupation_policy（Dynamic Variable）

---

## set_occupation_law_where_available

> 路径: Effects
> **支持作用域**: StateCountry
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

See set_occupation_law for basic functionality. What differentiates this effect is that if the law is not available on the given level it will attempt to set it on a level below. I.e. if the law can't be set as the default law it will try to set it on each country, and if that fails it will try to set it on each state. Any existing law overrides below a level at which a law is successfully set will be cleared.

Example:

```pdx
ITA = { set_occupation_law_where_available = colonial_police } # Set law in all countries/states where it's available.
```

```pdx
ITA = { every_occupied_country = { set_occupation_law_where_available = default_law } } # Remove all country and state overrides.
```

Source: Effects Documentation

**相关条目**: set_occupation_law（Effect）；occupation_law（Trigger）；has_occupation_modifier（Trigger）；has_core_occupation_modifier（Trigger）；ai_strategy_occupation_policy（Dynamic Variable）；is_mio_available（Trigger）；is_mio_trait_available（Trigger）；max_available_manpower（Dynamic Variable）

---

## set_oob

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Registers an Order of Battle (OOB) file to be loaded for a country at game start, replacing any previously registered OOB (with no key) on that country.

Only intended to be used within history files.

Example:

```pdx
set_oob = "ENG_1936"
```

Source: Effects Documentation

**相关条目**: load_oob（Effect）；set_air_oob（Effect）；set_keyed_oob（Effect）；set_naval_oob（Effect）

---

## set_party_name

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

change partyname for an ideology in a country

```pdx
set_party_name = {
    ideology = neutrality
    long_name = GER_neutrality_party_kaiserreich_long
    name = GER_neutrality_party_kaiserreich
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: party_leader（Effect）；set_party_rule（Effect）；set_political_party（Effect）；set_state_name（Effect）；set_leader_name（Effect）；reset_state_name（Effect）；set_faction_name（Effect）；set_mio_name_key（Effect）

---

## set_party_rule

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds rule to the country's party.

```pdx
set_party_rule = {
	ideologly = communism # [Required] selection criteria for the party desc = desc_key # a description can be given to rule (you can get original tooltip using DESC key)
	can_not_declare_war = yes
}
```

Source: Effects Documentation

**相关条目**: set_rule（Effect）；clear_rule（Effect）；set_faction_rule（Effect）；set_relation_rule（Effect）；add_relation_rule_override（Effect）；remove_relation_rule_override（Effect）；party_leader（Effect）；set_party_name（Effect）

---

## set_political_party

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

set popularity of a political party

Example:

```pdx
set_political_party = {
	ideology = neutrality
	popularity = 50
}
```

Source: Effects Documentation

**相关条目**: party_leader（Effect）；set_party_name（Effect）；set_party_rule（Effect）；add_political_power（Effect）；set_political_power（Effect）；add_scaled_political_power（Effect）；party_popularity（Dynamic Variable）；party_popularity_100（Dynamic Variable）

---

## set_political_power

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

set political power for country

```pdx
set_political_power = 100
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: add_political_power（Effect）；add_scaled_political_power（Effect）；political_power（Dynamic Variable）；has_political_power（Trigger）；political_power_cost（Modifier）；political_power_gain（Modifier）；political_power_daily（Trigger）

---

## set_politics

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

set_politics:

ruling_party = key of new ruling ideology

```pdx
elections_allowed = yes/no
```

optional (renames the ruling party and displays correct loc):

```pdx
long_name = loc_key
```

```pdx
name = loc_key
```

Source: Effects Documentation

---

## set_popularities

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

set popularities for all ideologies in a country. If an ideology is not specified its popularity will be set to zero. The popularities specified must add up to exactly 100

Example:

```pdx
set_popularities = {
	neutrality = 54.5
	fascism = 45.5
}
```

Source: Effects Documentation

---

## set_portraits

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: none

set portraits for the target character. Syntax is similar to character files.

example:

```pdx
set_portraits = {
	character = my_character # optional, use if not in a character scope		army = { small ="MySmallCharacterGFX"}
	civilian = { large ="MyLargeCharacterGFX" }
}
```

Source: Effects Documentation

---

## set_power_balance

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

sets active power balance for country or sets parameters of the already active power balance

Example:

```pdx
set_power_balance = {
	id = power_balance_id
	left_side = left_side_id
	right_side = right_side_id
	set_default = yes/no # default = no
	set_value = 0.5 # if used, will set the new value of the power balance
}
```

Source: Effects Documentation

**相关条目**: remove_power_balance（Effect）；set_power_balance_gfx（Effect）；add_power_balance_value（Effect）；add_power_balance_modifier（Effect）；remove_power_balance_modifier（Effect）；remove_all_power_balance_modifiers（Effect）；has_power_balance（Trigger）；power_balance_daily（Modifier）

---

## set_power_balance_gfx

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

sets gfx for power balance side

Example:

```pdx
set_power_balance_gfx = {
	id = power_balance_id
	side = power_balance_side_id
	gfx = gfx_name
}
```

Source: Effects Documentation

**相关条目**: set_power_balance（Effect）；remove_power_balance（Effect）；add_power_balance_value（Effect）；add_power_balance_modifier（Effect）；remove_power_balance_modifier（Effect）；remove_all_power_balance_modifiers（Effect）；has_power_balance（Trigger）；power_balance_daily（Modifier）

---

## set_project_flag

> 路径: Effects
> **支持作用域**: Special Project
> **支持目标**: none

set project flag

```pdx
set_project_flag = my_flag
set_project_flag = {
    flag = my_flag
    days = 123
    value = 1
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: clr_project_flag（Effect）；modify_project_flag（Effect）；has_project_flag（Trigger）；complete_special_project（Effect）；add_project_progress_ratio（Effect）；raid_reduce_project_progress_ratio（Effect）；SpecialProject（Localization Object）；is_special_project_completed（Trigger）

---

## set_province_controller

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

set controller for province

```pdx
set_province_controller = 2999
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: set_state_province_controller（Effect）；set_state_controller（Effect）；set_state_controller_to（Effect）；goto_province（Effect）；set_province_name（Effect）；reset_province_name（Effect）；add_province_modifier（Effect）；remove_province_modifier（Effect）

---

## set_province_name

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

```pdx
set_province_name = { id = <province id> name = <string> } - Set name for a province
```

Source: Effects Documentation

**相关条目**: reset_province_name（Effect）；set_party_name（Effect）；set_state_name（Effect）；set_leader_name（Effect）；reset_state_name（Effect）；set_faction_name（Effect）；set_mio_name_key（Effect）；set_character_name（Effect）

---

## set_relation_rule

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THIS

DEPRECATED: See add_relation_rule_override

Source: Effects Documentation

**相关条目**: add_relation_rule_override（Effect）；remove_relation_rule_override（Effect）；diplomatic_relation（Effect）；add_relation_modifier（Effect）；remove_relation_modifier（Effect）；set_rule（Effect）；clear_rule（Effect）；set_party_rule（Effect）

---

## set_research_slots

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Sets the number of research slots

```pdx
set_research_slots = 4
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: amount_research_slots（Trigger）；original_research_slots（Trigger）；add_extra_state_shared_building_slots（Effect）；add_research_slot（Effect）；add_mio_research_bonus（Effect）；set_mio_research_bonus（Effect）

---

## set_resistance

> 路径: Effects
> **支持作用域**: State
> **支持目标**: any

set resistance of a state. Example: set_resistance = 30

Source: Effects Documentation

**相关条目**: add_resistance（Effect）；start_resistance（Effect）；cancel_resistance（Effect）；add_resistance_target（Effect）；force_enable_resistance（Effect）；force_disable_resistance（Effect）；remove_resistance_target（Effect）；add_state_resistance_compliance_modifier（Effect）

---

## set_rule

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Adds rule to country. This one overrides all other rules on country

```pdx
set_rule = {
	desc = desc_key # A description of why the rule is set (you can get original tooltip using DESC key)
	can_not_declare_war = yes
}
```

Source: Effects Documentation

**相关条目**: clear_rule（Effect）；set_party_rule（Effect）；set_faction_rule（Effect）；set_relation_rule（Effect）；add_relation_rule_override（Effect）；remove_relation_rule_override（Effect）；has_rule（Trigger）；has_game_rule（Trigger）

---

## set_stability

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Sets the stability to the country in scope. Example: set_stability = 80

Source: Effects Documentation

**相关条目**: add_stability（Effect）；stability（Dynamic Variable）；has_stability（Trigger）；stability_factor（Modifier）；stability_weekly（Modifier）；war_stability_factor（Modifier）；stability_weekly_factor（Modifier）

---

## set_state_category

> 路径: Effects
> **支持作用域**: State
> **支持目标**: none

Sets the category of a state

Example:

```pdx
set_state_category = large_town
```

Source: Effects Documentation

**相关条目**: has_state_category（Trigger）；unlock_decision_category_tooltip（Effect）；has_mio_research_category（Trigger）；<IdeaCategory>_category_type_cost_factor（Modifier）；modifier_army_sub_unit_category_special_forces_max_org_factor（Modifier）；modifier_army_sub_unit_category_rocket_artillery_attack_factor（Modifier）；goto_state（Effect）；every_state（Effect）

---

## set_state_controller

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

set controller for state

```pdx
set_state_controller = 345
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: set_state_controller_to（Effect）；set_state_province_controller（Effect）；set_province_controller（Effect）；controller（Dynamic Variable）；attrition_for_controller（Modifier）；local_supplies_for_controller（Modifier）；army_speed_factor_for_controller（Modifier）；equipment_capture_for_controller（Modifier）

---

## set_state_controller_to

> 路径: Effects
> **支持作用域**: State
> **支持目标**: THIS

Set controller of a state to a given country

Example:\n"

USA {

```pdx
random_core_state = {
	set_state_controller_to = JAM
}
```

Source: Effects Documentation

**相关条目**: set_state_controller（Effect）；set_state_province_controller（Effect）；set_province_controller（Effect）；controller（Dynamic Variable）；attrition_for_controller（Modifier）；local_supplies_for_controller（Modifier）；army_speed_factor_for_controller（Modifier）；equipment_capture_for_controller（Modifier）

---

## set_state_flag

> 路径: Effects
> **支持作用域**: State
> **支持目标**: none

set state flag

```pdx
set_state_flag = my_flag
set_state_flag = {
    flag = my_flag
    days = 123
    value = 1
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: clr_state_flag（Effect）；modify_state_flag（Effect）；has_state_flag（Trigger）；clr_mio_flag（Effect）；set_mio_flag（Effect）；clr_global_flag（Effect）；modify_mio_flag（Effect）；set_global_flag（Effect）

---

## set_state_name

> 路径: Effects
> **支持作用域**: State
> **支持目标**: none

```pdx
set_state_name = <string>
```

Set the current states name

Source: Effects Documentation

**相关条目**: reset_state_name（Effect）；set_party_name（Effect）；set_leader_name（Effect）；set_faction_name（Effect）；set_mio_name_key（Effect）；set_province_name（Effect）；set_character_name（Effect）；reset_province_name（Effect）

---

## set_state_owner

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

set owner for state

```pdx
set_state_owner = 345
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: set_state_owner_to（Effect）；add_contested_owner（Effect）；remove_contested_owner（Effect）；owner（Dynamic Variable）；has_contested_owner（Trigger）；is_owner_neighbor_of（Trigger）；goto_state（Effect）；every_state（Effect）

---

## set_state_owner_to

> 路径: Effects
> **支持作用域**: State
> **支持目标**: THIS

Set owner of a state to a given country

Example:\n"

USA {

```pdx
random_core_state = {
	set_state_owner_to = JAM
}
```

Source: Effects Documentation

**相关条目**: set_state_owner（Effect）；add_contested_owner（Effect）；remove_contested_owner（Effect）；owner（Dynamic Variable）；has_contested_owner（Trigger）；is_owner_neighbor_of（Trigger）；goto_state（Effect）；every_state（Effect）

---

## set_state_province_controller

> 路径: Effects
> **支持作用域**: State
> **支持目标**: any

sets the controller of provinces belong to a state and fullfils a condition. no tooltip is built

```pdx
set_state_province_controller = {
	controller = ITA
	limit = {
		# will be checked old controller of each province. will only update controller if true
	}
}
```

Source: Effects Documentation

**相关条目**: set_province_controller（Effect）；set_state_controller（Effect）；set_state_controller_to（Effect）；goto_province（Effect）；set_province_name（Effect）；reset_province_name（Effect）；add_province_modifier（Effect）；remove_province_modifier（Effect）

---

## set_sub_doctrine

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Activate (unlock and assign) the specified subdoctrine.

By default, the subdoctrine is assigned to the first matching track that the system can find.

However, you can also specify a specific folder and track index to assign the subdoctrine to, in case

the same track appears in multiple folders, or multiple times in the same folder

### Examples - SIMPLE VERSION

```pdx
GER = {
	set_sub_doctrine = mobile_infantry
}
```

### Examples - EXTENDED VERSION

```pdx
GER = {
	set_sub_doctrine = {
		sub_doctrine = mobile_infantry
		folder = land # Optional, in case you need to specify the folder
		track = 1 # Optional, in case you need to specify the track index within the folder.
		# Note that this is the track index (starting with 0) among ALL the tracks in the folder, not just the ones that match the subdoctrine.
		# So in a case where a grand doctrine has the tracks: 'infantry - armor - armor - operations', you would use
		# track = 1 to refer to the first armor track, and track = 2 to refer to the second armor track.
	}
}
```

Source: Effects Documentation

**相关条目**: set_grand_doctrine（Effect）；add_doctrine_cost_reduction（Effect）；has_doctrine（Trigger）；land_doctrine_level（Trigger）；has_any_grand_doctrine（Trigger）；air_doctrine_cost_factor（Modifier）；land_doctrine_cost_factor（Modifier）

---

## set_technology

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

sets technology level(s) on country. example : set_technology = {

```pdx
infantry_weapons = 1
```

```pdx
infantry_weapons1 = 1
```

```pdx
infantry_weapons2 = 1
```

```pdx
improved_infantry_weapons = 1
```

```pdx
popup = no # default is yes. if set to no, no pop up will display for player
```

Source: Effects Documentation

**相关条目**: inherit_technology（Effect）；mark_technology_tree_layout_dirty（Effect）；technology（Dynamic Variable）；is_researching_technology（Trigger）

---

## set_temp_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Sets a temp variable to a value, another variable, or a math expression .

`tooltip` can be used to override tooltip title with LEFT and RIGHT tokens.

### Examples

```pdx
set_temp_variable = { num_dogs = 42 }
```

```pdx
set_temp_variable = {
	var = num_dogs
	value = 42
	tooltip = loc_str_id_with_LEFT_and_RIGHT
}
```

```pdx
set_temp_variable = {
	num_dogs = { value = num_cats  multiply = 2  add = 1 }
}
```

Source: Effects Documentation

**相关条目**: set_temp_variable（Trigger）；clamp_temp_variable（Effect）；round_temp_variable（Effect）；add_to_temp_variable（Effect）；divide_temp_variable（Effect）；modulo_temp_variable（Effect）；multiply_temp_variable（Effect）；randomize_temp_variable（Effect）

---

## set_temp_variable_to_random

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

sets a temp variable to a random value. example

```pdx
set_temp_variable_to_random = num_dogs #sets num_dogs a random value between [0, 1)
```

```pdx
set_temp_variable_to_random = {
	var = num_dogs #variable to set
	min = 5 #default 0. value will be set in between [min, max)
	max = 10 #default 1. value will be set in between [min, max)
	integer = yes #default no. if yes the number value will be an integer
}
```

Source: Effects Documentation

**相关条目**: set_temp_variable_to_random（Trigger）；set_temp_variable（Effect）；clamp_temp_variable（Effect）；round_temp_variable（Effect）；add_to_temp_variable（Effect）；divide_temp_variable（Effect）；modulo_temp_variable（Effect）；multiply_temp_variable（Effect）

---

## set_truce

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Sets a truce between scope country and target for days duration.

Example set_truce = { target = GER days = 90 }

Source: Effects Documentation

**相关条目**: has_truce_with（Trigger）

---

## set_unit_leader_flag

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

set unit leader flag

This effect is deprecated in favor of set_character_flag.

```pdx
set_unit_leader_flag = my_flag
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: clr_unit_leader_flag（Effect）；modify_unit_leader_flag（Effect）；has_unit_leader_flag（Trigger）；every_unit_leader（Effect）；unit_leader_event（Effect）；random_unit_leader（Effect）；remove_unit_leader（Effect）；add_unit_leader_trait（Effect）

---

## set_unit_organization

> 路径: Effects
> **支持作用域**: Not listed
> **支持目标**: none

set unit organization to current * value: set_unit_organization = 0.5, values between 0 and 1

```pdx
set_unit_organization = 0.3
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: unit_organization（Trigger）；every_military_industrial_organization（Effect）；random_military_industrial_organization（Effect）；unlock_military_industrial_organization_tooltip（Effect）；paradrop_organization_factor（Modifier）；is_military_industrial_organization（Trigger）；all_military_industrial_organization（Trigger）；any_military_industrial_organization（Trigger）

---

## set_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Sets a variable to a value, another variable, or a math expression .

`tooltip` can be used to override tooltip title with LEFT and RIGHT tokens.

### Examples

```pdx
set_variable = { num_dogs = 42 }
```

```pdx
set_variable = {
	var = num_dogs
	value = 42
	tooltip = loc_str_id_with_LEFT_and_RIGHT
}
```

```pdx
set_variable = {
	num_dogs = { value = num_cats  multiply = 2  add = 1 }
}
```

Source: Effects Documentation

**相关条目**: clamp_variable（Effect）；clear_variable（Effect）；round_variable（Effect）；add_to_variable（Effect）；divide_variable（Effect）；modulo_variable（Effect）；multiply_variable（Effect）；set_temp_variable（Effect）

---

## set_variable_to_random

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

sets a variable to a random value. example

```pdx
set_variable_to_random = num_dogs #sets num_dogs a random value between [0, 1)
```

```pdx
set_variable_to_random = {
	var = num_dogs #variable to set
	min = 5 #default 0. value will be set in between [min, max)
	max = 10 #default 1. value will be set in between [min, max)
	integer = yes #default no. if yes the number value will be an integer
}
```

Source: Effects Documentation

**相关条目**: set_variable（Effect）；clamp_variable（Effect）；clear_variable（Effect）；round_variable（Effect）；add_to_variable（Effect）；divide_variable（Effect）；modulo_variable（Effect）；multiply_variable（Effect）

---

## set_victory_points

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

sets victory points for a province

```pdx
set_victory_points = {
	province = 42
	value = 5
}
```

Source: Effects Documentation

**相关条目**: add_victory_points（Effect）；add_breakthrough_points（Effect）；has_breakthrough_points（Trigger）；career_profile_check_points（Trigger）；num_of_career_profile_points（Trigger）；number_of_unused_trait_points（Dynamic Variable）

---

## set_war_support

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Sets the war support to the country in scope. Example: set_war_support = 80

Source: Effects Documentation

**相关条目**: add_war_support（Effect）；has_war_support（Trigger）；war_support_factor（Modifier）；war_support_weekly（Modifier）；has_bombing_war_support（Trigger）；has_convoys_war_support（Trigger）

---

## show_ideas_tooltip

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

show what idea does

```pdx
show_ideas_tooltip = my_idea
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: show_mio_tooltip（Effect）；show_unit_leaders_tooltip（Effect）；add_ideas（Effect）；swap_ideas（Effect）；remove_ideas（Effect）；remove_ideas_with_trait（Effect）；disabled_ideas（Modifier）；amount_taken_ideas（Trigger）

---

## show_mio_tooltip

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Show the name of the input MIO with the name of the initial trait (if any)

ex:

```pdx
SOV = {
	show_mio_tooltip = my_mio_token
	show_mio_tooltip = var:my_mio_var
}
```

Source: Effects Documentation

**相关条目**: show_ideas_tooltip（Effect）；show_unit_leaders_tooltip（Effect）；unlock_mio_trait_tooltip（Effect）；unlock_mio_policy_tooltip（Effect）；effect_tooltip（Effect）；event_option_tooltip（Effect）；custom_effect_tooltip（Effect）；character_list_tooltip（Effect）

---

## show_unit_leaders_tooltip

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

show unit leader's name

```pdx
show_unit_leaders_tooltip = TAG_my_leader
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: show_mio_tooltip（Effect）；show_ideas_tooltip（Effect）；army_leaders（Dynamic Variable）；navy_leaders（Dynamic Variable）；effect_tooltip（Effect）；event_option_tooltip（Effect）；custom_effect_tooltip（Effect）；character_list_tooltip（Effect）

---

## sound_effect

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Plays sound effect

```pdx
sound_effect = "boom"
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: scoped_sound_effect（Effect）；meta_effect（Effect）；hidden_effect（Effect）；effect_tooltip（Effect）；for_loop_effect（Effect）；while_loop_effect（Effect）；custom_effect_tooltip（Effect）；tech_effect（Localization Formatter）

---

## start_border_war

> 路径: Effects

（官网该条目暂无详细文档，以下为简述）
start a border war between two states. Example

---

## start_civil_war

> 路径: Effects

（官网该条目暂无详细文档，以下为简述）
Given ideology starts a civil war in the country.

---

## start_peace_conference

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Starts a limited peace conference between the two countries if at war. Only the specified loser country and their potential subjects are included as losers in the conference. ROOT is the winner while the target tag is the loser.

Example:

```pdx
SOV = {
	start_peace_conference = {
		tag = FIN  # main loser
		score_factor = 0.2  # 0-1, the fraction of conference score allocated to winners. Can use a variable like eg PREV.surrender_progress. 0.0 implies a white peace.

		# winner_scope and loser_scope can be ALL (all relevant countries), FACTION (members of main country's faction and overlordship), LIMITED_FACTION (faction members if main country is faction leader, and subjects if main country is overlord), and LIMITED (main country and their subjects)
		winner_scope = FACTION  # optional, default is LIMITED_FACTION
		loser_scope = FACTION  # optional, default is LIMITED_FACTION
		message = FIN_agree_peace  # optional, custom message to display in post-conference popup
	}
}
```

Source: Effects Documentation

**相关条目**: is_in_peace_conference（Trigger）；white_peace（Effect）；peace_score_ratio_transferred_to_players（Modifier）；peace_score_ratio_transferred_to_overlord（Modifier）；start_civil_war（Effect）；start_border_war（Effect）；start_resistance（Effect）；has_start_date（Trigger）

---

## start_resistance

> 路径: Effects
> **支持作用域**: State
> **支持目标**: any

starts resistance activity for a core country.

Use along with force_enable_resistance if you are enabling resistance

in a state that is not possible (ie core).

Example : start_resistance = POL or start_resistance = yes

Source: Effects Documentation

**相关条目**: start_civil_war（Effect）；start_border_war（Effect）；start_peace_conference（Effect）；has_start_date（Trigger）；ships_at_battle_start（Modifier）；army_leader_start_level（Modifier）；navy_leader_start_level（Modifier）；army_leader_start_attack_level（Modifier）

---

## state_event

> 路径: Effects

（官网该条目暂无详细文档，以下为简述）
Fires a state event.

---

## steal_random_tech_bonus

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

adds a random limited use tech bonus from country of categories that is it ahead in compared to you.

it must have atleast one category or folder. But it can contain any number of them in any combination

Note: if a country does not have a tech to be stolen a random tech bonus will be applied based on base_bonus

Example:

```pdx
steal_random_tech_bonus = {
	category = air_equipment
	folder = naval_folder
	ahead_reduction = ???
	bonus = ???
	base_bonus = 0.05
	instant = yes # instant unlock instead of bonus
	dynamic = yes # swaps bonus types from instant to category dependig on type as well as uses weights on tech progress
	name = ???
	target = ???
	uses = 1
}
```

Source: Effects Documentation

**相关条目**: add_tech_bonus（Effect）；modify_tech_sharing_bonus（Effect）；has_tech_bonus（Trigger）；add_to_tech_sharing_group（Effect）；select_tech_tree_icon_origin（Effect）；remove_from_tech_sharing_group（Effect）；add_unit_bonus（Effect）；add_mastery_bonus（Effect）

---

## strategic_province_location

> 路径: Effects
> **支持作用域**: State
> **支持目标**: none

Add a strategic location to a province using state scope

The available strategic locations is defined in strategic_locations and is specified with a province id.

Can contain multiple strategic locations

Ex:

```pdx
strategic_location = {
	my_strategic_area = 3258 # Province ID
	my_other_area = 1234
}
```

Source: Effects Documentation

**相关条目**: strategic_state_location（Effect）；goto_province（Effect）；set_province_name（Effect）；reset_province_name（Effect）；add_province_modifier（Effect）；set_province_controller（Effect）；remove_province_modifier（Effect）；set_state_province_controller（Effect）

---

## strategic_state_location

> 路径: Effects
> **支持作用域**: State
> **支持目标**: none

Add strategic locations to a state in scope

The available strategic locations is defined in strategic_locations.

Ex:

```pdx
10 = {
	strategic_state_location = {
		my_strategic_area = [province_id]
		my_other_area = [province_id]
	}
}
```

Source: Effects Documentation

**相关条目**: strategic_province_location（Effect）；state_strategic_value（Trigger）；state_and_terrain_strategic_value（Trigger）；strategic_bomb_visibility（Modifier）；disable_strategic_redeployment（Modifier）；days_since_last_strategic_bombing（Trigger）

---

## subtract_from_temp_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Subtracts a value, a variable, or a math expression from a temp variable.

### Examples

```pdx
subtract_from_temp_variable = { num_dogs = 5 }
```

```pdx
subtract_from_temp_variable = {
	num_dogs = { value = num_cats  multiply = 2 }
}
```

Source: Effects Documentation

**相关条目**: subtract_from_temp_variable（Trigger）；subtract_from_variable（Effect）；remove_from_temp_array（Effect）；set_temp_variable（Effect）；clamp_temp_variable（Effect）；round_temp_variable（Effect）；add_to_temp_variable（Effect）；divide_temp_variable（Effect）

---

## subtract_from_variable

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Subtracts a value, a variable, or a math expression from a variable.

### Examples

```pdx
subtract_from_variable = { num_dogs = 5 }
```

```pdx
subtract_from_variable = {
	num_dogs = { value = num_cats  multiply = 2 }
}
```

Source: Effects Documentation

**相关条目**: subtract_from_temp_variable（Effect）；change_tag_from（Effect）；remove_from_array（Effect）；remove_from_faction（Effect）；recall_volunteers_from（Effect）；release_from_captivity（Effect）；remove_from_temp_array（Effect）

---

## supply_units

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

Give [hours] of supply to units being controlled by this leader.

Example supply_units = 24

Source: Effects Documentation

**相关条目**: damage_units（Effect）；delete_units（Effect）；raid_damage_units（Effect）；transfer_units_fraction（Effect）；add_units_to_division_template（Effect）；delete_unit_template_and_units（Effect）；get_supply_vehicles（Effect）；get_supply_vehicles_temp（Effect）

---

## swap_country_leader_traits

> 路径: Effects
> **支持作用域**: Character
> **支持目标**: none

swap 2 traits on a country leader.

Syntax: swap_country_leader_traits = { remove = <trait> add = <trait> [ideology = <ideology>] }

```pdx
swap_country_leader_traits = {
    remove = nationalist_symbol
    add = anti_communist
    ideology = marxism
}
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: swap_ruler_traits（Effect）；swap_ideas（Effect）；kill_country_leader（Effect）；create_country_leader（Effect）；retire_country_leader（Effect）；add_country_leader_role（Effect）；set_country_leader_name（Effect）；add_country_leader_trait（Effect）

---

## swap_ideas

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

swap 2 ideas.

Syntax: swap_idea = {

```pdx
remove_idea = <idea>
```

```pdx
add_idea = <idea>
```

```pdx
add_days = 10 #optional, will add/subtract duration for new idea that replaces the old one with duration
```

```pdx
days = 25 #optional, will set the duration for the new idea
```

Source: Effects Documentation

**相关条目**: swap_ruler_traits（Effect）；swap_country_leader_traits（Effect）；add_ideas（Effect）；remove_ideas（Effect）；show_ideas_tooltip（Effect）；remove_ideas_with_trait（Effect）；disabled_ideas（Modifier）；amount_taken_ideas（Trigger）

---

## swap_ruler_traits

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

swap 2 traits on current ruler.

Syntax: swap_ruler_traits = { remove = <trait> add = <trait> }

```pdx
swap_ruler_traits = { remove = <trait> add = <trait> }
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: swap_country_leader_traits（Effect）；swap_ideas（Effect）；num_traits（Dynamic Variable）；num_max_traits（Dynamic Variable）；num_basic_traits（Dynamic Variable）；num_status_traits（Dynamic Variable）；num_terrain_traits（Dynamic Variable）；num_assigned_traits（Dynamic Variable）

---

## teleport_armies

> 路径: Effects
> **支持作用域**: State
> **支持目标**: any

teleport armies in state to another state or province. example :

```pdx
teleport_armies = {
	#only define one. if neither is defined will teleport to unit to their capital  to_state = 123 #id of the state to teleport
	to_state_array = array_name #an array of states to teleport (will be randomly picked)
	to_province = 123 #id of the province to teleport

	limit = {
		# trigger will be checked for owner of armies and will only teleport if true. scope if the owner of the army and prev is the scope that calls teleport_armies
	}
}
```

Source: Effects Documentation

**相关条目**: teleport_railway_guns_to_deploy_province（Effect）；num_armies（Dynamic Variable）；num_armies_in_state（Dynamic Variable）；num_armies_with_type（Dynamic Variable）；num_equipment_in_armies（Dynamic Variable）；num_equipment_in_armies_k（Dynamic Variable）；num_target_equipment_in_armies（Dynamic Variable）；num_target_equipment_in_armies_k（Dynamic Variable）

---

## teleport_railway_guns_to_deploy_province

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Teleport the target country's railway guns to the province to which railway guns are deployed.

```pdx
teleport_railway_guns_to_deploy_province = yes
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: teleport_armies（Effect）；build_railway（Effect）；create_railway_gun（Effect）；can_build_railway（Trigger）；has_railway_level（Trigger）；has_railway_connection（Trigger）；railway_gun_bombardment_factor（Modifier）；total_equipment_produced_railway_gun（Dynamic Variable）

---

## transfer_navy

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Transfers the entire navy from scope country to target country. Does not support carriers!

Example:

```pdx
ENG={
	target = NZL
	is_government_in_exile = yes #optional, default is no; the navy will be tagged as exile if this is yes so that it will return to owner if they return from exile.
}
```

Source: Effects Documentation

**相关条目**: transfer_ship（Effect）；transfer_state（Effect）；transfer_state_to（Effect）；transfer_units_fraction（Effect）；navy_experience（Effect）；every_navy_leader（Effect）；create_navy_leader（Effect）；random_navy_leader（Effect）

---

## transfer_ship

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Transfers ship from scope country to target country.

Example:

```pdx
ENG={
	transfer_ship={
		prefer_name = "HMS Achilles"
		type = light_cruiser
		target = NZL
		exclude_refitting = yes #optional, default is no; Exclude ships currently being refitted from the search.
	}
}
```

Source: Effects Documentation

**相关条目**: transfer_navy（Effect）；transfer_state（Effect）；transfer_state_to（Effect）；transfer_units_fraction（Effect）；create_ship（Effect）；naval_ship_recovery_chance（Modifier）；navy_capital_ship_attack_factor（Modifier）；navy_capital_ship_defence_factor（Modifier）

---

## transfer_state

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

set owner and controller for state

```pdx
transfer_state = 345
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: transfer_state_to（Effect）；transfer_navy（Effect）；transfer_ship（Effect）；transfer_units_fraction（Effect）；goto_state（Effect）；every_state（Effect）；state_event（Effect）；random_state（Effect）

---

## transfer_state_to

> 路径: Effects
> **支持作用域**: State
> **支持目标**: THIS

Set owner and controller of a state to a given country

Example:\n"

USA {

```pdx
every_core_state = {
	transfer_state_to = JAM
}
```

Source: Effects Documentation

**相关条目**: transfer_state（Effect）；transfer_navy（Effect）；transfer_ship（Effect）；transfer_units_fraction（Effect）；goto_state（Effect）；every_state（Effect）；state_event（Effect）；random_state（Effect）

---

## transfer_units_fraction

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Transfer units (air, army, navy) to another country.

Also transfer the stockiled equipment (you can set it to zero if it is undesired) as well as unit leaders.

For 'keep triggers', the scope is :

THIS = Character

FROM = Target country

Example:

```pdx
transfer_units_fraction = {
	target = ROOT          # the recipient
	size = 0.4             # [0,1] Default value for the ratio below if they are not specified
	stockpile_ratio = 0.3  # [0,1] Overrides size modifier for the stockpiled equipment and fuel
	army_ratio = 0.1       # [0,1] Overrides size modifier for army
	navy_ratio = 0.2       # [0,1] Overrides size modifier for navy
	air_ratio = 0.4        # [0,1] Overrides size modifier for air
	keep_unit_leaders = {  # specify IDs of unit leaders that remain with the original country
		700 701
	}
	keep_unit_leaders_trigger = {	# Trigger for unit leaders to remain with the original country
		# THIS is the unit leader being evaluated"
		# ROOT is the recipient"
		# FROM is the sender"
		# PREV is unset"
		[... triggers ...]
	}
}
```

Source: Effects Documentation

**相关条目**: set_equipment_fraction（Effect）；send_equipment_fraction（Effect）；transfer_navy（Effect）；transfer_ship（Effect）；transfer_state（Effect）；transfer_state_to（Effect）；damage_units（Effect）；delete_units（Effect）

---

## turn_operative

> 路径: Effects
> **支持作用域**: CountryCharacter
> **支持目标**: THISROOTPREVFROM

An operative is turned by the specified country.

This transfers the operative to the target country and make it appear as killed to the country of origin (increases the death counter and lock the slot).

This fires the on_action on_operative_death with as killer the target country.

If the target country is the owner of the operative, this has no effect and an error is logged.

WARN: the on_action might execute immediatly, before any effect listed after the occurence of turn_operative.

Examples:

```pdx
GER = {
	turn_operative = PREV  # where PREV is an operative (unit leader)
	# or
	turn_operative = {
		operative = PREV
	}
}
```

```pdx
turn_operative = { turned_by = GER } # where the scope is an unit leader
```

Source: Effects Documentation

**相关条目**: pc_turn（Trigger）；free_operative（Effect）；kill_operative（Effect）；every_operative（Effect）；random_operative（Effect）；capture_operative（Effect）；free_random_operative（Effect）

---

## uncomplete_national_focus

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

uncompletes a focus for a country. If specified, the 'on_uncomplete' effect will be executed on each uncompleted focus.

Example:

```pdx
uncomplete_national_focus = {
	focus = GER_oppose_hitler
	uncomplete_children = yes # Optional. Default is no. If yes, all proceeding focuses will also be uncompleted if their prerequisite aren't met after the preceeding focuses are uncompleted.
	refund_political_power = no # Optional. Default is no. If yes, the country is refunded the political power invested in the current focus if it's canceled as a result of its prerequisites being uncompleted.
}
```

Source: Effects Documentation

**相关条目**: unlock_national_focus（Effect）；complete_national_focus（Effect）；network_national_coverage（Trigger）；load_focus_tree（Effect）；activate_shine_on_focus（Effect）；deactivate_shine_on_focus（Effect）；mark_focus_tree_layout_dirty（Effect）

---

## unit_leader_event

> 路径: Effects

（官网该条目暂无详细文档，以下为简述）
Fires a unit leader event for owner country.

---

## unlock_decision_category_tooltip

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

localizes name of category and displays tooltip that shows it will be unlocked

```pdx
unlock_decision_category_tooltip = my_category
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: unlock_decision_tooltip（Effect）；unlock_mio_trait_tooltip（Effect）；unlock_mio_policy_tooltip（Effect）；unlock_military_industrial_organization_tooltip（Effect）；set_state_category（Effect）；unlock_tactic（Effect）；unlock_subunit（Effect）；unlock_national_focus（Effect）

---

## unlock_decision_tooltip

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

show what decision does

Example:

```pdx
unlock_decision_tooltip = some_decision_here
```

Example:

```pdx
unlock_decision_tooltip = {
	decision = <some_decision>
	show_effect_tooltip = yes # default is no
	show_modifiers = yes # default is no
}
```

Source: Effects Documentation

**相关条目**: unlock_decision_category_tooltip（Effect）；unlock_mio_trait_tooltip（Effect）；unlock_mio_policy_tooltip（Effect）；unlock_military_industrial_organization_tooltip（Effect）；unlock_tactic（Effect）；unlock_subunit（Effect）；unlock_national_focus（Effect）；remove_decision（Effect）

---

## unlock_military_industrial_organization_tooltip

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Display a tooltip saying the MIO is made available (aka unlocked).

Accepts MIO token, variables or keywords

ex:

```pdx
FIN = {
	unlock_military_industrial_organization_tooltip = mio:my_mio_token
	unlock_military_industrial_organization_tooltip = var:my_mio_var
}
```

Source: Effects Documentation

**相关条目**: every_military_industrial_organization（Effect）；random_military_industrial_organization（Effect）；is_military_industrial_organization（Trigger）；all_military_industrial_organization（Trigger）；any_military_industrial_organization（Trigger）；has_military_industrial_organization（Trigger）；military_industrial_organization_funds_gain（Modifier）；military_industrial_organization_policy_cost（Modifier）

---

## unlock_mio_policy_tooltip

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: none

Display a tooltip saying the MIO policy is made available (aka unlocked).

ex:

```pdx
unlock_mio_policy_tooltip = my_policy_token
```

```pdx
unlock_mio_policy_tooltip = {
	policy = my_policy_token
	show_modifiers = no # show bonuses in tooltip - optional, default = yes
}
```

Source: Effects Documentation

**相关条目**: unlock_mio_trait_tooltip（Effect）；unlock_decision_tooltip（Effect）；unlock_decision_category_tooltip（Effect）；unlock_military_industrial_organization_tooltip（Effect）；add_mio_policy_cost（Effect）；set_mio_policy_cost（Effect）；add_mio_policy_cooldown（Effect）；set_mio_policy_cooldown（Effect）

---

## unlock_mio_trait_tooltip

> 路径: Effects
> **支持作用域**: Industrial Org
> **支持目标**: none

Display a tooltip saying the trait is made available (aka unlocked).

ex:

```pdx
mio:my_mio = {
	unlock_mio_trait_tooltip = trait
	unlock_mio_trait_tooltip = {
		trait = my_trait_token
		show_modifiers = no # Optional, default = yes
	}
}
```

Source: Effects Documentation

**相关条目**: unlock_mio_policy_tooltip（Effect）；unlock_decision_tooltip（Effect）；unlock_decision_category_tooltip（Effect）；unlock_military_industrial_organization_tooltip（Effect）；show_mio_tooltip（Effect）；complete_mio_trait（Effect）；has_mio_trait（Trigger）；is_mio_trait_available（Trigger）

---

## unlock_national_focus

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

unlocks a focus for a country

```pdx
unlock_national_focus = my_focus
```

Sources: Effects Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Effect)

**相关条目**: complete_national_focus（Effect）；uncomplete_national_focus（Effect）；network_national_coverage（Trigger）；unlock_tactic（Effect）；unlock_subunit（Effect）；unlock_decision_tooltip（Effect）；unlock_mio_trait_tooltip（Effect）

---

## unlock_subunit

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Unlocks the specified subunit for the country.

### Examples

```pdx
GER = {
	unlock_subunit = rangers_support
}
```

Source: Effects Documentation

**相关条目**: unlock_tactic（Effect）；unlock_national_focus（Effect）；unlock_decision_tooltip（Effect）；unlock_mio_trait_tooltip（Effect）；unlock_mio_policy_tooltip（Effect）；unlock_decision_category_tooltip（Effect）；unlock_military_industrial_organization_tooltip（Effect）

---

## unlock_tactic

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

Unlocks the specified combat tactic for the country.

### Examples

```pdx
GER = {
	unlock_tactic = tactic_masterful_blitz
}
```

Source: Effects Documentation

**相关条目**: has_tactic（Trigger）；unlock_subunit（Effect）；unlock_national_focus（Effect）；unlock_decision_tooltip（Effect）；unlock_mio_trait_tooltip（Effect）；unlock_mio_policy_tooltip（Effect）；unlock_decision_category_tooltip（Effect）；unlock_military_industrial_organization_tooltip（Effect）

---

## upgrade_intelligence_agency

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: none

add an upgrade to the Intelligence Agency (must be created):

```pdx
upgrade_intelligence_agency = upgrade_army_department
```

Source: Effects Documentation

**相关条目**: create_intelligence_agency（Effect）；has_intelligence_agency（Trigger）；intelligence_agency_defense（Modifier）；agency_upgrade_time（Modifier）；agency_upgrade_number（Trigger）；has_done_agency_upgrade（Trigger）；intelligence_operation_speed（Modifier）

---

## while_loop_effect

> 路径: Effects
> **支持作用域**: Any
> **支持目标**: any

Runs the effect as long as a trigger is true

Example:

```pdx
while_loop_effect = {
	limit = { ... trigger ... } a trigger to test before each iteration
	break = break_name #optional (default 'break') set this temp variable to non zero to break the loop
	#effect 1
	#effect 2 ...
}
```

Source: Effects Documentation

**相关条目**: for_loop_effect（Effect）；for_each_loop（Effect）；for_each_scope_loop（Effect）；recon_factor_while_entrenched（Modifier）；cannot_retreat_while_attacking（Modifier）；cannot_retreat_while_defending（Modifier）；meta_effect（Effect）；sound_effect（Effect）

---

## white_peace

> 路径: Effects
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Makes a white peace between the two countries if at war. ROOT is considered the winner while the target tag is considered the loser (which affects things like name of the PC as well as PC related on-actions).

Example:

```pdx
SOV = {
	white_peace = {
		tag = FIN
		message = FIN_agree_peace
	}
}
```

Source: Effects Documentation

**相关条目**: start_peace_conference（Effect）；is_in_peace_conference（Trigger）；peace_score_ratio_transferred_to_players（Modifier）；peace_score_ratio_transferred_to_overlord（Modifier）

---
