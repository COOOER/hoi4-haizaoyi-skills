# HOI4 触发器 Trigger 速查（含代码示例，596 条）

> 来源: https://hoi4doc.dev/  （官方脚本语法库，英文原文描述 + 代码示例）
> 用法: 关键字搜索 `grep -n "关键字" 本文件`；条目含**作用域 / 目标 / 代码示例 / 相关条目**。
> 中文含义速查另见技能内同主题简表（如 effects-list.md、modifiers-list-full.md、triggers-list.md）。

---

## add_to_temp_array

> 路径: Triggers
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

Source: Triggers Documentation

**相关条目**: add_to_temp_array（Effect）；clear_temp_array（Trigger）；resize_temp_array（Trigger）；remove_from_temp_array（Trigger）；is_in_array（Trigger）

---

## add_to_temp_variable

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Adds a value, a variable, or a math expression to a temporary variable.

### Examples

```pdx
add_to_temp_variable = { num_dogs = 42 }
```

```pdx
add_to_temp_variable = {
	num_dogs = { value = num_cats  multiply = 2 }
}
```

Source: Triggers Documentation

**相关条目**: add_to_temp_variable（Effect）；set_temp_variable（Trigger）；clamp_temp_variable（Trigger）；round_temp_variable（Trigger）；divide_temp_variable（Trigger）；modulo_temp_variable（Trigger）；multiply_temp_variable（Trigger）；set_temp_variable_to_random（Trigger）

---

## advisor_can_be_fired

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

Return true if the character has an advisor role and they can be fired.

Warning: will return false if the character has no advisor role or it does not match the input slot. You should use has_advisor_role trigger first to really test the can_be_fired flag.

Examples:

```pdx
some_character_scope = {
	advisor_can_be_fired = {
		slot = political_advisor # mandatory if the character has several advisor role
	}
}
```

```pdx
some_character_scope = {
	advisor_can_be_fired = yes # or no
}
```

Source: Triggers Documentation

**相关条目**: set_can_be_fired_in_advisor_role（Effect）；is_advisor（Trigger）；has_advisor_role（Trigger）；is_hired_as_advisor（Trigger）；is_political_advisor（Trigger）；advisor_desc（Localization Formatter）；activate_advisor（Effect）；add_advisor_role（Effect）

---

## agency_upgrade_number

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks the number of upgrade done in the intelligence agency.

agency_upgrade_number > 4

```pdx
agency_upgrade_number > 4
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: agency_upgrade_number（Dynamic Variable）；has_done_agency_upgrade（Trigger）；agency_upgrade_time（Modifier）；upgrade_intelligence_agency（Effect）；faction_upgrade_level（Trigger）；has_intelligence_agency（Trigger）；set_faction_upgrade（Effect）；equipment_upgrade_xp_cost（Modifier）

---

## ai_has_role_division

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if the ai controlled country has any fielded divisions for a specific role

```pdx
ai_has_role_division = infantry
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_advisor_role（Trigger）；ai_has_role_template（Trigger）；any_state_division（Trigger）；any_country_division（Trigger）；division_has_majority_template（Trigger）；division_has_battalion_in_template（Trigger）；add_advisor_role（Effect）；add_scientist_role（Effect）

---

## ai_has_role_template

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if the ai controlled country has any template for a specific role

```pdx
ai_has_role_template = armor
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_advisor_role（Trigger）；ai_has_role_division（Trigger）；has_template（Trigger）；has_faction_template（Trigger）；is_unit_template_reserves（Trigger）；has_template_majority_unit（Trigger）；has_template_containing_unit（Trigger）；has_template_ai_majority_unit（Trigger）

---

## ai_irrationality

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check the ai irrationality value

```pdx
ai_irrationality > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: ai_irrationality（Dynamic Variable）

---

## ai_liberate_desire

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check what liberation desire the country has towards a specified country

```pdx
ai_liberate_desire = {
    target = GER
    count > 1
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: ai_get_ally_desire_factor（Modifier）；ai_call_ally_desire_factor（Modifier）；ai_join_ally_desire_factor（Modifier）；ai_strategy_send_volunteers_desire（Dynamic Variable）

---

## ai_wants_divisions

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Will compare towards the amount of divisions an ai wants to have.

```pdx
ai_wants_divisions > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: ai_wants_divisions（Dynamic Variable）；ai_attitude_wants_ally（Dynamic Variable）；ai_attitude_wants_ignore（Dynamic Variable）；ai_attitude_wants_weaken（Dynamic Variable）；ai_attitude_wants_protect（Dynamic Variable）；ai_attitude_wants_antagonize（Dynamic Variable）；num_divisions（Trigger）；divisions_in_state（Trigger）

---

## all_active_scientist

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if all active scientists of the Country in scope matches the triggers.

ex:

```pdx
GER = {
	all_active_scientists = {
		tooltip = my_loc_key # Optional
		... Character scope triggers ...
	}
}
```

Source: Triggers Documentation

**相关条目**: is_active_scientist（Trigger）；any_active_scientist（Trigger）；every_active_scientist（Effect）；random_active_scientist（Effect）；has_active_rule（Trigger）；has_active_mission（Trigger）；has_active_resistance（Trigger）；has_mio_policy_active（Trigger）

---

## all_allied_country

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Check if all allied countries meet the trigger. Does not include the country itself. tooltip=key can be defined to override title

```pdx
all_allied_country = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: any_allied_country（Trigger）；every_allied_country（Effect）；random_allied_country（Effect）；ai_attitude_allied_weight（Dynamic Variable）；all_country（Trigger）；any_country（Trigger）；all_country_of（Trigger）；any_country_of（Trigger）

---

## all_army_leader

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if All Army Leader of the Country in scope match the triggers.

tooltip=key can be defined to override title.

ex:

```pdx
GER = {
	all_army_leader = {
		tooltip = my_loc_key # Optional
		include_invisible = yes # Optional - default = no
		... character scope triggers ...
	}
}
```

Source: Triggers Documentation

**相关条目**: is_army_leader（Trigger）；any_army_leader（Trigger）；every_army_leader（Effect）；random_army_leader（Effect）；army_leader_cost_factor（Modifier）；army_leader_start_level（Modifier）；global_every_army_leader（Effect）；assign_army_leader_cp_cost（Modifier）

---

## all_character

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if all characters meets the trigger. tooltip=key can be defined to override title

```pdx
all_character = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_character（Trigger）；any_character（Trigger）；has_character（Trigger）；is_character_slot（Trigger）；has_character_flag（Trigger）；Character（Localization Object）；character_name（Localization Formatter）；every_character（Effect）

---

## all_claimant

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if the provided trigger is true for all countries that claims the state in scope.

`tooltip` supports bindable localization.

### Example

```pdx
all_claimant = {
	tooltip = my_loc # Optional bindable localization
	has_war_goal = yes
}
```

Source: Triggers Documentation

---

## all_collection_elements

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if the triggers are true for all of the elements in the collection.

### Example

```pdx
all_collection_elements = {
	collection = {
		input = game:scope
		operators = { controlled_states }
	}
	is_core_of = PREV
}
```

Source: Triggers Documentation

**相关条目**: collection_size（Trigger）；collection_contains（Trigger）；count_in_collection（Trigger）；any_collection_element（Trigger）；has_resources_in_collection（Trigger）；collection NAME（Collection Input）；every_collection_element（Effect）

---

## all_controlled_state

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if all of the states controlled by the scope country meets the trigger. tooltip=key can be defined to override title

```pdx
all_controlled_state = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: any_controlled_state（Trigger）；every_controlled_state（Effect）；random_controlled_state（Effect）；random_owned_controlled_state（Effect）；is_controlled_by（Trigger）；is_fully_controlled_by（Trigger）；num_of_controlled_states（Trigger）；is_owned_and_controlled_by（Trigger）

---

## all_core_state

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Check if all of the country core states for the scope meets the trigger. tooltip=key can be defined to override title

```pdx
all_core_state = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: any_core_state（Trigger）；add_state_core（Effect）；every_core_state（Effect）；random_core_state（Effect）；remove_state_core（Effect）；is_core_of（Trigger）；core_compliance（Trigger）；core_resistance（Trigger）

---

## all_country

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if all countries meets the trigger. tooltip=key can be defined to override title

```pdx
all_country = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: any_country（Trigger）；all_country_of（Trigger）；any_country_of（Trigger）；country_exists（Trigger）；has_country_flag（Trigger）；all_enemy_country（Trigger）；all_other_country（Trigger）；any_enemy_country（Trigger）

---

## all_country_of

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if all of the provided countries fulfill the specified triggers.

The `target` supports script constants and `tooltip` supports bindable localization.

### Example

```pdx
all_country_of = {
	tooltip = my_loc # Optional bindable localization
	target = { SWE NOR FIN DEN ICE }
	has_defensive_war = yes
}
```

```pdx
all_country_of = {
	tooltip = my_loc # Optional bindable localization
	target = constant:country_groups:nordics
	has_defensive_war = yes
}
```

Source: Triggers Documentation

**相关条目**: all_country（Trigger）；any_country（Trigger）；any_country_of（Trigger）；country_exists（Trigger）；has_country_flag（Trigger）；all_enemy_country（Trigger）；all_other_country（Trigger）；any_enemy_country（Trigger）

---

## all_country_with_original_tag

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if all country with current scope's original tag meets the trigger. Example:

```pdx
all_country_with_original_tag = {
	original_tag_to_check = ENG # the trigger check all countries that has this original tag
	# ... triggers to check
}
```

Source: Triggers Documentation

**相关条目**: any_country_with_original_tag（Trigger）；any_country_with_original_tag_of（Trigger）；any_other_country_with_original_tag_of（Trigger）；every_country_with_original_tag（Effect）；random_country_with_original_tag（Effect）；is_leading_volunteer_group_with_original_country（Trigger）；original_tag（Trigger）

---

## all_enemy_country

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if all enemy countries meet the trigger. tooltip=key can be defined to override title

```pdx
all_enemy_country = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: any_enemy_country（Trigger）；every_enemy_country（Effect）；random_enemy_country（Effect）；has_enemy_naval_control（Trigger）；enemy_attrition（Modifier）；enemy_local_supplies（Modifier）；enemy_army_speed_factor（Modifier）；enemy_declare_war_tension（Modifier）

---

## all_guaranteed_country

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if every country with current scoped country guarantees. Example:

```pdx
all_country_with_original_tag = {
	# ... triggers to check
}
```

Source: Triggers Documentation

**相关条目**: any_guaranteed_country（Trigger）；has_guaranteed（Trigger）；is_guaranteed_by（Trigger）；all_country（Trigger）；any_country（Trigger）；all_country_of（Trigger）；any_country_of（Trigger）；country_exists（Trigger）

---

## all_military_industrial_organization

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if all Military Industrial Organisations of the Country in scope match the triggers.

tooltip=key can be defined to override title.

ex:

```pdx
GER = {
	any_military_industrial_organization = {
		tooltip = my_loc_key # Optional
		include_invisible = yes # Optional - default = no
		... MIO scope triggers ...
	}
}
```

Source: Triggers Documentation

**相关条目**: is_military_industrial_organization（Trigger）；any_military_industrial_organization（Trigger）；has_military_industrial_organization（Trigger）；every_military_industrial_organization（Effect）；random_military_industrial_organization（Effect）；military_industrial_organization_funds_gain（Modifier）；military_industrial_organization_policy_cost（Modifier）；military_industrial_organization_task_capacity（Modifier）

---

## all_navy_leader

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if all Navy Leaders of the Country in scope match the triggers.

tooltip=key can be defined to override title.

ex:

```pdx
GER = {
	all_navy_leader = {
		tooltip = my_loc_key # Optional
		include_invisible = yes # Optional - default = no
		... character scope triggers ...
	}
}
```

Source: Triggers Documentation

**相关条目**: is_navy_leader（Trigger）；any_navy_leader（Trigger）；every_navy_leader（Effect）；create_navy_leader（Effect）；random_navy_leader（Effect）；navy_leader_cost_factor（Modifier）；navy_leader_start_level（Modifier）；assign_navy_leader_cp_cost（Modifier）

---

## all_neighbor_country

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if all neighbor countries meet the trigger. tooltip=key can be defined to override title

```pdx
all_neighbor_country = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: any_neighbor_country（Trigger）；any_home_area_neighbor_country（Trigger）；every_neighbor_country（Effect）；random_neighbor_country（Effect）；is_neighbor_of（Trigger）；all_neighbor_state（Trigger）；any_neighbor_state（Trigger）；is_owner_neighbor_of（Trigger）

---

## all_neighbor_state

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if all neighbor states meets the trigger. tooltip=key can be defined to override title

```pdx
all_neighbor_state = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: any_neighbor_state（Trigger）；every_neighbor_state（Effect）；random_neighbor_state（Effect）；is_neighbor_of（Trigger）；all_neighbor_country（Trigger）；any_neighbor_country（Trigger）；is_owner_neighbor_of（Trigger）；any_home_area_neighbor_country（Trigger）

---

## all_occupied_country

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if all occupied countries meets the trigger. tooltip=key can be defined to override title

```pdx
all_occupied_country = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: any_occupied_country（Trigger）；occupied_country_tag（Trigger）；every_occupied_country（Effect）；random_occupied_country（Effect）；num_occupied_states（Trigger）；occupied_countries（Dynamic Variable）；occupied_operative_recruitment_chance（Modifier）

---

## all_of

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Runs a loop on an array and check a trigger for each value, if any false returns false. otherwise returns true

Example:

```pdx
all_of = {
	array = array_name
	value = value_name #optional (default 'v') current value in array will be stored in this temp variable
	index = index_name #optional (default 'i') current index in array will be stored in this temp variable
	#trigger 1
	#trigger 2 ...
}
```

Source: Triggers Documentation

---

## all_of_scopes

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Runs a loop on an array and check a trigger for each scope in it, if any false returns false. otherwise returns true

Example:

```pdx
all_of_scopes = {
	array = array_name
	tooltip = loc #if defined the trigger will output tooltip using this title. loc_NOT will be used if trigger is inside a NOT
	#trigger 1
	#trigger 2 ...
}
```

Source: Triggers Documentation

**相关条目**: any_of_scopes（Trigger）

---

## all_operative_leader

> 路径: Triggers
> **支持作用域**: CountryOperation
> **支持目标**: none

check if all operatives meets the trigger. tooltip=key can be defined to override title

```pdx
all_operative_leader = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: any_operative_leader（Trigger）；operative_leader_mission（Trigger）；operative_leader_operation（Trigger）；harm_operative_leader（Effect）；operative_leader_event（Effect）；create_operative_leader（Effect）；force_operative_leader_into_hiding（Effect）；is_operative（Trigger）

---

## all_other_country

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if all other countries meets the trigger. Excludes current country. tooltip=key can be defined to override title

```pdx
all_other_country = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: any_other_country（Trigger）；any_other_country_of（Trigger）；any_other_country_with_original_tag_of（Trigger）；every_other_country（Effect）；random_other_country（Effect）；total_constructed_other（Dynamic Variable）；can_guarantee_other_ideologies（Modifier）；all_country（Trigger）

---

## all_owned_state

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if all owned states meets the trigger. tooltip=key can be defined to override title

```pdx
all_owned_state = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: any_owned_state（Trigger）；every_owned_state（Effect）；random_owned_state（Effect）；random_owned_controlled_state（Effect）；is_owned_by（Trigger）；num_of_owned_factories（Trigger）；is_owned_and_controlled_by（Trigger）；num_owned_neighbour_states（Trigger）

---

## all_purchase_contracts

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if all purchase contracts of the Country in scope matches the triggers.

tooltip=key can be defined to override title.

ex:

```pdx
GER = {
	all_purchase_contracts = {
		tooltip = my_loc_key # Optional
		... Purchase Contract scope triggers ...
	}
}
```

Source: Triggers Documentation

**相关条目**: any_purchase_contract（Trigger）；PurchaseContract（Localization Object）；license_purchase_cost（Modifier）；every_purchase_contract（Effect）；cancel_purchase_contract（Effect）；create_purchase_contract（Effect）；random_purchase_contract（Effect）；license_air_purchase_cost（Modifier）

---

## all_scientists

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if all scientists of the Country in scope matches the triggers.

tooltip=key can be defined to override title.

ex:

```pdx
GER = {
	all_scientists = {
		tooltip = my_loc_key # Optional
		... Character scope triggers ...
	}
}
```

Source: Triggers Documentation

---

## all_state

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if all states meets the trigger. tooltip=key can be defined to override title

```pdx
all_state = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: state（Trigger）；any_state（Trigger）；owns_state（Trigger）；is_in_state（Trigger）；any_state_in（Trigger）；any_state_of（Trigger）；all_core_state（Trigger）；any_core_state（Trigger）

---

## all_subject_countries

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if all subject countries meet the trigger. tooltip=key can be defined to override title

```pdx
all_subject_countries = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: get_sorted_scored_countries_temp（Trigger）；is_subject（Trigger）；has_subject（Trigger）；is_subject_of（Trigger）；any_subject_country（Trigger）；countries（Dynamic Variable）；core_countries（Dynamic Variable）；game all_countries（Collection Input）

---

## all_unit_leader

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if all Unit Leaders of the Country in scope match the triggers.

tooltip=key can be defined to override title.

ex:

```pdx
GER = {
	all_unit_leader = {
		tooltip = my_loc_key # Optional
		include_invisible = yes # Optional - default = no
		... character scope triggers ...
	}
}
```

Source: Triggers Documentation

**相关条目**: is_unit_leader（Trigger）；any_unit_leader（Trigger）；has_unit_leader（Trigger）；has_unit_leader_flag（Trigger）；UnitLeader（Localization Object）；every_unit_leader（Effect）；unit_leader_event（Effect）；random_unit_leader（Effect）

---

## alliance_naval_strength_ratio

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Compares the estimated naval strength between the scope country, his allies and his enemies.

```pdx
alliance_naval_strength_ratio > 0.5
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: alliance_naval_strength_ratio（Dynamic Variable）；alliance_strength_ratio（Trigger）；naval_strength_ratio（Trigger）；enemies_naval_strength_ratio（Trigger）；strength_ratio（Trigger）；enemies_strength_ratio（Trigger）

---

## alliance_strength_ratio

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Compares the estimated army strength between the scope country, his allies and his enemies.

```pdx
alliance_strength_ratio > 0.5
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: alliance_strength_ratio（Dynamic Variable）；alliance_naval_strength_ratio（Trigger）；strength_ratio（Trigger）；naval_strength_ratio（Trigger）；enemies_strength_ratio（Trigger）；enemies_naval_strength_ratio（Trigger）；fighting_army_strength_ratio（Trigger）

---

## always

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

always returns specified value

```pdx
always = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

---

## amount_manpower_in_deployment_queue

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks for amount manpower currently in deploymentview. amount_manpower_in_training > 10

```pdx
amount_manpower_in_deployment_queue > 1000
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: amount_manpower_in_deployment_queue（Dynamic Variable）；has_manpower（Trigger）；foreign_manpower（Trigger）；has_army_manpower（Trigger）；army_manpower_in_state（Trigger）；garrison_manpower_need（Trigger）；has_manpower_to_become_leader（Trigger）；manpower_per_military_factory（Trigger）

---

## amount_research_slots

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check number of research current research slots

amount_research_slots > 2

```pdx
amount_research_slots > 3
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: amount_research_slots（Dynamic Variable）；original_research_slots（Trigger）；set_research_slots（Effect）；free_building_slots（Trigger）；num_operative_slots（Trigger）；num_free_operative_slots（Trigger）；can_research（Trigger）

---

## amount_taken_ideas

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

has current country picked specified amount of ideas. Category and slots is optional.

Excludes national_spirit, hidden, law = yes

```pdx
amount_taken_ideas = {
	amount < <int> (mandatory)
	categories = { military_staff } (optional)
	slots = { army_chief political_advisor } (optional)
}
```

Source: Triggers Documentation

**相关条目**: pc_is_state_claimed_and_taken_by（Trigger）；add_ideas（Effect）；swap_ideas（Effect）；remove_ideas（Effect）；disabled_ideas（Modifier）；show_ideas_tooltip（Effect）；remove_ideas_with_trait（Effect）

---

## and

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

all inside trigger must be true

Source: Triggers Documentation

---

## any_active_scientist

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if at least one active scientist of the Country in scope matches the triggers.

ex:

```pdx
GER = {
	any_active_scientist = {
		tooltip = my_loc_key # Optional
		... Character scope triggers ...
	}
}
```

Source: Triggers Documentation

**相关条目**: is_active_scientist（Trigger）；all_active_scientist（Trigger）；every_active_scientist（Effect）；random_active_scientist（Effect）；has_active_rule（Trigger）；has_active_mission（Trigger）；has_active_resistance（Trigger）；has_mio_policy_active（Trigger）

---

## any_allied_country

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Check if any allied country meets the trigger. Does not include the country itself. tooltip=key can be defined to override title

```pdx
any_allied_country = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: all_allied_country（Trigger）；every_allied_country（Effect）；random_allied_country（Effect）；ai_attitude_allied_weight（Dynamic Variable）；all_country（Trigger）；any_country（Trigger）；all_country_of（Trigger）；any_country_of（Trigger）

---

## any_army_leader

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if at least one Army Leader of the Country in scope matches the triggers.

tooltip=key can be defined to override title.

ex:

```pdx
GER = {
	any_army_leader = {
		tooltip = my_loc_key # Optional
		include_invisible = yes # Optional - default = no
		... character scope triggers ...
	}
}
```

Source: Triggers Documentation

**相关条目**: is_army_leader（Trigger）；all_army_leader（Trigger）；every_army_leader（Effect）；random_army_leader（Effect）；army_leader_cost_factor（Modifier）；army_leader_start_level（Modifier）；global_every_army_leader（Effect）；assign_army_leader_cp_cost（Modifier）

---

## any_character

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if any character meets the trigger. tooltip=key can be defined to override title

```pdx
any_character = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_character（Trigger）；all_character（Trigger）；has_character（Trigger）；is_character_slot（Trigger）；has_character_flag（Trigger）；Character（Localization Object）；character_name（Localization Formatter）；every_character（Effect）

---

## any_claim

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if there is a claim between a country and all others

```pdx
any_claim = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: add_claim_by（Effect）；add_state_claim（Effect）；remove_claim_by（Effect）；remove_state_claim（Effect）；ai_strategy_ignore_claim（Dynamic Variable）；army_claim_attack_factor（Modifier）；army_claim_defence_factor（Modifier）

---

## any_collection_element

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if the triggers are true for any of the elements in the collection.

If optional parameter `count` is set, then it checks if the number of elements that the trigger is true for is equal or larger than `count`.

### Example

```pdx
any_collection_element = {
	collection = {
		input = game:scope
		operators = { controlled_states }
	}
	is_core_of = PREV
}
```

```pdx
any_collection_element = {
	collection = {
		input = game:scope
		operators = { controlled_states }
	}
	is_core_of = PREV
	count = 3
}
```

Source: Triggers Documentation

**相关条目**: every_collection_element（Effect）；collection_size（Trigger）；collection_contains（Trigger）；count_in_collection（Trigger）；all_collection_elements（Trigger）；has_resources_in_collection（Trigger）；collection NAME（Collection Input）

---

## any_controlled_state

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if any of the states controlled by the scope country meets the trigger. tooltip=key can be defined to override title

```pdx
any_controlled_state = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: all_controlled_state（Trigger）；every_controlled_state（Effect）；random_controlled_state（Effect）；random_owned_controlled_state（Effect）；is_controlled_by（Trigger）；is_fully_controlled_by（Trigger）；num_of_controlled_states（Trigger）；is_owned_and_controlled_by（Trigger）

---

## any_core_state

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Check if any of the country core states for scope meets the trigger. tooltip=key can be defined to override title

```pdx
any_core_state = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: all_core_state（Trigger）；add_state_core（Effect）；every_core_state（Effect）；random_core_state（Effect）；remove_state_core（Effect）；is_core_of（Trigger）；core_compliance（Trigger）；core_resistance（Trigger）

---

## any_country

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if any country meets the trigger

```pdx
any_country = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: all_country（Trigger）；all_country_of（Trigger）；any_country_of（Trigger）；country_exists（Trigger）；has_country_flag（Trigger）；all_enemy_country（Trigger）；all_other_country（Trigger）；any_enemy_country（Trigger）

---

## any_country_division

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if any division meets the trigger. tooltip=key can be defined to override title

```pdx
any_country_division = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: every_country_division（Effect）；random_country_division（Effect）；country_lock_all_division_template（Effect）；any_state_division（Trigger）；ai_has_role_division（Trigger）；division_has_majority_template（Trigger）；division_has_battalion_in_template（Trigger）；division_template（Effect）

---

## any_country_of

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if any of the provided countries fulfill the specified triggers.

The `target` supports script constants and `tooltip` supports bindable localization.

### Example

```pdx
any_country_of = {
	tooltip = my_loc # Optional bindable localization
	target = { SWE NOR FIN DEN ICE }
	has_defensive_war = yes
}
```

```pdx
any_country_of = {
	tooltip = my_loc # Optional bindable localization
	target = constant:country_groups:nordics
	has_defensive_war = yes
}
```

Source: Triggers Documentation

**相关条目**: all_country（Trigger）；any_country（Trigger）；all_country_of（Trigger）；country_exists（Trigger）；has_country_flag（Trigger）；all_enemy_country（Trigger）；all_other_country（Trigger）；any_enemy_country（Trigger）

---

## any_country_with_core

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if any country with a core on the scoped state meets the trigger. tooltip=key can be defined to override title

```pdx
any_country_with_core = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: all_country_with_original_tag（Trigger）；any_country_with_original_tag（Trigger）；has_country_leader_with_trait（Trigger）；any_country_with_original_tag_of（Trigger）；any_other_country_with_original_tag_of（Trigger）；is_leading_volunteer_group_with_original_country（Trigger）；every_country_with_original_tag（Effect）；random_country_with_original_tag（Effect）

---

## any_country_with_original_tag

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if any country with current scope's original tag meets the trigger. Example:

```pdx
any_country_with_original_tag = {
	original_tag_to_check = ENG # the trigger check all countries that has this original tag
	# ... triggers to check
}
```

Source: Triggers Documentation

**相关条目**: all_country_with_original_tag（Trigger）；any_country_with_original_tag_of（Trigger）；any_other_country_with_original_tag_of（Trigger）；every_country_with_original_tag（Effect）；random_country_with_original_tag（Effect）；is_leading_volunteer_group_with_original_country（Trigger）；original_tag（Trigger）

---

## any_country_with_original_tag_of

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if any country that has an original tag that matches any of the provided countries fulfill the specified triggers.

The `target` supports script constants and `tooltip` supports bindable localization.

### Example

```pdx
any_country_with_original_tag_of = {
	tooltip = my_loc # Optional bindable localization
	target = { SWE NOR FIN DEN ICE }
	has_defensive_war = yes
}
```

```pdx
any_country_with_original_tag_of = {
	tooltip = my_loc # Optional bindable localization
	target = constant:country_groups:nordics
	has_defensive_war = yes
}
```

Source: Triggers Documentation

**相关条目**: all_country_with_original_tag（Trigger）；any_country_with_original_tag（Trigger）；any_other_country_with_original_tag_of（Trigger）；every_country_with_original_tag（Effect）；random_country_with_original_tag（Effect）；is_leading_volunteer_group_with_original_country（Trigger）；original_tag（Trigger）

---

## any_enemy_country

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if any enemy country meets the trigger. tooltip=key can be defined to override title

```pdx
any_enemy_country = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: all_enemy_country（Trigger）；every_enemy_country（Effect）；random_enemy_country（Effect）；has_enemy_naval_control（Trigger）；enemy_attrition（Modifier）；enemy_local_supplies（Modifier）；enemy_army_speed_factor（Modifier）；enemy_declare_war_tension（Modifier）

---

## any_guaranteed_country

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if any country with current scoped country guarantees. Example:

```pdx
any_guaranteed_country = {
	# ... triggers to check
}
```

Source: Triggers Documentation

**相关条目**: all_guaranteed_country（Trigger）；has_guaranteed（Trigger）；is_guaranteed_by（Trigger）；all_country（Trigger）；any_country（Trigger）；all_country_of（Trigger）；any_country_of（Trigger）；country_exists（Trigger）

---

## any_home_area_neighbor_country

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if any neighbor country in the home area meets the trigger. tooltip=key can be defined to override title

```pdx
any_home_area_neighbor_country = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_in_home_area（Trigger）；all_neighbor_country（Trigger）；any_neighbor_country（Trigger）；every_neighbor_country（Effect）；random_neighbor_country（Effect）；area（Trigger）；ships_in_area（Trigger）；air_home_defence_factor（Modifier）

---

## any_military_industrial_organization

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if at least one Military Industrial Organisation of the Country in scope matches the triggers.

tooltip=key can be defined to override title.

ex:

```pdx
GER = {
	any_military_industrial_organization = {
		tooltip = my_loc_key # Optional
		include_invisible = yes # Optional - default = no
		... MIO scope triggers ...
	}
}
```

Source: Triggers Documentation

**相关条目**: is_military_industrial_organization（Trigger）；all_military_industrial_organization（Trigger）；has_military_industrial_organization（Trigger）；every_military_industrial_organization（Effect）；random_military_industrial_organization（Effect）；military_industrial_organization_funds_gain（Modifier）；military_industrial_organization_policy_cost（Modifier）；military_industrial_organization_task_capacity（Modifier）

---

## any_navy_leader

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if at least one Navy Leader of the Country in scope matches the triggers.

tooltip=key can be defined to override title.

ex:

```pdx
GER = {
	any_navy_leader = {
		tooltip = my_loc_key # Optional
		include_invisible = yes # Optional - default = no
		... character scope triggers ...
	}
}
```

Source: Triggers Documentation

**相关条目**: is_navy_leader（Trigger）；all_navy_leader（Trigger）；every_navy_leader（Effect）；create_navy_leader（Effect）；random_navy_leader（Effect）；navy_leader_cost_factor（Modifier）；navy_leader_start_level（Modifier）；assign_navy_leader_cp_cost（Modifier）

---

## any_neighbor_country

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if any neighbor country meets the trigger. tooltip=key can be defined to override title

```pdx
any_neighbor_country = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: all_neighbor_country（Trigger）；any_home_area_neighbor_country（Trigger）；every_neighbor_country（Effect）；random_neighbor_country（Effect）；is_neighbor_of（Trigger）；all_neighbor_state（Trigger）；any_neighbor_state（Trigger）；is_owner_neighbor_of（Trigger）

---

## any_neighbor_state

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if any neighbor state meets the trigger. tooltip=key can be defined to override title

```pdx
any_neighbor_state = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: all_neighbor_state（Trigger）；every_neighbor_state（Effect）；random_neighbor_state（Effect）；is_neighbor_of（Trigger）；all_neighbor_country（Trigger）；any_neighbor_country（Trigger）；is_owner_neighbor_of（Trigger）；any_home_area_neighbor_country（Trigger）

---

## any_occupied_country

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if any any occupied meets the trigger. tooltip=key can be defined to override title

```pdx
any_occupied_country = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: all_occupied_country（Trigger）；occupied_country_tag（Trigger）；every_occupied_country（Effect）；random_occupied_country（Effect）；num_occupied_states（Trigger）；occupied_countries（Dynamic Variable）；occupied_operative_recruitment_chance（Modifier）

---

## any_of

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Runs a loop on an array and check a trigger for each value, if any true returns true. otherwise returns false

Example:

```pdx
any_of = {
	array = array_name
	value = value_name #optional (default 'value') current value in array will be stored in this temp variable
	index = index_name #optional (default 'index') current index in array will be stored in this temp variable
	#trigger 1
	#trigger 2 ...
}
```

Source: Triggers Documentation

---

## any_of_scopes

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Runs a loop on an array and check a trigger for each scope in it, if any true returns true. otherwise returns false

Example:

```pdx
any_of_scopes = {
	array = array_name
	tooltip = loc #if defined the trigger will output tooltip using this title. loc_NOT will be used if trigger is inside a NOT
	#trigger 1
	#trigger 2 ...
}
```

Source: Triggers Documentation

**相关条目**: all_of_scopes（Trigger）

---

## any_operative_leader

> 路径: Triggers
> **支持作用域**: CountryOperation
> **支持目标**: none

check if any operatives meets the trigger. tooltip=key can be defined to override title

```pdx
any_operative_leader = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: all_operative_leader（Trigger）；operative_leader_mission（Trigger）；operative_leader_operation（Trigger）；harm_operative_leader（Effect）；operative_leader_event（Effect）；create_operative_leader（Effect）；force_operative_leader_into_hiding（Effect）；is_operative（Trigger）

---

## any_other_country

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if any other country meets the trigger. Excludes current country. tooltip=key can be defined to override title

```pdx
any_other_country = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: all_other_country（Trigger）；any_other_country_of（Trigger）；any_other_country_with_original_tag_of（Trigger）；every_other_country（Effect）；random_other_country（Effect）；total_constructed_other（Dynamic Variable）；can_guarantee_other_ideologies（Modifier）；all_country（Trigger）

---

## any_other_country_of

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if any of the provided countries (except for the current country) fulfill the specified triggers.

The `target` supports script constants and `tooltip` supports bindable localization.

### Example

```pdx
any_other_country_of = {
	tooltip = my_loc # Optional bindable localization
	target = { SWE NOR FIN DEN ICE }
	has_defensive_war = yes
}
```

```pdx
any_other_country_of = {
	tooltip = my_loc # Optional bindable localization
	target = constant:country_groups:nordics
	has_defensive_war = yes
}
```

Source: Triggers Documentation

**相关条目**: all_other_country（Trigger）；any_other_country（Trigger）；any_other_country_with_original_tag_of（Trigger）；every_other_country（Effect）；random_other_country（Effect）；total_constructed_other（Dynamic Variable）；can_guarantee_other_ideologies（Modifier）；all_country（Trigger）

---

## any_other_country_with_original_tag_of

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if any country that has an original tag that matches any of the provided countries and isn't the current country fulfill the specified triggers.

The `target` supports script constants and `tooltip` supports bindable localization.

### Example

```pdx
any_country_with_original_tag_of = {
	tooltip = my_loc # Optional bindable localization
	target = { SWE NOR FIN DEN ICE }
	has_defensive_war = yes
}
```

```pdx
any_country_with_original_tag_of = {
	tooltip = my_loc # Optional bindable localization
	target = constant:country_groups:nordics
	has_defensive_war = yes
}
```

Source: Triggers Documentation

**相关条目**: all_country_with_original_tag（Trigger）；any_country_with_original_tag（Trigger）；any_country_with_original_tag_of（Trigger）；every_country_with_original_tag（Effect）；random_country_with_original_tag（Effect）；is_leading_volunteer_group_with_original_country（Trigger）；original_tag（Trigger）

---

## any_owned_state

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if any owned state meets the trigger. tooltip=key can be defined to override title

```pdx
any_owned_state = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: all_owned_state（Trigger）；every_owned_state（Effect）；random_owned_state（Effect）；random_owned_controlled_state（Effect）；is_owned_by（Trigger）；num_of_owned_factories（Trigger）；is_owned_and_controlled_by（Trigger）；num_owned_neighbour_states（Trigger）

---

## any_province_building_level

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: any

In the current state, checks if any province within the specified limit has a building of the specified level.

Example:

```pdx
any_province_building_level = {
	province = {
		id = 421  # Only check specific provinces instead of all in state, can specify multiple provinces on multiple lines.
		all_provinces = yes  # default: no. Mutually exclusive with 'id = xxx']
		limit_to_border = yes  # default: no. Only border provinces.
		limit_to_coastal = yes  # default: no. Only coastal provinces.
		limit_to_victory_point = yes  # default: no. Only provinces with > 0 victory points.
		limit_to_naval_base = yes  # default: no. Only provinces with a naval base.
	}
	building = bunker  # Building type.
	level < 3  # Building level to check.
}
```

Source: Triggers Documentation

**相关条目**: construct_building_in_random_province（Effect）；province_vp（Trigger）；controls_province（Trigger）；is_leading_army_in_province（Trigger）；free_building_slots（Trigger）；building_count_trigger（Trigger）；can_construct_building（Trigger）；non_damaged_building_level（Trigger）

---

## any_purchase_contract

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if at least one Purchase contract of the Country in scope matches the triggers.

tooltip=key can be defined to override title.

ex:

```pdx
GER = {
	any_purchase_contract = {
		tooltip = my_loc_key # Optional
		... Purchase Contract scope triggers ...
	}
}
```

Source: Triggers Documentation

**相关条目**: PurchaseContract（Localization Object）；every_purchase_contract（Effect）；cancel_purchase_contract（Effect）；create_purchase_contract（Effect）；random_purchase_contract（Effect）；contract_contains_equipment（Trigger）；all_purchase_contracts（Trigger）；license_purchase_cost（Modifier）

---

## any_scientist

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if at least one scientist of the Country in scope matches the triggers.

tooltip=key can be defined to override title.

ex:

```pdx
GER = {
	any_scientist = {
		tooltip = my_loc_key # Optional
		... Character scope triggers ...
	}
}
```

Source: Triggers Documentation

**相关条目**: has_scientist_level（Trigger）；is_active_scientist（Trigger）；all_active_scientist（Trigger）；any_active_scientist（Trigger）；is_scientist_injured（Trigger）；has_scientist_specialization（Trigger）；can_assign_supportive_scientist_to_faction（Trigger）；scientist（Dynamic Variable）

---

## any_state

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if any state meets the trigger. tooltip=key can be defined to override title

```pdx
any_state = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: state（Trigger）；all_state（Trigger）；owns_state（Trigger）；is_in_state（Trigger）；any_state_in（Trigger）；any_state_of（Trigger）；all_core_state（Trigger）；any_core_state（Trigger）

---

## any_state_division

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if any division meets the trigger. tooltip=key can be defined to override title

```pdx
any_state_division = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: every_state_division（Effect）；random_state_division（Effect）；ai_has_role_division（Trigger）；any_country_division（Trigger）；division_has_majority_template（Trigger）；division_has_battalion_in_template（Trigger）；division_template（Effect）；every_country_division（Effect）

---

## any_state_in

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if any state in the given category meets the trigger.

tooltip=key can be defined to override title.

The trigger takes one of the followings:

array: an array of states.

continent: A continent.

ai_area: The id of an area.

strategic_region: The id of an region.

- Note that no default tooltip is available for array and ai_area.

Example:

Check if the trigger is valid in any state in a continent:

```pdx
any_state_in = {	conteinent = europe
	FOO_TRIGGER = BAR
}
```

Source: Triggers Documentation

**相关条目**: state（Trigger）；all_state（Trigger）；any_state（Trigger）；owns_state（Trigger）；is_in_state（Trigger）；any_state_of（Trigger）；all_core_state（Trigger）；any_core_state（Trigger）

---

## any_state_of

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if any of the provided states fulfill the specified triggers.

The `target` supports script constants and `tooltip` supports bindable localization.

### Example

```pdx
any_state_of = {
	tooltip = my_loc # Optional bindable localization
	target = { 1 42 1992 }
	controller = {
		has_defensive_war = yes
	}
}
```

```pdx
any_state_of = {
	tooltip = my_loc # Optional bindable localization
	target = constant:country_groups:nordics
	controller = {
		has_defensive_war = yes
	}
}
```

Source: Triggers Documentation

**相关条目**: state（Trigger）；all_state（Trigger）；any_state（Trigger）；owns_state（Trigger）；is_in_state（Trigger）；any_state_in（Trigger）；all_core_state（Trigger）；any_core_state（Trigger）

---

## any_subject_country

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if any subject country meets the trigger. tooltip=key can be defined to override title

```pdx
any_subject_country = { … }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: every_subject_country（Effect）；random_subject_country（Effect）；is_subject（Trigger）；has_subject（Trigger）；is_subject_of（Trigger）；all_subject_countries（Trigger）；annex_subject_cost_factor（Modifier）；autonomy_gain_ll_to_subject（Modifier）

---

## any_unit_leader

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if at least one Unit Leader of the Country in scope matches the triggers.

tooltip=key can be defined to override title.

ex:

```pdx
GER = {
	any_unit_leader = {
		tooltip = my_loc_key # Optional
		include_invisible = yes # Optional - default = no
		... character scope triggers ...
	}
}
```

Source: Triggers Documentation

**相关条目**: is_unit_leader（Trigger）；all_unit_leader（Trigger）；has_unit_leader（Trigger）；has_unit_leader_flag（Trigger）；UnitLeader（Localization Object）；every_unit_leader（Effect）；unit_leader_event（Effect）；random_unit_leader（Effect）

---

## any_war_score

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

compares the warscore of all wars in a country to see if any fullfills the comparison condition 0-100 - Example: any_war_score > 40

Source: Triggers Documentation

**相关条目**: any_war_score（Dynamic Variable）；faction_influence_war_score_factor（Modifier）；pc_total_score（Trigger）；pc_current_score（Trigger）；faction_influence_score（Trigger）；add_autonomy_score（Effect）

---

## area

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: none

check state's strategic area id

Source: Triggers Documentation

**相关条目**: ships_in_area（Trigger）；is_in_home_area（Trigger）；any_home_area_neighbor_country（Trigger）

---

## armor

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

Check that average armor level of combatant is over a certain level

```pdx
armor > 0.5
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: estimated_intel_max_armor（Trigger）；armor_factor（Modifier）；army_armor_speed_factor（Modifier）；army_armor_attack_factor（Modifier）；army_armor_defence_factor（Modifier）；license_armor_purchase_cost（Modifier）；total_equipment_produced_armor（Dynamic Variable）

---

## army_manpower_in_state

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks for amount manpower currently the target state with option to specify a type.

Example:

```pdx
army_manpower_in_state = {
	state = <id> (variables supported)
	amount < <int> (variables supported)
	type > <equipment_type> (armor, infantry, etc.)
```

Source: Triggers Documentation

**相关条目**: has_army_manpower（Trigger）；deployed_army_manpower_k（Dynamic Variable）；has_manpower（Trigger）；foreign_manpower（Trigger）；garrison_manpower_need（Trigger）；has_manpower_to_become_leader（Trigger）；manpower_per_military_factory（Trigger）；has_manpower_for_recruit_change_to（Trigger）

---

## attack_skill_level

> 路径: Triggers
> **支持作用域**: CharacterCombatant
> **支持目标**: none

Compares attack skill level of a unit leader.

Example: attack_skill_level > 5

Source: Triggers Documentation

**相关条目**: attack_skill_level（Dynamic Variable）；skill（Trigger）；skill_advantage（Trigger）；defense_skill_level（Trigger）；planning_skill_level（Trigger）；logistics_skill_level（Trigger）；skill_level（Dynamic Variable）

---

## average_stats

> 路径: Triggers
> **支持作用域**: CharacterCombatant
> **支持目标**: none

Compares the average stats for a unit leader.

Example: average_stats > 10

Source: Triggers Documentation

**相关条目**: average_stats（Dynamic Variable）

---

## building_count_trigger

> 路径: Triggers

（官网该条目暂无详细文档，以下为简述）
Checks if the current scope has the specified amount of the specified building.

---

## buyer

> 路径: Triggers
> **支持作用域**: Purchase Contract
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Check the buyer country. Example: buyer = GER

Source: Triggers Documentation

---

## can_assign_supportive_scientist_to_faction

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if the faction from the country in scope has a free slot for a supportive scientist for the country with the specialization type

ex:

```pdx
Ger = {
	can_assign_supportive_scientist_to_faction = specialization_land
}
```

Source: Triggers Documentation

**相关条目**: assign_army_leader_cp_cost（Modifier）；assign_navy_leader_cp_cost（Modifier）；add_mio_design_team_assign_cost（Effect）；set_mio_design_team_assign_cost（Effect）；add_mio_industrial_manufacturer_assign_cost（Effect）；set_mio_industrial_manufacturer_assign_cost（Effect）；military_industrial_organization_design_team_assign_cost（Modifier）；military_industrial_organization_industrial_manufacturer_assign_cost（Modifier）

---

## can_be_captured

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
can_be_captured = yes/no
```

Checks if the current character can be captured while deployed in a division

Source: Triggers Documentation

**相关条目**: is_general_captured（Trigger）；is_operative_captured（Trigger）；has_captured_operative（Trigger）；has_any_captured_general（Trigger）；has_any_general_captured_by（Trigger）；release_captured_generals_from（Effect）

---

## can_be_country_leader

> 路径: Triggers
> **支持作用域**: CountryCharacter
> **支持目标**: none

Returns true if specified character has a least one country leader role.

Example:

can_be_country_leader = GER_erwin_rommelGER_erwin_rommel = { can_be_country_leader = yes }

Source: Triggers Documentation

**相关条目**: is_country_leader（Trigger）；has_country_leader（Trigger）；has_country_leader_ideology（Trigger）；has_country_leader_with_trait（Trigger）；country_leader（Dynamic Variable）；country_leader_desc（Localization Formatter）；kill_country_leader（Effect）；create_country_leader（Effect）

---

## can_build_railway

> 路径: Triggers

（官网该条目暂无详细文档，以下为简述）
Checks if a railway can be built according to specifications. Example

---

## can_construct_building

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: none

Checks if the country (as ROOT) and state in scope can build a building in the state.

ex:

```pdx
GER = {
	65 = {
		can_construct_building = land_facility
	}
}
```

Source: Triggers Documentation

**相关条目**: construct_building_in_random_province（Effect）；free_building_slots（Trigger）；building_count_trigger（Trigger）；non_damaged_building_level（Trigger）；any_province_building_level（Trigger）；Building（Localization Object）；building_level（Dynamic Variable）；damage_building（Effect）

---

## can_declare_war_on

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

checks if the country could potentially declare a war on the target ( according to game rules, relationship, etc... ). Example can_declare_war_on = GER

Source: Triggers Documentation

**相关条目**: declare_war_on（Effect）；ai_strategy_declare_war（Dynamic Variable）；enemy_declare_war_tension（Modifier）；has_war（Trigger）；has_war_with（Trigger）；any_war_score（Trigger）；has_civil_war（Trigger）；is_border_war（Trigger）

---

## can_research

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if country can research technology

```pdx
can_research = my_tech
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: amount_research_slots（Trigger）；original_research_slots（Trigger）；has_mio_research_category（Trigger）；has_faction_research_unlocked（Trigger）；research_bonus（Dynamic Variable）；add_research_slot（Effect）；set_research_slots（Effect）

---

## can_select_trait

> 路径: Triggers
> **支持作用域**: CharacterCombatant
> **支持目标**: none

check if leader can select a trait

```pdx
can_select_trait = offensive_doctrine
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: select_tech_tree_icon_origin（Effect）；has_trait（Trigger）；has_mio_trait（Trigger）；has_idea_with_trait（Trigger）；is_mio_trait_available（Trigger）；is_mio_trait_completed（Trigger）；has_country_leader_with_trait（Trigger）；add_trait（Effect）

---

## career_profile_check_medal

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Checks if the required medal is achieved and collected

```pdx
career_profile_check_medal = {
  medal = raining_debris_medal
  ???
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: career_profile_check_ratio（Trigger）；career_profile_check_value（Trigger）；career_profile_check_points（Trigger）；career_profile_check_ribbon（Trigger）；career_profile_check_playthrough_ratio（Trigger）；career_profile_check_playthrough_value（Trigger）；num_of_career_profile_points（Trigger）；career_profile_has_player_flag（Trigger）

---

## career_profile_check_playthrough_ratio

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Compares the ratio (first/second) of two playthrough values to a number

```pdx
career_profile_check_playthrough_ratio = {
  first = enemy_casualties
  second = total_own_casualties
  ratio = 4
  compare = greater_than_or_equals
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: career_profile_check_playthrough_value（Trigger）；career_profile_check_ratio（Trigger）；career_profile_set_temp_playthrough_variable（Trigger）；career_profile_check_medal（Trigger）；career_profile_check_value（Trigger）；career_profile_check_points（Trigger）；career_profile_check_ribbon（Trigger）；num_of_career_profile_points（Trigger）

---

## career_profile_check_playthrough_value

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Compares a playthrough value to a number

```pdx
career_profile_check_playthrough_value = {
  plan_landlocked_battleship > 1
  plan_landlocked_carrier > 0
}
career_profile_check_playthrough_value = {
  var = deployed_airplanes_with_air_defense_gold
  value = 100
  compare = greater_than_or_equals
  tooltip = CAREER_PROFILE_TRIGGER_DEPLOYED_AIRPLANES_WITH_AIR_DEFENSE
  tooltip_value = 100
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: career_profile_check_playthrough_ratio（Trigger）；career_profile_set_temp_playthrough_variable（Trigger）；career_profile_check_medal（Trigger）；career_profile_check_ratio（Trigger）；career_profile_check_value（Trigger）；career_profile_check_points（Trigger）；career_profile_check_ribbon（Trigger）；num_of_career_profile_points（Trigger）

---

## career_profile_check_points

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Compares a career points value to a number

```pdx
career_profile_check_points = {
  value = 5000
  compare = greater_than_or_equals
  tooltip = CAREER_PROFILE_TRIGGER_MINED_SEA_REGIONS
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_of_career_profile_points（Trigger）；career_profile_check_medal（Trigger）；career_profile_check_ratio（Trigger）；career_profile_check_value（Trigger）；career_profile_check_ribbon（Trigger）；career_profile_check_playthrough_ratio（Trigger）；career_profile_check_playthrough_value（Trigger）

---

## career_profile_check_ratio

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Compares the ratio (first/second) of two career profile values to a number

```pdx
Possible the same as #career_profile_check_playthrough_ratio.
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: career_profile_check_playthrough_ratio（Trigger）；career_profile_check_medal（Trigger）；career_profile_check_value（Trigger）；career_profile_check_points（Trigger）；career_profile_check_ribbon（Trigger）；career_profile_check_playthrough_value（Trigger）；num_of_career_profile_points（Trigger）；career_profile_has_player_flag（Trigger）

---

## career_profile_check_ribbon

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Checks if the required ribbon is achieved and collected

```pdx
career_profile_check_ribbon = {
  ribbon = orchestra_of_boom
  tooltip = my_loc_key
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: career_profile_check_medal（Trigger）；career_profile_check_ratio（Trigger）；career_profile_check_value（Trigger）；career_profile_check_points（Trigger）；career_profile_check_playthrough_ratio（Trigger）；career_profile_check_playthrough_value（Trigger）；num_of_career_profile_points（Trigger）；career_profile_has_player_flag（Trigger）

---

## career_profile_check_value

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Compares a career profile value to a number

```pdx
Possible the same as #career_profile_check_playthrough_value.
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: career_profile_check_medal（Trigger）；career_profile_check_ratio（Trigger）；career_profile_check_points（Trigger）；career_profile_check_ribbon（Trigger）；career_profile_check_playthrough_ratio（Trigger）；career_profile_check_playthrough_value（Trigger）；num_of_career_profile_points（Trigger）；career_profile_has_player_flag（Trigger）

---

## career_profile_has_player_flag

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Checks if the flag is set for the local player

```pdx
career_profile_has_player_flag = career_profile_overrun_infantry_flag
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: career_profile_check_medal（Trigger）；career_profile_check_ratio（Trigger）；career_profile_check_value（Trigger）；career_profile_check_points（Trigger）；career_profile_check_ribbon（Trigger）；num_of_career_profile_points（Trigger）；career_profile_set_temp_variable（Trigger）；career_profile_check_playthrough_ratio（Trigger）

---

## career_profile_set_temp_playthrough_variable

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Sets a temporary variable to a value or another variable

Example:

```pdx
career_profile_set_temp_playthrough_variable = {
	var = num_dogs
	value = num_dogs_in_career_profile
}
```

Source: Triggers Documentation

**相关条目**: career_profile_set_temp_variable（Trigger）；career_profile_check_playthrough_ratio（Trigger）；career_profile_check_playthrough_value（Trigger）；career_profile_check_medal（Trigger）；career_profile_check_ratio（Trigger）；career_profile_check_value（Trigger）；career_profile_check_points（Trigger）；career_profile_check_ribbon（Trigger）

---

## career_profile_set_temp_variable

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Sets a temporary variable to a value or another variable

Example:

```pdx
career_profile_set_temp_variable = {
	var = num_dogs
	value = num_dogs_in_career_profile
}
```

Source: Triggers Documentation

**相关条目**: career_profile_set_temp_playthrough_variable（Trigger）；career_profile_check_medal（Trigger）；career_profile_check_ratio（Trigger）；career_profile_check_value（Trigger）；career_profile_check_points（Trigger）；career_profile_check_ribbon（Trigger）；num_of_career_profile_points（Trigger）；career_profile_has_player_flag（Trigger）

---

## casualties

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Check the amount of casualties a country has suffered in all of it's wars

```pdx
casualties > 10000
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: casualties（Dynamic Variable）；casualties_k（Trigger）；casualties_inflicted_by（Trigger）；has_casualties_war_support（Trigger）；weekly_casualties_war_support（Modifier）

---

## casualties_inflicted_by

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks the casualties infliced by the speficied country to the scopped country.

E.g. true if Germany has been inflicted more than 200k casualties by Poland:

```pdx
GER = {
	casualties_inflicted_by = {
		opponent = POL
		thousands > 200
	}
}
```

Source: Triggers Documentation

**相关条目**: casualties（Trigger）；casualties_k（Trigger）；has_casualties_war_support（Trigger）；weekly_casualties_war_support（Modifier）

---

## casualties_k

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Check the amount of casualties in thousands a country has suffered in all of it's wars

```pdx
casualties_k > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: casualties_k（Dynamic Variable）；casualties（Trigger）；casualties_inflicted_by（Trigger）；has_casualties_war_support（Trigger）；weekly_casualties_war_support（Modifier）

---

## check_expr

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Evaluates a math expression and returns true when the result is non-zero.

### Parameters

- `Expression`: Any supported math expression.

### Example

```pdx
check_expr = { value = 2  add = 3  greater_than = 4 }
```

Source: Triggers Documentation

**相关条目**: debug_math_expr（Trigger）；check_variable（Trigger）；career_profile_check_medal（Trigger）；career_profile_check_ratio（Trigger）；career_profile_check_value（Trigger）；career_profile_check_points（Trigger）；career_profile_check_ribbon（Trigger）；career_profile_check_playthrough_ratio（Trigger）

---

## check_variable

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Compares a variable to a number or another variable

ex:

```pdx
check_variable = {
	var = varname
	value = 12	# accepts variables
	compare = equals
	# possible values for compare :
	# less_than, less_than_or_equals
	# greater_than, greater_than_or_equals
	# equals, not_equals
	tooltip = loc_str_id_with_LEFT_and_RIGHT  #localized text with LEFT and/or RIGHT tokens in it
}
```

```pdx
# some shorter versions :
check_variable = { varname = 0 }
```

```pdx
check_variable = { varname > 12 }
```

```pdx
check_variable = { varname < 42 }
```

```pdx
check_variable = { varname > another_varname }
```

Source: Triggers Documentation

**相关条目**: check_expr（Trigger）；career_profile_check_medal（Trigger）；career_profile_check_ratio（Trigger）；career_profile_check_value（Trigger）；career_profile_check_points（Trigger）；career_profile_check_ribbon（Trigger）；career_profile_check_playthrough_ratio（Trigger）；career_profile_check_playthrough_value（Trigger）

---

## civilwar_target

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

civilwar target is ( for civil wars checks )

```pdx
civilwar_target = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_event_target（Trigger）；is_target_of_coup（Trigger）；resistance_target（Trigger）；target_conscription_amount（Trigger）；add_civil_war_target（Effect）；cic_to_target_factor（Modifier）

---

## clamp_temp_variable

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

clamps a temp variable between two values/variables

Source: Triggers Documentation

**相关条目**: clamp_temp_variable（Effect）；clamp_variable（Effect）；set_temp_variable（Trigger）；round_temp_variable（Trigger）；add_to_temp_variable（Trigger）；divide_temp_variable（Trigger）；modulo_temp_variable（Trigger）；multiply_temp_variable（Trigger）

---

## clear_temp_array

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Clears the contents of a temporary array

Example:

```pdx
clear_temp_array = array_name
```

Source: Triggers Documentation

**相关条目**: clear_temp_array（Effect）；add_to_temp_array（Trigger）；resize_temp_array（Trigger）；remove_from_temp_array（Trigger）；is_in_array（Trigger）

---

## collection_contains

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Checks if the provided collection contains all the provided elements. Possible types to check for are:

- Countries

### Example

```pdx
collection_contains = {
	collection = game:all_countries
	countries = { ENG GER }
}
```

```pdx
collection_contains = {
	collection = game:all_countries
	country = FRA
}
```

Source: Triggers Documentation

**相关条目**: contract_contains_equipment（Trigger）；collection_size（Trigger）；count_in_collection（Trigger）；any_collection_element（Trigger）；all_collection_elements（Trigger）；has_resources_in_collection（Trigger）；collection NAME（Collection Input）；every_collection_element（Effect）

---

## collection_size

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Compares size of a collection to a value

NOTE! Comparison is inclusive, so "value > X" actually means "value >= X" etc.!!!

### Example

```pdx
collection_size = {
	input = collection_id # see the documentation in common/collections for detailed info
	value > N # supported operators: <, >, =
	value < M # multiple comparisons are allowed!
	value < VAR # variables can be used
}
```

Source: Triggers Documentation

**相关条目**: collection_contains（Trigger）；count_in_collection（Trigger）；any_collection_element（Trigger）；all_collection_elements（Trigger）；has_resources_in_collection（Trigger）；collection NAME（Collection Input）；every_collection_element（Effect）；has_mio_size（Trigger）

---

## command_power

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if available command power is more or less that specified value

command_power > 1.5

```pdx
command_power > 1
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: command_power（Dynamic Variable）；command_power_daily（Trigger）；add_command_power（Effect）；max_command_power（Modifier）；command_power_gain（Modifier）；max_command_power_mult（Modifier）；command_power_gain_mult（Modifier）

---

## command_power_daily

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if daily command power increase is more or less that specified value

command_power_daily > 1.5

```pdx
command_power_daily > 1
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: command_power_daily（Dynamic Variable）；command_power（Trigger）；add_command_power（Effect）；max_command_power（Modifier）；command_power_gain（Modifier）；max_command_power_mult（Modifier）；command_power_gain_mult（Modifier）

---

## compare_autonomy_progress_ratio

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if autonomy progress ratio is higher than value, example:

compare_autonomy_progress_ratio > 0.5

```pdx
compare_autonomy_progress_ratio > 0.5
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: compare_autonomy_progress_ratio（Dynamic Variable）；compare_autonomy_state（Trigger）；add_project_progress_ratio（Effect）；raid_reduce_project_progress_ratio（Effect）；autonomy_ratio（Dynamic Variable）；add_autonomy_ratio（Effect）；compare_intel_with（Trigger）；compare_ideology_with_faction（Trigger）

---

## compare_autonomy_state

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if autonomy state is higher than other one, example:

compare_autonomy_state > puppet

```pdx
compare_autonomy_state > autonomy_dominion
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: compare_autonomy_progress_ratio（Trigger）；has_autonomy_state（Trigger）；compare_intel_with（Trigger）；compare_ideology_with_faction（Trigger）；set_autonomy（Effect）；autonomy_gain（Modifier）；autonomy_ratio（Dynamic Variable）

---

## compare_ideology_with_faction

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Compares the ideology support of the country's ruling party for the ideology of the faction it wants to join

### Example

```pdx
compare_ideology_with_faction = {
	value > 0.5
	leader = FROM
}
```

Source: Triggers Documentation

**相关条目**: compare_intel_with（Trigger）；is_in_faction_with（Trigger）；compare_autonomy_state（Trigger）；compare_autonomy_progress_ratio（Trigger）；has_ideology（Trigger）；has_ideology_group（Trigger）；ideology_support_trigger（Trigger）

---

## compare_intel_with

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Compare the intel of the scoped country with the specified one:

```pdx
GER = {
	# is true if all predicates are satisfied
	compare_intel_with = {
		target = POL
		civilian_intel > 0.5  # GER has at least 0.5 more civ. intel than POL
		army_intel = 0  # GER has as much army intel as POL
		navy_intel < 0  # POL has more navy intel than GER
		# airforce_intel is not specified and thus ignored in the comparison
	}
}
```

Source: Triggers Documentation

**相关条目**: compare_ideology_with_faction（Trigger）；compare_autonomy_state（Trigger）；compare_autonomy_progress_ratio（Trigger）；has_war_with（Trigger）；is_ally_with（Trigger）；has_truce_with（Trigger）；war_length_with（Trigger）

---

## compliance

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: any

Compares the current compliance level of a state to a value. Example: compliance > 50

Source: Triggers Documentation

**相关条目**: compliance（Dynamic Variable）；core_compliance（Trigger）；compliance_speed（Trigger）；add_compliance（Effect）；set_compliance（Effect）；compliance_gain（Modifier）

---

## compliance_speed

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: any

Compares the current compliance speed of a state to a value. Example: compliance_speed > 50

Source: Triggers Documentation

**相关条目**: compliance_speed（Dynamic Variable）；compliance（Trigger）；core_compliance（Trigger）；add_compliance（Effect）；set_compliance（Effect）；compliance_gain（Modifier）

---

## conscription_ratio

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks conscription ratio of the country compared to target conscription ratio.

```pdx
conscription_ratio < 0.2
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: target_conscription_amount（Trigger）；current_conscription_amount（Trigger）；conscription（Modifier）；conscription_factor（Modifier）；ic_ratio（Trigger）；fuel_ratio（Trigger）；energy_ratio（Trigger）；strength_ratio（Trigger）

---

## contract_contains_equipment

> 路径: Triggers
> **支持作用域**: Purchase Contract
> **支持目标**: none

Check if contract contains equipment category, equipment archetype or equipment.

Example:

```pdx
contract_contains_equipment = infantry_equipment
```

Source: Triggers Documentation

**相关条目**: collection_contains（Trigger）；any_purchase_contract（Trigger）；PurchaseContract（Localization Object）；every_purchase_contract（Effect）；cancel_purchase_contract（Effect）；create_purchase_contract（Effect）；random_purchase_contract（Effect）；has_equipment（Trigger）

---

## controls_province

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check controller for province

```pdx
controls_province = 1239
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: controls_state（Trigger）；province_vp（Trigger）；any_province_building_level（Trigger）；is_leading_army_in_province（Trigger）；Province（Localization Object）；goto_province（Effect）；set_province_name（Effect）；reset_province_name（Effect）

---

## controls_state

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMCAPITAL

check controller for state(s)

```pdx
controls_state = 39
controls_state = var:state
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: controls_province（Trigger）；state（Trigger）；all_state（Trigger）；any_state（Trigger）；owns_state（Trigger）；is_in_state（Trigger）；any_state_in（Trigger）；any_state_of（Trigger）

---

## convoy_threat

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

A trigger to check convoy threat for a country. Controlled by NAVAL_CONVOY_DANGER defines. Returns a value between 0 and 1. Example convoy_threat > 0.5

Source: Triggers Documentation

**相关条目**: convoy_threat（Dynamic Variable）；threat（Trigger）；mine_threat（Trigger）；convoy_retreat_speed（Modifier）；convoy_escort_efficiency（Modifier）；total_equipment_produced_convoy（Dynamic Variable）；convoy_raiding_efficiency_factor（Modifier）；underway_replenishment_convoy_cost（Modifier）

---

## core_compliance

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Compares the core (average of all occupied states) compliance value of occupied_country_tag that is occuppied by the country in current scope.

Example:

```pdx
core_compliance = {
	occupied_country_tag = ITA
	value > 35
}
```

Source: Triggers Documentation

**相关条目**: core_compliance（Dynamic Variable）；compliance（Trigger）；compliance_speed（Trigger）；add_compliance（Effect）；set_compliance（Effect）；compliance_gain（Modifier）

---

## core_resistance

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Compares the core (average of all occupied states) resistance value of occupied_country_tag that is occuppied by the country in current scope.

Example:

```pdx
core_resistance = {
	occupied_country_tag = ITA
	value > 35
}
```

Source: Triggers Documentation

**相关条目**: core_resistance（Dynamic Variable）；is_core_of（Trigger）；all_core_state（Trigger）；any_core_state（Trigger）；core_compliance（Trigger）；any_country_with_core（Trigger）；has_core_occupation_modifier（Trigger）；resistance（Trigger）

---

## count_in_collection

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks the size of a given collection.

Note: unit and building and manpower are mutually exclusive

### Example

```pdx
count_in_collection = {
	collection = {
		input = game:scope
		operators = { faction_members }
		name = FACTION
	}
	unit = armor  # (optional) checks the number of subunits that have the correct equipment type
	buildings = {industrial_complex } # (optional) checks the number of building types in total
	manpower = yes # (optional, default: no) checks the number of deployed manpower
	equipment_ratio = 0.9 (optional, only works with land units default 0) what percentage of equipment the division needs to atleast have to be counted
	unit_category = { marine marine_commando category_fighter }(optional) checks the number of sub units that match a certain sub unit definition / category
	stockpile = light_tank_equipment (optional) counts the amount of a certain archetype in the countries stockpile
	size > 10
}
```

Source: Triggers Documentation

**相关条目**: count_triggers（Trigger）；building_count_trigger（Trigger）；resource_count_trigger（Trigger）；collection_size（Trigger）；collection_contains（Trigger）；any_collection_element（Trigger）；all_collection_elements（Trigger）；has_resources_in_collection（Trigger）

---

## count_triggers

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Returns true if the specified number of sub-triggers return true

```pdx
count_triggers = { amount = 2 <trigger> <trigger> <trigger> }
```

Source: Triggers Documentation

**相关条目**: count_in_collection（Trigger）；building_count_trigger（Trigger）；resource_count_trigger（Trigger）

---

## country_exists

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if the specified country exist

```pdx
country_exists = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: exists（Trigger）；scope_exists（Trigger）；all_country（Trigger）；any_country（Trigger）；all_country_of（Trigger）；any_country_of（Trigger）；has_country_flag（Trigger）；all_enemy_country（Trigger）

---

## current_conscription_amount

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks the current conscription amount of the country.

```pdx
current_conscription_amount > 2000
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: pc_current_score（Trigger）；conscription_ratio（Trigger）；target_conscription_amount（Trigger）；conscription（Modifier）；conscription_factor（Modifier）；current_party_ideology_group（Dynamic Variable）；potential_and_current_enemies（Dynamic Variable）

---

## custom_override_tooltip

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

An `AND` trigger that has an overridden custom tooltip.

A positive tooltip can be set with `tooltip` and the tooltip to be used inside a NOT can be set with `not_tooltip`.

If no positive tooltip is provided and the root key is a localization key (not a formatter, see formatted localization ),

then a negative tooltip will be generated by appending `_NOT` to the root localization for the positive tooltip.

Both tooltip and `not_tooltip` are bindable localizations .

### Examples

```pdx
custom_override_tooltip = {
	tooltip = MY_TOOLTIP # Simple loc key tooltip
	not_tooltip = MY_TOOLTIP_NOT
	<other triggers>
}
```

```pdx
custom_override_tooltip = {
	tooltip = MY_TOOLTIP
	# Implicit:
	#not_tooltip = MY_TOOLTIP_NOT
	<other triggers>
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
	# Implicit:
	# not_tooltip = {
	#	localization_key = MY_TOOLTIP_NOT
	#	IMPORTANT_QUESTION = {
	#		localization_key = MEANING_OF_LIFE
	#		ANSWER = "42"
	#	}
	#	JUST_AS_IMPORTANT = OR_NOT
	#}
	<other triggers>
}
```

Source: Triggers Documentation

**相关条目**: custom_override_tooltip（Effect）；custom_trigger_tooltip（Trigger）；custom_effect_tooltip（Effect）；add_relation_rule_override（Effect）；remove_relation_rule_override（Effect）；has_custom_difficulty_setting（Trigger）；has_completed_custom_achievement（Trigger）；has_any_custom_difficulty_setting（Trigger）

---

## custom_trigger_tooltip

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Alias for custom_override_tooltip trigger (see that trigger for more info). Kept for backward compatibility.

Prefer custom_override_tooltip instead.

```pdx
custom_trigger_tooltip = {
    tooltip = sunrise_invasion_tt
    any_state = {
        is_owned_by = JAP
        is_on_continent = europe
        is_coastal = yes
    }
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: custom_override_tooltip（Trigger）；custom_effect_tooltip（Effect）；has_custom_difficulty_setting（Trigger）；has_completed_custom_achievement（Trigger）；has_any_custom_difficulty_setting（Trigger）；has_country_custom_difficulty_setting（Trigger）；meta_trigger（Trigger）

---

## date

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

checks for a specific date

```pdx
date < 1950.01.01
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: date（Dynamic Variable）；has_start_date（Trigger）

---

## days_since_capitulated

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks the number of days since the country last capitulated, even if it is no longer capitulated.

If it has not ever capitulated, the value is extremely large.

It is recommended to combine this with has_capitulated = yes when you specifically want to ignore non-active capitulations.

Examples:

```pdx
HOL = { has_capitulated = yes days_since_capitulated > 60 } # The Netherlands has been capitulated for more than two months
```

```pdx
FRA = { has_capitulated = yes days_since_capitulated < 21 } # France has capitulated sometime within the past three weeks
```

```pdx
GER = { OR = { has_capitulated = no days_since_capitulated > 14 } } # Germany is not both actively and recently capitulated
```

Source: Triggers Documentation

**相关条目**: days_since_capitulated（Dynamic Variable）；days_since_last_strategic_bombing（Trigger）；has_capitulated（Trigger）；num_days（Dynamic Variable）；add_days_remove（Effect）；days_mission_timeout（Dynamic Variable）；days_decision_timeout（Dynamic Variable）

---

## days_since_last_strategic_bombing

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks the days since last strategic bombing.

days_since_last_strategic_bombing < 10

```pdx
days_since_last_strategic_bombing < 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: days_since_last_strategic_bombing（Dynamic Variable）；days_since_capitulated（Trigger）；air_strategic_bomber_bombing_factor（Modifier）；has_bombing_war_support（Trigger）；air_bombing_targetting（Modifier）；weekly_bombing_war_support（Modifier）

---

## deal_completion

> 路径: Triggers
> **支持作用域**: Purchase Contract
> **支持目标**: none

Check value of purchase contract completion. Example: deal_completition < 0.6

Source: Triggers Documentation

**相关条目**: reduce_focus_completion_cost（Effect）

---

## debug_math_expr

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Evaluates a math expression and writes the numeric result to the tooltip.

Always returns true and is intended for debugging scripts.

### Parameters

- `Expression`: Any supported math expression.

### Example

```pdx
debug_math_expr = { value = 120  add = 15  clamp = { min = 0  max = 100 } }
```

Source: Triggers Documentation

**相关条目**: check_expr（Trigger）；Math Expressions（Script Concept）；is_debug（Trigger）

---

## decryption_progress

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks decryption ratio against a country. Example:

```pdx
decryption_progress = {
	target = GER
	value > 0.5
}
```

```pdx
#or decryption_progress@GER as variable
```

Source: Triggers Documentation

**相关条目**: decryption_progress（Dynamic Variable）；focus_progress（Trigger）；surrender_progress（Trigger）；compare_autonomy_progress_ratio（Trigger）；is_active_decryption_bonuses_enabled（Trigger）；add_breakthrough_progress（Effect）；add_project_progress_ratio（Effect）

---

## defense_skill_level

> 路径: Triggers
> **支持作用域**: CharacterCombatant
> **支持目标**: none

Compares defense skill level of a unit leader.

Example: defense_skill_level > 5

Source: Triggers Documentation

**相关条目**: defense_skill_level（Dynamic Variable）；skill（Trigger）；skill_advantage（Trigger）；attack_skill_level（Trigger）；planning_skill_level（Trigger）；logistics_skill_level（Trigger）；skill_level（Dynamic Variable）

---

## difficulty

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

check if the difficulty is above or below specified value 0-2 (difficulty enum). Example: difficulty > 0 (above easy)

Source: Triggers Documentation

**相关条目**: difficulty（Dynamic Variable）；has_custom_difficulty_setting（Trigger）；has_any_custom_difficulty_setting（Trigger）；has_country_custom_difficulty_setting（Trigger）

---

## dig_in

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check if we have digin level (lowest)

```pdx
dig_in > 0.5
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: max_dig_in（Modifier）；dig_in_speed（Modifier）；max_dig_in_factor（Modifier）；dig_in_speed_factor（Modifier）；dont_lose_dig_in_on_attack（Modifier）

---

## distance_to

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check distance between two states

```pdx
distance_to = {
    value > 1000
    target = 49
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: distance_to（Dynamic Variable）；naval_commando_raid_distance（Modifier）

---

## divide_temp_variable

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Divides a temporary variable by a value, another variable, or a math expression .

### Examples

```pdx
divide_temp_variable = { num_dogs = 2 }
```

```pdx
divide_temp_variable = {
	num_dogs = { value = num_cats  add = 1 }
}
```

Source: Triggers Documentation

**相关条目**: divide_temp_variable（Effect）；divide_variable（Effect）；set_temp_variable（Trigger）；clamp_temp_variable（Trigger）；round_temp_variable（Trigger）；add_to_temp_variable（Trigger）；modulo_temp_variable（Trigger）；multiply_temp_variable（Trigger）

---

## division_has_battalion_in_template

> 路径: Triggers
> **支持作用域**: Not listed
> **支持目标**: none

checks if division template has the subunit type.

```pdx
division_has_battalion_in_template = light_armor
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: division_has_majority_template（Trigger）；division_template（Effect）；change_division_template（Effect）；set_division_template_cap（Effect）；set_division_template_lock（Effect）；clear_division_template_cap（Effect）；add_units_to_division_template（Effect）；create_colonial_division_template（Effect）

---

## division_has_majority_template

> 路径: Triggers
> **支持作用域**: Not listed
> **支持目标**: none

checks if division template has majority of subunit type.

```pdx
division_has_majority_template = light_armor
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_template_majority_unit（Trigger）；has_template_ai_majority_unit（Trigger）；division_has_battalion_in_template（Trigger）；division_template（Effect）；change_division_template（Effect）；set_division_template_cap（Effect）；set_division_template_lock（Effect）；clear_division_template_cap（Effect）

---

## divisions_in_border_state

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks for amount of divisions in specified state owned by current country.

```pdx
divisions_in_border_state = {
    type = infantry
    size > 10
    state = 49
    border_state = var:state
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: divisions_in_state（Trigger）；is_border_war（Trigger）；has_border_war（Trigger）；is_border_conflict（Trigger）；has_border_war_with（Trigger）；has_border_war_between（Trigger）；num_divisions（Trigger）；ai_wants_divisions（Trigger）

---

## divisions_in_state

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks for amount of divisions in specified state owned by current country.

```pdx
divisions_in_state = {
	state = state_id
	size > 42
	type = unit type eg. infantry, armor (optional)
	unit = specific unit eg. mountaineers, light_tank (optional)
}
```

Source: Triggers Documentation

**相关条目**: divisions_in_border_state（Trigger）；num_divisions（Trigger）；ai_wants_divisions（Trigger）；num_divisions_in_states（Trigger）；num_fake_intel_divisions（Trigger）

---

## enemies_naval_strength_ratio

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Compares the estimated navy strength between the scope country and all its enemies

```pdx
enemies_naval_strength_ratio > 0.5
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: enemies_naval_strength_ratio（Dynamic Variable）；enemies_strength_ratio（Trigger）；naval_strength_ratio（Trigger）；alliance_naval_strength_ratio（Trigger）；strength_ratio（Trigger）；alliance_strength_ratio（Trigger）

---

## enemies_strength_ratio

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Compares the estimated army strength between the scope country and all its enemies

```pdx
enemies_strength_ratio > 0.5
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: enemies_strength_ratio（Dynamic Variable）；enemies_naval_strength_ratio（Trigger）；strength_ratio（Trigger）；naval_strength_ratio（Trigger）；alliance_strength_ratio（Trigger）；fighting_army_strength_ratio（Trigger）；alliance_naval_strength_ratio（Trigger）

---

## energy_ratio

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

```pdx
energy_ratio > 0.8
```

Compare current energy fulfilment to the factories, with 1 being 100% and 0 being 0%

Source: Triggers Documentation

**相关条目**: energy_ratio（Dynamic Variable）；energy_gain_factor（Modifier）；factory_energy_consumption（Modifier）；local_factory_energy_consumption（Modifier）；energy_scale_per_trade_factory_export_factor（Modifier）；local_factory_energy_consumption_per_infrastructure（Modifier）；ic_ratio（Trigger）；fuel_ratio（Trigger）

---

## estimated_intel_max_armor

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Compares estimated max armor based on intel. Example: estimated_intel_max_armor = { tag = ITA value > 1 }

Source: Triggers Documentation

**相关条目**: estimated_intel_max_piercing（Trigger）；armor（Trigger）；armor_factor（Modifier）；army_armor_speed_factor（Modifier）；army_armor_attack_factor（Modifier）；army_armor_defence_factor（Modifier）；license_armor_purchase_cost（Modifier）；total_equipment_produced_armor（Dynamic Variable）

---

## estimated_intel_max_piercing

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Compares estimated max armor based on intel. Example: estimated_intel_max_piercing = { tag = ITA value > 1 }

Source: Triggers Documentation

**相关条目**: estimated_intel_max_armor（Trigger）；intel_level_over（Trigger）；compare_intel_with（Trigger）；num_fake_intel_divisions（Trigger）；add_intel（Effect）；air_intel（Dynamic Variable）；army_intel（Dynamic Variable）；navy_intel（Dynamic Variable）

---

## exists

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Check if the current country exist. The country of the scope you are in. Example: DEN = { exists = yes }

Source: Triggers Documentation

**相关条目**: scope_exists（Trigger）；country_exists（Trigger）

---

## faction_goal_fulfillment

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks fulfillment of a faction goal for the current country's faction

### Examples

```pdx
TAG = {
	faction_goal_fulfillment = {
		goal = goal_id
		value > X # supports > and <, can accept variables, can be repeated multiple times
	}
}
```

Source: Triggers Documentation

**相关条目**: faction_manifest_fulfillment（Trigger）；has_faction_goal（Trigger）；has_completed_faction_goal（Trigger）；add_faction_goal（Effect）；remove_faction_goal（Effect）；add_faction_goal_slot（Effect）；has_annex_war_goal（Trigger）

---

## faction_influence_rank

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks influence rank in the faction of the current country

### Examples

```pdx
TAG = {
	faction_influence_rank < 5
}
```

Source: Triggers Documentation

**相关条目**: faction_influence_rank（Dynamic Variable）；faction_influence_ratio（Trigger）；faction_influence_score（Trigger）；add_faction_influence_ratio（Effect）；add_faction_influence_score（Effect）；faction_influence_war_score_factor（Modifier）

---

## faction_influence_ratio

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks influence ratio of current country in the faction

### Examples

```pdx
TAG = {
	faction_influence_ratio > 0.1
}
```

Source: Triggers Documentation

**相关条目**: faction_influence_ratio（Dynamic Variable）；add_faction_influence_ratio（Effect）；faction_influence_rank（Trigger）；faction_influence_score（Trigger）；add_faction_influence_score（Effect）；faction_influence_war_score_factor（Modifier）

---

## faction_influence_score

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks influence value of current country in the faction

### Examples

```pdx
TAG = {
	faction_influence_score > 100
}
```

Source: Triggers Documentation

**相关条目**: faction_influence_score（Dynamic Variable）；add_faction_influence_score（Effect）；faction_influence_war_score_factor（Modifier）；faction_influence_rank（Trigger）；faction_influence_ratio（Trigger）；add_faction_influence_ratio（Effect）

---

## faction_manifest_fulfillment

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks manifest fulfillment value of current country's faction manifest

### Examples

```pdx
TAG = {
	faction_manifest_fulfillment > VALUE
}
```

Source: Triggers Documentation

**相关条目**: faction_manifest_fulfillment（Dynamic Variable）；faction_goal_fulfillment（Trigger）；set_faction_manifest（Effect）；is_in_faction（Trigger）；has_faction_goal（Trigger）；is_faction_leader（Trigger）；is_in_faction_with（Trigger）；num_faction_members（Trigger）

---

## faction_power_projection

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks power value of current country's faction projection

### Examples

```pdx
TAG = {
	faction_power_projection > VALUE
}
```

Source: Triggers Documentation

**相关条目**: faction_power_projection（Dynamic Variable）；add_faction_power_projection（Effect）；air_power_projection_factor（Modifier）；command_power（Trigger）；has_power_balance（Trigger）；command_power_daily（Trigger）；has_political_power（Trigger）；power_balance_value（Trigger）

---

## faction_upgrade_level

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks the active faction member upgrade against the specified upgrade. works with >, <, =

### Examples

```pdx
TAG = {
	faction_upgrade_level > upgrade_token
}
```

Source: Triggers Documentation

**相关条目**: set_faction_upgrade（Effect）；set_faction_member_upgrade_min（Effect）；agency_upgrade_number（Trigger）；has_done_agency_upgrade（Trigger）；agency_upgrade_time（Modifier）；equipment_upgrade_xp_cost（Modifier）；upgrade_intelligence_agency（Effect）

---

## fastest_unit

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check if fastest unit of combatant is over this limit

```pdx
fastest_unit > 12
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_unit_type（Trigger）；unit_strength（Trigger）；is_unit_leader（Trigger）；all_unit_leader（Trigger）；any_unit_leader（Trigger）；has_unit_leader（Trigger）；unit_organization（Trigger）；has_unit_leader_flag（Trigger）

---

## fighting_army_strength_ratio

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Compares the total army fighting strength between the scope country and the one set with 'tag'

Example 1:

```pdx
fighting_army_strength_ratio = {
	tag = TAG
	ratio > 0.7 # can be '<','>' or '='
}
```

Example 2:

```pdx
fighting_army_strength_ratio = {
	tag = TAG
	ratio > VARIABLE # can be '<','>' or '='
}
```

Source: Triggers Documentation

**相关条目**: strength_ratio（Trigger）；naval_strength_ratio（Trigger）；enemies_strength_ratio（Trigger）；alliance_strength_ratio（Trigger）；enemies_naval_strength_ratio（Trigger）；alliance_naval_strength_ratio（Trigger）

---

## find_highest_in_array

> 路径: Triggers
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

Source: Triggers Documentation

**相关条目**: find_highest_in_array（Effect）；find_lowest_in_array（Trigger）；get_highest_scored_country_temp（Trigger）；highest_party_ideology（Dynamic Variable）；highest_party_popularity（Dynamic Variable）；get_highest_scored_country（Effect）

---

## find_lowest_in_array

> 路径: Triggers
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

Source: Triggers Documentation

**相关条目**: find_lowest_in_array（Effect）；find_highest_in_array（Trigger）；is_in_array（Trigger）；clear_temp_array（Trigger）；add_to_temp_array（Trigger）；resize_temp_array（Trigger）；remove_from_temp_array（Trigger）

---

## focus_progress

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks focus progress example:

```pdx
focus_progress = { focus = id progress > 0.5 }
```

Source: Triggers Documentation

**相关条目**: surrender_progress（Trigger）；decryption_progress（Trigger）；compare_autonomy_progress_ratio（Trigger）；add_breakthrough_progress（Effect）；add_project_progress_ratio（Effect）

---

## foreign_manpower

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check the amount of foreign garrison manpower we have

```pdx
foreign_manpower > 10000
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: foreign_manpower（Dynamic Variable）；foreign_subversive_activites（Modifier）；has_manpower（Trigger）；has_army_manpower（Trigger）；army_manpower_in_state（Trigger）；garrison_manpower_need（Trigger）；has_manpower_to_become_leader（Trigger）；manpower_per_military_factory（Trigger）

---

## free_building_slots

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: none

checks building for available construction levels

```pdx
free_building_slots = {
	building = building_type
	size > 5
	include_locked = yes # Optional - only to be used for buildings using Shared Slots.
	province = 42 #will check province buildings if specified
}
```

Source: Triggers Documentation

**相关条目**: num_free_operative_slots（Trigger）；local_building_slots（Modifier）；global_building_slots（Modifier）；local_building_slots_factor（Modifier）；global_building_slots_factor（Modifier）；add_extra_state_shared_building_slots（Effect）；free_operative（Effect）

---

## frontage_full

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check if sides front is full or can get more reinforcements

```pdx
frontage_full = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_full_control_of_state（Trigger）

---

## fuel_ratio

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Compares the fuel ratio to a variable.

Example: fuel_ratio > 0.5

Source: Triggers Documentation

**相关条目**: fuel_ratio（Dynamic Variable）；set_fuel_ratio（Effect）；has_fuel（Trigger）；ic_ratio（Trigger）；energy_ratio（Trigger）；strength_ratio（Trigger）；stockpile_ratio（Trigger）；has_cavalry_ratio（Trigger）

---

## game_rules_allow_achievements

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Returns true if all of the active game rule options allow achievements.

```pdx
game_rules_allow_achievements = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: set_division_force_allow_recruiting（Effect）；has_game_rule（Trigger）；game scope（Collection Input）；game all_states（Collection Input）；game all_countries（Collection Input）；game all_possible_countries（Collection Input）

---

## garrison_manpower_need

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check the amount of manpower needed by garrisons

```pdx
garrison_manpower_need > 10000
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: garrison_manpower_need（Dynamic Variable）；set_garrison_strength（Effect）；required_garrison_factor（Modifier）；resistance_damage_to_garrison（Modifier）；resistance_garrison_penetration_chance（Modifier）；resistance_damage_to_garrison_on_our_occupied_states（Modifier）；has_manpower（Trigger）；foreign_manpower（Trigger）

---

## get_highest_scored_country_temp

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

calculates the highest scored country that is defined in a country scorer and sets it to a variable. Example:

```pdx
get_highest_scored_country_temp = {
	scorer = scorer_id
	var = var_name # variable name that the result will be stored. default is highest_scored_country
}
```

Source: Triggers Documentation

**相关条目**: get_highest_scored_country_temp（Effect）；get_highest_scored_country（Effect）；get_sorted_scored_countries_temp（Trigger）；find_highest_in_array（Trigger）；get_sorted_scored_countries（Effect）；highest_party_ideology（Dynamic Variable）

---

## get_sorted_scored_countries_temp

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

calculates & sorts all countries in a country scorer and stores them and their scores in temp arrays. Example:

```pdx
get_sorted_scored_countries_temp = {
	scorer = scorer_id # id that is used in country scorer  array = array_name # a name to store sorted countries as a temp array (default to sorted_country_list)
	scores = array_name # corresponding score temp array for countries stored in array (default to country_list_scores)
}
```

Source: Triggers Documentation

**相关条目**: get_sorted_scored_countries_temp（Effect）；get_sorted_scored_countries（Effect）；get_highest_scored_country_temp（Trigger）；all_subject_countries（Trigger）；get_highest_scored_country（Effect）；countries（Dynamic Variable）；core_countries（Dynamic Variable）

---

## get_supply_vehicles_temp

> 路径: Triggers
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

Source: Triggers Documentation

**相关条目**: get_supply_vehicles_temp（Effect）；get_supply_vehicles（Effect）；num_of_supply_nodes（Trigger）；clear_temp_array（Trigger）；add_to_temp_array（Trigger）；resize_temp_array（Trigger）；set_temp_variable（Trigger）；clamp_temp_variable（Trigger）

---

## gives_military_access_to

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if country gives military access to specified country

```pdx
gives_military_access_to = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_military_access_to（Trigger）；give_military_access（Effect）；has_market_access_with（Trigger）；give_market_access（Effect）；num_of_military_factories（Trigger）；has_faction_military_unlocked（Trigger）；manpower_per_military_factory（Trigger）；is_military_industrial_organization（Trigger）

---

## hardness

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check lowest/highest hardness level on combatant

```pdx
hardness > 0.5
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

---

## has_ability

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: any

does unit leader have the abilityCheck if a unit leader has the ability.

Example:

```pdx
has_ability = force_attack
```

Source: Triggers Documentation

---

## has_active_mission

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if country has an active mission with specified ID. has_active_mission = my_test_mission

```pdx
has_active_mission = my_mission
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_active_rule（Trigger）；is_active_scientist（Trigger）；all_active_scientist（Trigger）；any_active_scientist（Trigger）；has_active_resistance（Trigger）；has_mio_policy_active（Trigger）；is_power_balance_side_active（Trigger）；is_cryptology_department_active（Trigger）

---

## has_active_resistance

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: any

returns true if state has an active resistance (above zero)

```pdx
has_active_resistance = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_active_rule（Trigger）；has_active_mission（Trigger）；is_active_scientist（Trigger）；all_active_scientist（Trigger）；any_active_scientist（Trigger）；has_mio_policy_active（Trigger）；is_power_balance_side_active（Trigger）；is_cryptology_department_active（Trigger）

---

## has_active_rule

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks if the country's faction has a specific active rule

### Examples

```pdx
TAG = {
	has_active_rule = rule_key
}
```

Source: Triggers Documentation

**相关条目**: has_rule（Trigger）；has_game_rule（Trigger）；has_active_mission（Trigger）；is_active_scientist（Trigger）；all_active_scientist（Trigger）；any_active_scientist（Trigger）；has_active_resistance（Trigger）；has_mio_policy_active（Trigger）

---

## has_added_tension_amount

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Compare if the country has added above or below the specified ammount of tension

```pdx
has_added_tension_amount > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_added_tension_amount（Dynamic Variable）；guarantee_tension（Modifier）；lend_lease_tension（Modifier）；join_faction_tension（Modifier）；request_lease_tension（Modifier）；send_volunteers_tension（Modifier）；generate_wargoal_tension（Modifier）；enemy_declare_war_tension（Modifier）

---

## has_advisor_role

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
has_advisor_role = 'character_slot_name'
```

Checks if the character in scope has an advisor role for the given slot

Source: Triggers Documentation

**相关条目**: add_advisor_role（Effect）；remove_advisor_role（Effect）；set_can_be_fired_in_advisor_role（Effect）；ai_has_role_division（Trigger）；ai_has_role_template（Trigger）；is_advisor（Trigger）；is_hired_as_advisor（Trigger）；advisor_can_be_fired（Trigger）

---

## has_air_experience

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Compares current country's air experience with right side value.

has_air_experience < <value>

```pdx
has_air_experience > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: air_experience（Effect）；experience_gain_air（Modifier）；experience_gain_air_factor（Modifier）；has_army_experience（Trigger）；has_navy_experience（Trigger）；army_experience（Effect）

---

## has_air_ledger

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
has_air_ledger = yes/no
```

Checks if the current character has an air ledger

Source: Triggers Documentation

**相关条目**: has_army_ledger（Trigger）；has_navy_ledger（Trigger）；is_air_chief（Trigger）；has_air_experience（Trigger）；is_fighting_air_units（Trigger）；has_deployed_air_force_size（Trigger）；air_chief（Dynamic Variable）；air_intel（Dynamic Variable）

---

## has_allowed_idea_with_traits

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if country has allowed ideas with specific traits more than limit. Example:

```pdx
has_available_idea_with_traits = {
	idea = head_of_intelligence # trait names. can be a list of traits in { }
	limit = 1
	characters = yes/no - only runs this trigger on characters
	ignore = generic_head_of_intelligence # if specified, these ideas will be ignored. can be a list of ideas in { }
}
```

Source: Triggers Documentation

**相关条目**: has_available_idea_with_traits（Trigger）；has_idea_with_trait（Trigger）；has_idea（Trigger）；has_mio_number_of_completed_traits（Trigger）；idea_desc（Localization Formatter）；idea_name（Localization Formatter）；add_timed_idea（Effect）；modify_timed_idea（Effect）

---

## has_annex_war_goal

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks a country has annex war goal on another country

```pdx
has_annex_war_goal = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: justify_war_goal_time（Modifier）；enemy_justify_war_goal_time（Modifier）；justify_war_goal_when_in_major_war_time（Modifier）；annex_country（Effect）；annex_cost_factor（Modifier）；annex_subject_cost_factor（Modifier）；has_faction_goal（Trigger）；has_completed_goal（Trigger）

---

## has_any_captured_general

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if any of the generals of the scoped country is captured by another country

### Examples

```pdx
FRA = {
	has_any_captured_general = yes
}
```

Source: Triggers Documentation

**相关条目**: is_general_captured（Trigger）；has_any_general_captured_by（Trigger）；promote_officer_to_general（Effect）；can_be_captured（Trigger）；is_operative_captured（Trigger）；has_captured_operative（Trigger）；release_captured_generals_from（Effect）

---

## has_any_custom_difficulty_setting

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Returns true if the game has any custom difficulty on

```pdx
has_any_custom_difficulty_setting = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_custom_difficulty_setting（Trigger）；has_country_custom_difficulty_setting（Trigger）；difficulty（Trigger）；custom_trigger_tooltip（Trigger）；custom_override_tooltip（Trigger）；has_completed_custom_achievement（Trigger）；custom_effect_tooltip（Effect）

---

## has_any_general_captured_by

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if the scoped country has any unit leader captured by the target country

### Examples

```pdx
FRA = {
	has_any_general_captured_by = GER # This will be true if any of France's generals are captured by Germany
}
```

Source: Triggers Documentation

**相关条目**: is_general_captured（Trigger）；has_any_captured_general（Trigger）；promote_officer_to_general（Effect）；can_be_captured（Trigger）；is_operative_captured（Trigger）；has_captured_operative（Trigger）；release_captured_generals_from（Effect）

---

## has_any_grand_doctrine

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if any grand doctrine is currently assigned to the given folder

### Examples

```pdx
TAG = {
	has_any_grand_doctrine = land
}
```

Source: Triggers Documentation

**相关条目**: set_grand_doctrine（Effect）；has_doctrine（Trigger）；land_doctrine_level（Trigger）；set_sub_doctrine（Effect）；air_doctrine_cost_factor（Modifier）；land_doctrine_cost_factor（Modifier）；naval_doctrine_cost_factor（Modifier）

---

## has_any_license

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Country has any active licenses

Example:

```pdx
has_any_license = yes
```

Source: Triggers Documentation

**相关条目**: has_license（Trigger）；ai_license_acceptance（Modifier）；license_purchase_cost（Modifier）；license_production_speed（Modifier）；create_production_license（Effect）；license_air_purchase_cost（Modifier）；license_armor_purchase_cost（Modifier）；license_naval_purchase_cost（Modifier）

---

## has_any_power_balance

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks if country has any active power balance

Example:

```pdx
has_any_power_balance = yes/no
```

Source: Triggers Documentation

**相关条目**: has_power_balance（Trigger）；power_balance_value（Trigger）；is_power_balance_in_range（Trigger）；has_power_balance_modifier（Trigger）；power_balance_daily_change（Trigger）；power_balance_weekly_change（Trigger）；is_power_balance_side_active（Trigger）；set_power_balance（Effect）

---

## has_army_experience

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Compares current country's army experience with right side value.

has_army_experience < <value>

```pdx
has_army_experience > 10
has_army_experience > var:number
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: army_experience（Effect）；experience_gain_army（Modifier）；experience_gain_army_unit（Modifier）；experience_gain_army_factor（Modifier）；army_experience_from_volunteers（Modifier）；experience_gain_army_unit_factor（Modifier）；has_air_experience（Trigger）

---

## has_army_ledger

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
has_army_ledger = yes/no
```

Checks if the current character has an army ledger

Source: Triggers Documentation

**相关条目**: has_air_ledger（Trigger）；has_navy_ledger（Trigger）；has_army_size（Trigger）；is_army_chief（Trigger）；is_army_leader（Trigger）；all_army_leader（Trigger）；any_army_leader（Trigger）；is_leading_army（Trigger）

---

## has_army_manpower

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks for amount of manpower of selected type, additionally of a specified type

```pdx
has_army_manpower = {
    size > 1000
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: army_manpower_in_state（Trigger）；deployed_army_manpower_k（Dynamic Variable）；has_manpower（Trigger）；foreign_manpower（Trigger）；garrison_manpower_need（Trigger）；has_manpower_to_become_leader（Trigger）；manpower_per_military_factory（Trigger）；has_manpower_for_recruit_change_to（Trigger）

---

## has_army_size

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks for amount of divisions, additionally of a specified type

```pdx
has_army_size = {
    size > 10
    type = armor
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: max_army_group_size（Modifier）；max_commander_army_size（Modifier）；has_mio_size（Trigger）；has_navy_size（Trigger）；collection_size（Trigger）；has_deployed_air_force_size（Trigger）；size（Dynamic Variable）；add_mio_size（Effect）

---

## has_artillery_ratio

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

Check that ratio of atrillery battalions in the composition of a side of combating troops are over a certain level.

For example:

has_artillery_ratio > 0.1

```pdx
has_artillery_ratio > 0.1
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_artillery（Dynamic Variable）；army_artillery_attack_factor（Modifier）；army_artillery_defence_factor（Modifier）；license_artillery_eq_cost_factor（Modifier）；total_equipment_produced_artillery（Dynamic Variable）；license_artillery_eq_production_speed_factor（Modifier）；license_artillery_eq_tech_difference_speed_factor（Modifier）；modifier_army_sub_unit_category_rocket_artillery_attack_factor（Modifier）

---

## has_attache

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Has attaché from any other country

```pdx
has_attache = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_attache_from（Trigger）；recall_attache（Effect）

---

## has_attache_from

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Has attaché from specified country

```pdx
has_attache_from = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_attache（Trigger）；recall_attache（Effect）；is_exiled_leader_from（Trigger）；is_promoted_from_unit（Trigger）；remove_from_temp_array（Trigger）；has_volunteers_amount_from（Trigger）；subtract_from_temp_variable（Trigger）；change_tag_from（Effect）

---

## has_autonomy_state

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if country currently has an autonomy state, example:

```pdx
has_autonomy_state = puppet
```

Source: Triggers Documentation

**相关条目**: compare_autonomy_state（Trigger）；compare_autonomy_progress_ratio（Trigger）；set_autonomy（Effect）；autonomy_gain（Modifier）；autonomy_ratio（Dynamic Variable）；release_autonomy（Effect）；add_autonomy_ratio（Effect）；add_autonomy_score（Effect）

---

## has_available_idea_with_traits

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if country has available ideas with specific traits more than limit. Example:

```pdx
has_available_idea_with_traits = {
	idea = head_of_intelligence # trait names. can be a list of traits in { }
	limit = 1
	characters = yes/no - only runs this trigger on characters
	ignore = generic_head_of_intelligence # if specified, these ideas will be ignored. can be a list of ideas in { }
}
```

Source: Triggers Documentation

**相关条目**: has_allowed_idea_with_traits（Trigger）；has_idea_with_trait（Trigger）；has_idea（Trigger）；has_mio_number_of_completed_traits（Trigger）；idea_desc（Localization Formatter）；idea_name（Localization Formatter）；add_timed_idea（Effect）；modify_timed_idea（Effect）

---

## has_bombing_war_support

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check value of bombing malus to war support 0-1: Example has_bombing_war_support < 0.1

Source: Triggers Documentation

**相关条目**: has_bombing_war_support（Dynamic Variable）；weekly_bombing_war_support（Modifier）；has_war_support（Trigger）；has_convoys_war_support（Trigger）；has_casualties_war_support（Trigger）；add_war_support（Effect）；set_war_support（Effect）

---

## has_border_war

> 路径: Triggers
> **支持作用域**: StateCountry
> **支持目标**: any

Checks if a there is any border wars for country/state

```pdx
has_border_war = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_border_war（Trigger）；has_border_war_with（Trigger）；has_border_war_between（Trigger）；set_border_war（Effect）；start_border_war（Effect）；cancel_border_war（Effect）；finalize_border_war（Effect）；set_border_war_data（Effect）

---

## has_border_war_between

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Checks if a there is a border war between two states

```pdx
has_border_war_between = {
    attacker = 1
    defender = 2
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_border_war（Trigger）；has_border_war（Trigger）；has_border_war_with（Trigger）；set_border_war（Effect）；start_border_war（Effect）；cancel_border_war（Effect）；finalize_border_war（Effect）；set_border_war_data（Effect）

---

## has_border_war_with

> 路径: Triggers
> **支持作用域**: StateCountry
> **支持目标**: any

Checks if a there is a border against a state/country

```pdx
has_border_war_with = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_border_war（Trigger）；has_border_war（Trigger）；has_border_war_between（Trigger）；set_border_war（Effect）；start_border_war（Effect）；cancel_border_war（Effect）；finalize_border_war（Effect）；set_border_war_data（Effect）

---

## has_breakthrough_points

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if the country in scope has enough breakthroughs within a given specialization.

```pdx
specialization = <specialization_token>
```

```pdx
value = <point>
```

ex:

```pdx
GER = {
	has_breakthrough_points = {
		specialization = specialization_nuclear
		value = 1
	}
}
```

Source: Triggers Documentation

**相关条目**: add_breakthrough_points（Effect）；career_profile_check_points（Trigger）；num_of_career_profile_points（Trigger）；add_victory_points（Effect）；set_victory_points（Effect）；number_of_unused_trait_points（Dynamic Variable）；breakthrough_factor（Modifier）

---

## has_built

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks country has built a set number (at least) of a certain type of building since taking goal

```pdx
has_built = {
	type = building_type
	value = 42
}
```

Source: Triggers Documentation

---

## has_capitulated

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks if the country has capitulated

```pdx
has_capitulated = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: days_since_capitulated（Trigger）

---

## has_captured_operative

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if a country has a captured an operative ( supports scoped variables )

```pdx
has_captured_operative = GER/yes/no
```

Source: Triggers Documentation

**相关条目**: is_operative_captured（Trigger）；can_be_captured（Trigger）；is_general_captured（Trigger）；has_any_captured_general（Trigger）；has_any_general_captured_by（Trigger）；release_captured_generals_from（Effect）；is_operative（Trigger）；num_operative_slots（Trigger）

---

## has_carrier_airwings_in_own_combat

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

Check if carrier has airplanes that are part of the current combat

```pdx
has_carrier_airwings_in_own_combat = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_carrier_airwings_on_mission（Trigger）；carrier_traffic（Modifier）；carrier_night_traffic（Modifier）；carrier_sortie_hours_delay（Modifier）；navy_carrier_air_attack_factor（Modifier）；navy_carrier_air_agility_factor（Modifier）；total_equipment_produced_carrier（Dynamic Variable）；carrier_capacity_penalty_reduction（Modifier）

---

## has_carrier_airwings_on_mission

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check if side has a career with air wings on a mission

```pdx
has_carrier_airwings_on_mission = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_carrier_airwings_in_own_combat（Trigger）；has_active_mission（Trigger）；operative_leader_mission（Trigger）；carrier_traffic（Modifier）；carrier_night_traffic（Modifier）；carrier_sortie_hours_delay（Modifier）；navy_carrier_air_attack_factor（Modifier）；navy_carrier_air_agility_factor（Modifier）

---

## has_casualties_war_support

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check value of casualties malus to war support 0-1: Example has_casualties_war_support < 0.1

Source: Triggers Documentation

**相关条目**: has_casualties_war_support（Dynamic Variable）；weekly_casualties_war_support（Modifier）；has_war_support（Trigger）；has_bombing_war_support（Trigger）；has_convoys_war_support（Trigger）；add_war_support（Effect）；set_war_support（Effect）

---

## has_cavalry_ratio

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

Check that ratio of cavalry battalions in the composition of a side of combating troops are over a certain level.

For example:

has_cavalry_ratio > 0.5

Source: Triggers Documentation

**相关条目**: num_cavalry（Dynamic Variable）；cavalry_attack_factor（Modifier）；cavalry_defence_factor（Modifier）；modifier_army_sub_unit_cavalry_speed_factor（Modifier）；modifier_army_sub_unit_cavalry_attack_factor（Modifier）；modifier_army_sub_unit_cavalry_defence_factor（Modifier）；ic_ratio（Trigger）；fuel_ratio（Trigger）

---

## has_character

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Returns true if scoped country has character.

Example:

```pdx
has_character = GER_erwin_rommel
```

Source: Triggers Documentation

**相关条目**: is_character（Trigger）；all_character（Trigger）；any_character（Trigger）；is_character_slot（Trigger）；has_character_flag（Trigger）；Character（Localization Object）；character_name（Localization Formatter）；every_character（Effect）

---

## has_character_flag

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: any

has a character flag been setCheck flag val date set and days since set.

Example:

```pdx
has_unit_leader_flag = test_flag
```

```pdx
has_character_flag = {
	flag = <name> (mandatory)
	value < <int> (optional)
	date > <date> (optional)
	days > <int> (optional)
}
```

Source: Triggers Documentation

**相关条目**: clr_character_flag（Effect）；set_character_flag（Effect）；modify_character_flag（Effect）；is_character（Trigger）；all_character（Trigger）；any_character（Trigger）；has_character（Trigger）；is_character_slot（Trigger）

---

## has_civil_war

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if participant in civil war as revolter or target

```pdx
has_civil_war = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: start_civil_war（Effect）；add_civil_war_target（Effect）；remove_civil_war_target（Effect）；civil_war_involvement_tension（Modifier）；has_war（Trigger）；has_war_with（Trigger）；any_war_score（Trigger）；is_border_war（Trigger）

---

## has_collaboration

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks the collaboration in a target country with our currently scoped country. Example:

```pdx
has_collaboration = {
	target = GER
	value > 0.5
}
```

```pdx
#or has_collaboration@GER as variable
```

Source: Triggers Documentation

**相关条目**: has_collaboration（Dynamic Variable）；add_collaboration（Effect）；set_collaboration（Effect）

---

## has_combat_modifier

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check if combatant has modifier

```pdx
has_combat_modifier = river_crossing
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: less_combat_width_than_opponent（Trigger）；has_carrier_airwings_in_own_combat（Trigger）；avg_combat_status（Dynamic Variable）；combat_entrenchment（Modifier）；combat_width_factor（Modifier）；num_units_in_combat（Dynamic Variable）；intel_from_combat_factor（Modifier）；avg_defensive_combat_status（Dynamic Variable）

---

## has_completed_custom_achievement

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Return true if the input achievement is found in currently loaded mods, and if this achievement has been completed (either in current game or in a previous one)

Example:

```pdx
has_completed_custom_achievement = {
	mod = my_mod_unique_id # set in common/achievements files
	achievement = my_achievement_token
}
```

Source: Triggers Documentation

**相关条目**: has_completed_goal（Trigger）；has_completed_focus（Trigger）；has_completed_track（Trigger）；custom_trigger_tooltip（Trigger）；is_mio_trait_completed（Trigger）；custom_override_tooltip（Trigger）；has_completed_subdoctrine（Trigger）；has_completed_faction_goal（Trigger）

---

## has_completed_faction_goal

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks if the country's faction has successfully completed a goal

### Examples

```pdx
TAG = {
	has_completed_faction_goal = goal_id
}
```

Source: Triggers Documentation

**相关条目**: has_completed_goal（Trigger）；has_faction_goal（Trigger）；faction_goal_fulfillment（Trigger）；add_faction_goal（Effect）；remove_faction_goal（Effect）；add_faction_goal_slot（Effect）；has_completed_focus（Trigger）；has_completed_track（Trigger）

---

## has_completed_focus

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

has country completed focus

```pdx
has_completed_focus = my_focus
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_completed_goal（Trigger）；has_completed_track（Trigger）；is_mio_trait_completed（Trigger）；has_completed_subdoctrine（Trigger）；has_completed_faction_goal（Trigger）；is_special_project_completed（Trigger）；has_completed_custom_achievement（Trigger）；has_mio_number_of_completed_traits（Trigger）

---

## has_completed_goal

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks if the country was a member of a faction when a specific goal was completed.

Persists across faction disband/recreate, unlike has_completed_faction_goal.

### Examples

```pdx
TAG = {
	has_completed_goal = goal_id
}
```

Source: Triggers Documentation

**相关条目**: has_completed_faction_goal（Trigger）；has_completed_focus（Trigger）；has_completed_track（Trigger）；is_mio_trait_completed（Trigger）；has_completed_subdoctrine（Trigger）；is_special_project_completed（Trigger）；has_completed_custom_achievement（Trigger）；has_mio_number_of_completed_traits（Trigger）

---

## has_completed_subdoctrine

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if the current country has ever completed the specified subdoctrine (even if it was later switched out).

### Examples

```pdx
TAG = {
	has_completed_subdoctrine = mobile_infantry
}
```

Source: Triggers Documentation

**相关条目**: has_subdoctrine_in_track（Trigger）；has_completed_goal（Trigger）；has_completed_focus（Trigger）；has_completed_track（Trigger）；is_mio_trait_completed（Trigger）；has_completed_faction_goal（Trigger）；is_special_project_completed（Trigger）；has_completed_custom_achievement（Trigger）

---

## has_completed_track

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if the given subdoctrine track has been completed

### Examples

```pdx
TAG = {
	has_completed_track = infantry
}
```

Source: Triggers Documentation

**相关条目**: has_subdoctrine_in_track（Trigger）；<Doctrine>_track_mastery_gain_factor（Modifier）；has_completed_goal（Trigger）；has_completed_focus（Trigger）；is_mio_trait_completed（Trigger）；has_completed_subdoctrine（Trigger）；has_completed_faction_goal（Trigger）；is_special_project_completed（Trigger）

---

## has_contested_owner

> 路径: Triggers
> **支持作用域**: StateCountry
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if a state has the specified country as a contested owner.

The trigger can be used either from a country or a state scope and accepts the other as parameter.

The trigger is localized with a localization environment containing `Country` and `State`.

### Example

The following example has the same end result and localization.

```pdx
42 = {
	has_contested_owner = GER
}
```

```pdx
GER = {
	has_contested_owner = 42
}
```

Standard scope accessors can also be used:

### Assuming current scope is a state and FROM is a country scope

```pdx
has_contested_owner = FROM
```

Source: Triggers Documentation

**相关条目**: add_contested_owner（Effect）；remove_contested_owner（Effect）；is_owner_neighbor_of（Trigger）；owner（Dynamic Variable）；set_state_owner（Effect）；set_state_owner_to（Effect）

---

## has_convoys_war_support

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check value of convoys sunk malus to war support 0-1: Example has_convoys_war_support < 0.1

Source: Triggers Documentation

**相关条目**: has_convoys_war_support（Dynamic Variable）；weekly_convoys_war_support（Modifier）；has_war_support（Trigger）；has_bombing_war_support（Trigger）；has_casualties_war_support（Trigger）；add_war_support（Effect）；set_war_support（Effect）

---

## has_core_occupation_modifier

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

has an occupation modifier that applies to average resistance/compliance

Example:

```pdx
has_core_occupation_modifier = {
	occupied_country_tag = ITA
	modifier = token
}
```

Source: Triggers Documentation

**相关条目**: has_occupation_modifier（Trigger）；occupation_law（Trigger）；set_occupation_law（Effect）；ai_strategy_occupation_policy（Dynamic Variable）；set_occupation_law_where_available（Effect）；is_core_of（Trigger）；all_core_state（Trigger）；any_core_state（Trigger）

---

## has_cosmetic_tag

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if country has specific cosmetic tag set.

Example:

```pdx
INS = { has_cosmetic_tag = INS1 }
```

Source: Triggers Documentation

**相关条目**: set_cosmetic_tag（Effect）；drop_cosmetic_tag（Effect）；tag（Trigger）；original_tag（Trigger）；occupied_country_tag（Trigger）；all_country_with_original_tag（Trigger）；any_country_with_original_tag（Trigger）；any_country_with_original_tag_of（Trigger）

---

## has_country_custom_difficulty_setting

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Returns true if the game has any custom difficulty on the scope nation

```pdx
has_country_custom_difficulty_setting = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_custom_difficulty_setting（Trigger）；has_any_custom_difficulty_setting（Trigger）；difficulty（Trigger）；custom_trigger_tooltip（Trigger）；custom_override_tooltip（Trigger）；has_completed_custom_achievement（Trigger）；custom_effect_tooltip（Effect）

---

## has_country_flag

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

has country flag been set.Check flag val date set and days since set.

Example:

```pdx
has_country_flag = test_flag
```

```pdx
has_country_flag = {
	flag = <name> (mandatory)
	value < <int> (optional)
	date > <date> (optional)
	days > <int> (optional)
}
```

Source: Triggers Documentation

**相关条目**: clr_country_flag（Effect）；set_country_flag（Effect）；modify_country_flag（Effect）；has_mio_flag（Trigger）；has_state_flag（Trigger）；has_global_flag（Trigger）；has_project_flag（Trigger）；has_character_flag（Trigger）

---

## has_country_leader

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if country has leader with specified ID. Don't localize this. Tooltip only for debug.

```pdx
has_country_leader = {
	ruling_only = yes/no (default = yes)
	character = <string> # recommended criteria
	name = <string> # alternative criteria
	id = <ID> # alternative criteria
}
```

Source: Triggers Documentation

**相关条目**: is_country_leader（Trigger）；can_be_country_leader（Trigger）；has_country_leader_ideology（Trigger）；has_country_leader_with_trait（Trigger）；country_leader（Dynamic Variable）；country_leader_desc（Localization Formatter）；kill_country_leader（Effect）；create_country_leader（Effect）

---

## has_country_leader_ideology

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks the Ideology of the active country leader

```pdx
has_country_leader_ideology = nazism
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: set_country_leader_ideology（Effect）；kill_ideology_leader（Effect）；retire_ideology_leader（Effect）；is_country_leader（Trigger）；has_country_leader（Trigger）；can_be_country_leader（Trigger）；has_country_leader_with_trait（Trigger）；country_leader（Dynamic Variable）

---

## has_country_leader_with_trait

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if current country leader has specified trait.

```pdx
has_country_leader_with_trait = big_fat_idiot
```

Source: Triggers Documentation

**相关条目**: add_country_leader_trait（Effect）；remove_country_leader_trait（Effect）；has_idea_with_trait（Trigger）；remove_ideas_with_trait（Effect）；any_country_with_core（Trigger）；all_country_with_original_tag（Trigger）；any_country_with_original_tag（Trigger）；any_country_with_original_tag_of（Trigger）

---

## has_custom_difficulty_setting

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Returns true if the game has the specified custom difficulty on:

Example:

```pdx
has_custom_difficulty_setting = TheAxisIndustry
```

Source: Triggers Documentation

**相关条目**: has_any_custom_difficulty_setting（Trigger）；has_country_custom_difficulty_setting（Trigger）；difficulty（Trigger）；custom_trigger_tooltip（Trigger）；custom_override_tooltip（Trigger）；has_completed_custom_achievement（Trigger）；custom_effect_tooltip（Effect）

---

## has_damaged_buildings

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check for damaged buildings of nation

```pdx
has_damaged_buildings = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: non_damaged_building_level（Trigger）；damaged_building_level（Dynamic Variable）；production_speed_buildings_factor（Modifier）；state_production_speed_buildings_factor（Modifier）；production_speed_buildings_powered_factor（Modifier）

---

## has_decision

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if country has active selected decision

```pdx
has_decision = my_decision
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: remove_decision（Effect）；activate_decision（Effect）；days_decision_timeout（Dynamic Variable）；unlock_decision_tooltip（Effect）；remove_targeted_decision（Effect）；activate_targeted_decision（Effect）；remove_decision_on_cooldown（Effect）；unlock_decision_category_tooltip（Effect）

---

## has_defensive_war

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

is country at defensive war

```pdx
has_defensive_war = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_defensive_war_with（Trigger）；defensive_war_stability_factor（Modifier）；avg_defensive_combat_status（Dynamic Variable）；num_units_defensive_combats（Dynamic Variable）；num_units_defensive_combats_on（Dynamic Variable）；has_war（Trigger）；has_war_with（Trigger）；any_war_score（Trigger）

---

## has_defensive_war_with

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

One country has defensive war against other country.

```pdx
has_defensive_war_with = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_defensive_war（Trigger）；defensive_war_stability_factor（Modifier）；has_war_with（Trigger）；war_length_with（Trigger）；has_war_with_major（Trigger）；has_border_war_with（Trigger）；has_war_together_with（Trigger）；has_offensive_war_with（Trigger）

---

## has_deployed_air_force_size

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks for amount of aircrafts, additionally of a specified type

```pdx
has_deployed_air_force_size = {
    size > 10
    type = cas
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_deployed_planes（Dynamic Variable）；deployed_army_manpower_k（Dynamic Variable）；deployed_navy_manpower_k（Dynamic Variable）；deployed_total_manpower_k（Dynamic Variable）；deployed_airforce_manpower_k（Dynamic Variable）；num_deployed_planes_with_type（Dynamic Variable）；has_mio_size（Trigger）；has_army_size（Trigger）

---

## has_design_based_on

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if country has a buildable non-obsolete design based on an archetype

```pdx
has_design_based_on = light_tank_chassis
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: add_design_template_bonus（Effect）；<Equipment>_design_cost_factor（Modifier）；unit_<Unit>_design_cost_factor（Modifier）；add_mio_design_team_assign_cost（Effect）；add_mio_design_team_change_cost（Effect）；set_mio_design_team_assign_cost（Effect）；set_mio_design_team_change_cost（Effect）；module_<EquipmentModule>_design_cost_factor（Modifier）

---

## has_dlc

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Checks if player has a DLC.

Example: has_dlc = "name of the dlc"

Source: Triggers Documentation

---

## has_doctrine

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if the given grand doctrine or subdoctrine is currently active for the country.

### Examples

```pdx
TAG = {
	has_doctrine = mobile_warfare # Grand doctrine
}
```

```pdx
TAG = {
	has_doctrine = mobile_infantry # Subdoctrine
}
```

Source: Triggers Documentation

**相关条目**: land_doctrine_level（Trigger）；has_any_grand_doctrine（Trigger）；set_sub_doctrine（Effect）；set_grand_doctrine（Effect）；air_doctrine_cost_factor（Modifier）；land_doctrine_cost_factor（Modifier）；naval_doctrine_cost_factor（Modifier）

---

## has_done_agency_upgrade

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

has country done this intelligence agency upgrade (to its highest level)

```pdx
has_done_agency_upgrade = upgrade_army_department
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: agency_upgrade_number（Trigger）；agency_upgrade_time（Modifier）；upgrade_intelligence_agency（Effect）；faction_upgrade_level（Trigger）；has_intelligence_agency（Trigger）；set_faction_upgrade（Effect）；equipment_upgrade_xp_cost（Modifier）

---

## has_dynamic_modifier

> 路径: Triggers
> **支持作用域**: StateCountryCharacter
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if scope has a dynamic modifier.

### Example 1

```pdx
has_dynamic_modifier = dynamic_modifier_name
```

### Example 2

```pdx
has_dynamic_modifier = {
	modifier = dynamic_modifier_name
	scope = GER #optional, if the original modifier has been targeted
}
```

Source: Triggers Documentation

**相关条目**: add_dynamic_modifier（Effect）；remove_dynamic_modifier（Effect）；force_update_dynamic_modifier（Effect）；is_dynamic_country（Trigger）；create_dynamic_country（Effect）；reserve_dynamic_country（Effect）；has_combat_modifier（Trigger）；has_opinion_modifier（Trigger）

---

## has_elections

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks the country's politics on allowing elections. has_elections = yes

```pdx
has_elections = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

---

## has_enemy_naval_control

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if any enemy has enough naval dominance to assert control in certain strategic region.

### Examples

```pdx
TAG = {
	has_enemy_naval_control = REGION_ID
}
```

Source: Triggers Documentation

**相关条目**: has_naval_control（Trigger）；naval_enemy_retreat_chance（Modifier）；naval_enemy_positioning_in_initial_attack（Modifier）；naval_torpedo_enemy_critical_chance_factor（Modifier）；naval_enemy_fleet_size_ratio_penalty_factor（Modifier）；has_full_control_of_state（Trigger）；control_trade_mission_factor（Modifier）；all_enemy_country（Trigger）

---

## has_enough_influence_for_leadership

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks if the current country has enough political influence to become faction leader

### Examples

```pdx
TAG = {
	has_enough_influence_for_leadership = yes
}
```

Source: Triggers Documentation

**相关条目**: faction_influence_rank（Trigger）；faction_influence_ratio（Trigger）；faction_influence_score（Trigger）；pc_is_state_outside_influence_for_winner（Trigger）；ai_strategy_influence（Dynamic Variable）

---

## has_equipment

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks for amount of equipment stored

```pdx
has_equipment = {
    infantry_equipment_1 > 10
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_mio_equipment_type（Trigger）；contract_contains_equipment（Trigger）；num_equipment（Dynamic Variable）；send_equipment（Effect）；equipment_capture（Modifier）；add_equipment_bonus（Effect）；num_target_equipment（Dynamic Variable）

---

## has_event_target

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

checks if current scope or global scope has the specified event target saved

```pdx
has_event_target = my_var
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: save_event_target_as（Effect）；clear_global_event_target（Effect）；save_global_event_target_as（Effect）；news_event（Effect）；state_event（Effect）；country_event（Effect）；unit_leader_event（Effect）；event_option_tooltip（Effect）

---

## has_facility_specialization

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if the country in scope has a facility with specialization.

ex:

```pdx
SOV = {
	has_facility_specialization = specialization_nuclear
}
```

Source: Triggers Documentation

**相关条目**: has_scientist_specialization（Trigger）；facility_state（Dynamic Variable）；facility_province_id（Dynamic Variable）；production_speed_facility_factor（Modifier）；state_production_speed_facility_factor（Modifier）；special_project_facility_supply_consumption_factor（Modifier）

---

## has_faction_goal

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks if the country's faction has an active or completed goal

### Examples

```pdx
TAG = {
	has_faction_goal = goal_id
}
```

Source: Triggers Documentation

**相关条目**: faction_goal_fulfillment（Trigger）；has_completed_faction_goal（Trigger）；add_faction_goal（Effect）；remove_faction_goal（Effect）；add_faction_goal_slot（Effect）；has_annex_war_goal（Trigger）；has_completed_goal（Trigger）；justify_war_goal_time（Modifier）

---

## has_faction_military_unlocked

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Whether the faction has unlocked the military operations

### Examples

```pdx
TAG = {
	has_faction_military_unlocked = yes
}
```

Source: Triggers Documentation

**相关条目**: set_faction_military_unlocked（Effect）；has_faction_research_unlocked（Trigger）；set_faction_research_unlocked（Effect）；number_of_unlocked_traits（Dynamic Variable）；has_military_access_to（Trigger）；gives_military_access_to（Trigger）；num_of_military_factories（Trigger）；manpower_per_military_factory（Trigger）

---

## has_faction_research_unlocked

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Whether the faction has unlocked the research

### Examples

```pdx
TAG = {
	has_faction_research_unlocked = yes
}
```

Source: Triggers Documentation

**相关条目**: set_faction_research_unlocked（Effect）；has_faction_military_unlocked（Trigger）；set_faction_military_unlocked（Effect）；number_of_unlocked_traits（Dynamic Variable）；can_research（Trigger）；amount_research_slots（Trigger）；original_research_slots（Trigger）；has_mio_research_category（Trigger）

---

## has_faction_template

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks if the current country is in a faction with a template

### Examples

```pdx
TAG = {
	has_faction_template = template_id
}
```

Source: Triggers Documentation

**相关条目**: create_faction_from_template（Effect）；has_template（Trigger）；ai_has_role_template（Trigger）；is_unit_template_reserves（Trigger）；has_template_majority_unit（Trigger）；has_template_containing_unit（Trigger）；has_template_ai_majority_unit（Trigger）；division_has_majority_template（Trigger）

---

## has_finished_collecting_for_operation

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

checks if finished collecting of resources for an operation.

Example:

```pdx
has_finished_collecting_for_operation = {
	target = ITA
	operation = operation_infiltrate_armed_forces_navy}
```

Source: Triggers Documentation

**相关条目**: num_finished_operations（Trigger）；is_operation_type（Trigger）；has_operation_token（Trigger）；is_running_operation（Trigger）；is_preparing_operation（Trigger）；operative_leader_operation（Trigger）；Operation（Localization Object）；operation_cost（Modifier）

---

## has_flanked_opponent

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check if side has flanked their opponent

```pdx
has_flanked_opponent = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: less_combat_width_than_opponent（Trigger）

---

## has_focus_tree

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Does current country have the specified focus tree.

```pdx
has_focus_tree = soviet_tree
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: load_focus_tree（Effect）；mark_focus_tree_layout_dirty（Effect）；select_tech_tree_icon_origin（Effect）；mark_technology_tree_layout_dirty（Effect）；focus_progress（Trigger）；has_completed_focus（Trigger）；is_historical_focus_on（Trigger）；has_shine_effect_on_focus（Trigger）

---

## has_fuel

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check amount of fuel

example:

has_fuel > 500

```pdx
has_fuel > 400
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: fuel_ratio（Trigger）；fuel_k（Dynamic Variable）；add_fuel（Effect）；max_fuel（Modifier）；set_fuel（Effect）；fuel_cost（Modifier）；fuel_gain（Modifier）

---

## has_full_control_of_state

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMCAPITAL

check controller for state(s)

```pdx
has_full_control_of_state = 39
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: frontage_full（Trigger）；has_naval_control（Trigger）；has_enemy_naval_control（Trigger）；control_trade_mission_factor（Modifier）；state（Trigger）；all_state（Trigger）；any_state（Trigger）；owns_state（Trigger）

---

## has_game_rule

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Checks if a game rule is set to a particular option.

Example:

```pdx
has_game_rule = {
	rule = GER_can_remilitarize_rhineland
	option = yes
}
```

Source: Triggers Documentation

**相关条目**: game_rules_allow_achievements（Trigger）；game scope（Collection Input）；game all_states（Collection Input）；game all_countries（Collection Input）；game all_possible_countries（Collection Input）；has_rule（Trigger）；has_active_rule（Trigger）；set_rule（Effect）

---

## has_global_flag

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

has global flag been set.Check flag val date set and days since set.

Example:

```pdx
has_global_flag = test_flag
```

```pdx
has_global_flag = {
	flag = <name> (mandatory)
	value < <int> (optional)
	date > <date> (optional)
	days > <int> (optional)
}
```

Source: Triggers Documentation

**相关条目**: clr_global_flag（Effect）；set_global_flag（Effect）；modify_global_flag（Effect）；global_building_slots（Modifier）；global_every_army_leader（Effect）；clear_global_event_target（Effect）；global_resource_extracted（Dynamic Variable）；clear_global_event_targets（Effect）

---

## has_government

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

does country government (ruling party) belong to ideology group

```pdx
has_government = fascism
has_government = ROOT
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_government_in_exile（Trigger）；pc_is_forced_government（Trigger）；pc_is_forced_government_by（Trigger）；pc_is_forced_government_to（Trigger）；exiled_government_weekly_manpower（Modifier）

---

## has_guaranteed

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if country has guaranteed specified country

```pdx
has_guaranteed = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_guaranteed_by（Trigger）；all_guaranteed_country（Trigger）；any_guaranteed_country（Trigger）

---

## has_id

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

check unit leader has specified ID. Don't localize this. Tooltip only for debug.

```pdx
has_id = 1
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

---

## has_idea

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if country has idea

```pdx
has_idea = my_idea
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_idea_with_trait（Trigger）；has_allowed_idea_with_traits（Trigger）；has_available_idea_with_traits（Trigger）；idea_desc（Localization Formatter）；idea_name（Localization Formatter）；add_timed_idea（Effect）；modify_timed_idea（Effect）

---

## has_idea_with_trait

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if country has idea with specified trait

```pdx
has_idea_with_trait = my_trait
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_allowed_idea_with_traits（Trigger）；has_available_idea_with_traits（Trigger）；has_country_leader_with_trait（Trigger）；remove_ideas_with_trait（Effect）；has_idea（Trigger）；idea_desc（Localization Formatter）；idea_name（Localization Formatter）；add_timed_idea（Effect）

---

## has_ideology

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
has_ideology = stalinism
```

Checks if the current character has a country leader role matching the sub-ideology

Source: Triggers Documentation

**相关条目**: has_ideology_group（Trigger）；ideology_support_trigger（Trigger）；has_country_leader_ideology（Trigger）；compare_ideology_with_faction（Trigger）；ideology_groups（Dynamic Variable）；kill_ideology_leader（Effect）；master_ideology_drift（Modifier）；highest_party_ideology（Dynamic Variable）

---

## has_ideology_group

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
has_ideology_group = communism
```

Checks if the current character has a country leader role matching the ideology group

Source: Triggers Documentation

**相关条目**: current_party_ideology_group（Dynamic Variable）；is_leading_army_group（Trigger）；is_in_tech_sharing_group（Trigger）；is_leading_volunteer_group（Trigger）；is_leading_volunteer_group_with_original_country（Trigger）；has_ideology（Trigger）；ideology_support_trigger（Trigger）；has_country_leader_ideology（Trigger）

---

## has_industry_to_become_leader

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks if the current country exceeds the faction leader in number of factories

### Examples

```pdx
TAG = {
	has_industry_to_become_leader = yes
}
```

Source: Triggers Documentation

**相关条目**: has_manpower_to_become_leader（Trigger）；become_exiled_in（Effect）；industry_repair_factor（Modifier）；industry_air_damage_factor（Modifier）；industry_free_repair_factor（Modifier）；is_army_leader（Trigger）；is_navy_leader（Trigger）；is_unit_leader（Trigger）

---

## has_intelligence_agency

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

has country created an Intelligence Agency

```pdx
has_intelligence_agency = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: create_intelligence_agency（Effect）；intelligence_agency_defense（Modifier）；upgrade_intelligence_agency（Effect）；intelligence_operation_speed（Modifier）；agency_upgrade_number（Trigger）；has_done_agency_upgrade（Trigger）；agency_upgrade_time（Modifier）

---

## has_legitimacy

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Check scope country legitimacy 0-100: Example has_legitimacy < 60

Source: Triggers Documentation

**相关条目**: has_legitimacy（Dynamic Variable）；legitimacy（Dynamic Variable）；add_legitimacy（Effect）；set_legitimacy（Effect）；legitimacy_daily（Modifier）；legitimacy_gain_factor（Modifier）；targeted_legitimacy_daily（Modifier）

---

## has_license

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Country has specific active license

Example:

```pdx
has_license = {
	from = TAG # has license from this country, optional
	#if archetype is specified equipment should not be specified
	archetype = light_tank_chassis #any light tank chassis license
	equipment = { # classical equipment reference
		type = light_tank_equipment_2
		version = 0 # optional: omit to match any version of the type
	}
}
```

Source: Triggers Documentation

**相关条目**: has_any_license（Trigger）；ai_license_acceptance（Modifier）；license_purchase_cost（Modifier）；license_production_speed（Modifier）；create_production_license（Effect）；license_air_purchase_cost（Modifier）；license_armor_purchase_cost（Modifier）；license_naval_purchase_cost（Modifier）

---

## has_manpower

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check amount of manpower

```pdx
has_manpower > 1000
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_manpower（Dynamic Variable）；foreign_manpower（Trigger）；has_army_manpower（Trigger）；army_manpower_in_state（Trigger）；garrison_manpower_need（Trigger）；has_manpower_to_become_leader（Trigger）；manpower_per_military_factory（Trigger）；has_manpower_for_recruit_change_to（Trigger）

---

## has_manpower_for_recruit_change_to

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if manpower is enough to switch recruitment laws not to be negative

```pdx
has_manpower_for_recruit_change_to = {
    value > 0.05
    group = mobilization_laws
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: recruit_character（Effect）；has_manpower（Trigger）；foreign_manpower（Trigger）；has_army_manpower（Trigger）；army_manpower_in_state（Trigger）；garrison_manpower_need（Trigger）；has_manpower_to_become_leader（Trigger）；manpower_per_military_factory（Trigger）

---

## has_manpower_to_become_leader

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks if the current country exceeds the current faction leader and its subjects in deployed manpower

### Examples

```pdx
TAG = {
	has_manpower_to_become_leader = yes
}
```

Source: Triggers Documentation

**相关条目**: has_industry_to_become_leader（Trigger）；become_exiled_in（Effect）；has_manpower（Trigger）；foreign_manpower（Trigger）；has_army_manpower（Trigger）；army_manpower_in_state（Trigger）；garrison_manpower_need（Trigger）；manpower_per_military_factory（Trigger）

---

## has_market_access_with

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Check if the country has market access with another country. Example: has_market_access_with = GER

Source: Triggers Documentation

**相关条目**: give_market_access（Effect）；has_military_access_to（Trigger）；gives_military_access_to（Trigger）；give_military_access（Effect）；has_war_with（Trigger）；is_ally_with（Trigger）；has_truce_with（Trigger）；war_length_with（Trigger）

---

## has_mastery

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if any track of the given type has at least X mastery.

### Examples

```pdx
TAG = {
	has_mastery = {
		amount = 200
		track = infantry
	}
}
```

Source: Triggers Documentation

**相关条目**: has_mastery_level（Trigger）；add_mastery（Effect）；add_daily_mastery（Effect）；add_mastery_bonus（Effect）；<Doctrine>_mastery_gain_factor（Modifier）；<Doctrine>_track_mastery_gain_factor（Modifier）

---

## has_mastery_level

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if the country has reached the specified number of mastery levels (rewards) for the given subdoctrine

### Examples

```pdx
TAG = {
	has_mastery_level = {
		amount = 2
		sub_doctrine = mobile_infantry
	}
}
```

Source: Triggers Documentation

**相关条目**: has_mastery（Trigger）；add_mastery（Effect）；add_daily_mastery（Effect）；add_mastery_bonus（Effect）；<Doctrine>_mastery_gain_factor（Modifier）；<Doctrine>_track_mastery_gain_factor（Modifier）

---

## has_max_planning

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check if side has maximal planning bonus

```pdx
has_max_planning = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: min_planning（Trigger）；planning_skill_level（Trigger）；add_planning（Effect）；max_planning（Modifier）；boost_planning（Effect）；planning_level（Dynamic Variable）；planning_speed（Modifier）；max_planning_factor（Modifier）

---

## has_military_access_to

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check country has military access to specified country

```pdx
has_military_access_to = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: gives_military_access_to（Trigger）；give_military_access（Effect）；has_market_access_with（Trigger）；give_market_access（Effect）；num_of_military_factories（Trigger）；has_faction_military_unlocked（Trigger）；manpower_per_military_factory（Trigger）；is_military_industrial_organization（Trigger）

---

## has_military_industrial_organization

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if the Country in scope has a Military Industrial Organisation matching the input token.

Can use variable as input.

ex:

```pdx
GER = {
	has_military_industrial_organization = infantry_mio_token
	has_military_industrial_organization = var:my_mio_var
}
```

Source: Triggers Documentation

**相关条目**: is_military_industrial_organization（Trigger）；all_military_industrial_organization（Trigger）；any_military_industrial_organization（Trigger）；every_military_industrial_organization（Effect）；random_military_industrial_organization（Effect）；military_industrial_organization_funds_gain（Modifier）；military_industrial_organization_policy_cost（Modifier）；military_industrial_organization_task_capacity（Modifier）

---

## has_mined

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks the mines planted by the country of the parent scope on the coastline of the target countryE.g. true if Germany has more than 1000 mines around Poland coast:

```pdx
GER = {
	has_mined = {
		target = POL
		value > 1000
	}
}
```

Source: Triggers Documentation

---

## has_mines

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if a region has amount of mines.

```pdx
has_mines = {
	region = region_id
	amount = amount_of_mines
}
```

Source: Triggers Documentation

**相关条目**: add_mines（Effect）；naval_mines_damage_factor（Modifier）；mines_planting_by_air_factor（Modifier）；mines_sweeping_by_air_factor（Modifier）；naval_mines_effect_reduction（Modifier）；mines_planting_by_fleets_factor（Modifier）；mines_sweeping_by_fleets_factor（Modifier）

---

## has_mio_equipment_type

> 路径: Triggers
> **支持作用域**: Industrial Org
> **支持目标**: none

Checks if the Military Industrial Organisation in scope has the input equipment type.

(possible values can be found in script_enum_equipment_bonus_type and in common/equipment_groups)

ex:

```pdx
mio:my_mio = {
	has_mio_equipment_type = my_equipment_type_token
}
```

Source: Triggers Documentation

**相关条目**: has_unit_type（Trigger）；is_operation_type（Trigger）；operation_type（Dynamic Variable）；num_ships_with_type（Dynamic Variable）；num_units_with_type（Dynamic Variable）；num_armies_with_type（Dynamic Variable）；num_battalions_with_type（Dynamic Variable）

---

## has_mio_flag

> 路径: Triggers
> **支持作用域**: Industrial Org
> **支持目标**: any

Check if flag has been set within the military industrial organization in scope.

May checks on the value or date/days since last modified date.

Examples:

```pdx
has_mio_flag = my_flag
```

```pdx
has_mio_flag = {
	flag = my_flag (mandatory)
	value < 12 (optional)
	date > 1936.3.25 (optional, compare with the date where the flag was last modified )
	days > 365 (optional, compare with the number of days since the flag was last modified )
}
```

Source: Triggers Documentation

**相关条目**: clr_mio_flag（Effect）；set_mio_flag（Effect）；modify_mio_flag（Effect）；has_state_flag（Trigger）；has_global_flag（Trigger）；has_country_flag（Trigger）；has_project_flag（Trigger）；has_character_flag（Trigger）

---

## has_mio_number_of_completed_traits

> 路径: Triggers
> **支持作用域**: Industrial Org
> **支持目标**: none

Make comparaison on the number of unlocked traits of the military industrial organization in the scope.

Can use < or > to compare the value with either a fixed value or from a variable.

ex:

```pdx
var:my_mio_var = {
	has_mio_number_of_completed_traits > 5
	has_mio_number_of_completed_traits < 2
	has_mio_number_of_completed_traits > var:my_number_var
}
```

Source: Triggers Documentation

**相关条目**: is_mio_trait_completed（Trigger）；has_completed_goal（Trigger）；has_completed_focus（Trigger）；has_completed_track（Trigger）；has_completed_subdoctrine（Trigger）；has_completed_faction_goal（Trigger）；is_special_project_completed（Trigger）；has_completed_custom_achievement（Trigger）

---

## has_mio_policy

> 路径: Triggers
> **支持作用域**: Industrial Org
> **支持目标**: none

Checks if the Military Industrial Organisation in scope has an allowed policy matching the input token.

ex:

```pdx
mio:my_mio = {
	has_mio_policy = my_policy_token
}
```

Source: Triggers Documentation

**相关条目**: has_mio_policy_active（Trigger）；add_mio_policy_cost（Effect）；set_mio_policy_cost（Effect）；add_mio_policy_cooldown（Effect）；set_mio_policy_cooldown（Effect）；unlock_mio_policy_tooltip（Effect）；ai_strategy_occupation_policy（Dynamic Variable）；military_industrial_organization_policy_cost（Modifier）

---

## has_mio_policy_active

> 路径: Triggers
> **支持作用域**: Industrial Org
> **支持目标**: none

Checks if the Military Industrial Organisation in scope has an allowed matching the input token, which is currently attached to the MIO.

ex:

```pdx
mio:my_mio = {
	has_mio_policy_active = my_policy_token
}
```

Source: Triggers Documentation

**相关条目**: has_mio_policy（Trigger）；add_mio_policy_cost（Effect）；set_mio_policy_cost（Effect）；add_mio_policy_cooldown（Effect）；set_mio_policy_cooldown（Effect）；unlock_mio_policy_tooltip（Effect）；has_active_rule（Trigger）；has_active_mission（Trigger）

---

## has_mio_research_category

> 路径: Triggers
> **支持作用域**: Industrial Org
> **支持目标**: none

Checks if the Military Industrial Organisation in scope has the input research category.

ex:

```pdx
mio:my_mio = {
	has_mio_research_category = my_research_category_token
}
```

Source: Triggers Documentation

**相关条目**: add_mio_research_bonus（Effect）；set_mio_research_bonus（Effect）；has_state_category（Trigger）；set_state_category（Effect）；unlock_decision_category_tooltip（Effect）；<IdeaCategory>_category_type_cost_factor（Modifier）；modifier_army_sub_unit_category_special_forces_max_org_factor（Modifier）；modifier_army_sub_unit_category_rocket_artillery_attack_factor（Modifier）

---

## has_mio_size

> 路径: Triggers
> **支持作用域**: Industrial Org
> **支持目标**: none

Make comparaison on the size of the military industrial organization in the scope.

Can use < or > to compare the value with either a fixed value or with a variable.

ex:

```pdx
var:my_mio_var = {
	has_mio_size > 5
	has_mio_size < 2
	has_mio_size > var:my_number_var
}
```

Source: Triggers Documentation

**相关条目**: add_mio_size（Effect）；add_mio_size_up_requirement_factor（Effect）；set_mio_size_up_requirement_factor（Effect）；has_army_size（Trigger）；has_navy_size（Trigger）；collection_size（Trigger）；has_deployed_air_force_size（Trigger）；size（Dynamic Variable）

---

## has_mio_trait

> 路径: Triggers
> **支持作用域**: Industrial Org
> **支持目标**: none

Checks if the Military Industrial Organisation in scope has a trait matching the input token.

ex:

```pdx
mio:my_mio = {
	has_mio_trait = my_trait_token
	has_mio_trait = {
		trait = my_trait_token
	}
}
```

Source: Triggers Documentation

**相关条目**: is_mio_trait_available（Trigger）；is_mio_trait_completed（Trigger）；complete_mio_trait（Effect）；unlock_mio_trait_tooltip（Effect）；has_trait（Trigger）；can_select_trait（Trigger）；has_idea_with_trait（Trigger）；has_country_leader_with_trait（Trigger）

---

## has_nationality

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks whether the operative has the specified nationality.

NOTE: this is invalid on non-operatives.

Examples:

```pdx
has_nationality = GER
```

Source: Triggers Documentation

**相关条目**: add_nationality（Effect）；set_nationality（Effect）

---

## has_naval_control

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if friendly nations and country scope together has enough naval dominance to assert control in strategic region.

### Examples

```pdx
TAG = {
	has_naval_control = REGION_ID
}
```

Source: Triggers Documentation

**相关条目**: has_enemy_naval_control（Trigger）；has_full_control_of_state（Trigger）；control_trade_mission_factor（Modifier）；naval_strength_ratio（Trigger）；num_of_naval_factories（Trigger）；naval_strength_comparison（Trigger）；enemies_naval_strength_ratio（Trigger）；alliance_naval_strength_ratio（Trigger）

---

## has_naval_invasion_against_state

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Check if the scoped country has a naval invasion against the specified state.

Example 1:

```pdx
has_naval_invasion_against_state = <STATE_ID>
```

Example 2:

```pdx
has_naval_invasion_against_state = {
	state = <STATE_ID>
	preparation > 0.0  # (optional: preparation percentage, with a default value of 0.0)
	activated = no   # (optional: if set, also check if invasion is activated or not)
}
```

Source: Triggers Documentation

**相关条目**: amphibious_invasion_against（Modifier）；invasion_preparation_against（Modifier）；naval_invasion_penalty（Modifier）；naval_invasion_capacity（Modifier）；naval_invasion_plan_cap（Modifier）；naval_invasion_prep_days（Modifier）；naval_invasion_prep_speed（Modifier）；naval_invasion_division_cap（Modifier）

---

## has_navy_experience

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Compares current country's navy experience with right side value.

has_navy_experience < <value>

```pdx
has_navy_experience < 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: navy_experience（Effect）；experience_gain_navy（Modifier）；experience_gain_navy_unit（Modifier）；experience_gain_navy_factor（Modifier）；experience_gain_navy_unit_factor（Modifier）；has_air_experience（Trigger）；has_army_experience（Trigger）

---

## has_navy_ledger

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
has_navy_ledger = yes/no
```

Checks if the current character has a navy ledger

Source: Triggers Documentation

**相关条目**: has_air_ledger（Trigger）；has_army_ledger（Trigger）；has_navy_size（Trigger）；is_navy_chief（Trigger）；is_navy_leader（Trigger）；all_navy_leader（Trigger）；any_navy_leader（Trigger）；has_navy_experience（Trigger）

---

## has_navy_size

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks for amount of ships, additionally of a specified type, archetype, or sub unit definition.

Examples:

```pdx
has_navy_size = { size > 10 type = convoy } # Must have more than 10 convoys.
```

```pdx
has_navy_size = { size < 1 archetype = ship_hull_light } # Must not have any ships with light hulls.
```

```pdx
has_navy_size = { size > 39 unit = heavy_cruiser } # Must have 40 or more heavy cruisers.
```

```pdx
has_navy_size = { size < 100 } # Must have fewer than 100 ships of any type.
```

Source: Triggers Documentation

**相关条目**: has_mio_size（Trigger）；has_army_size（Trigger）；collection_size（Trigger）；has_deployed_air_force_size（Trigger）；size（Dynamic Variable）；add_mio_size（Effect）；max_army_group_size（Modifier）；send_volunteer_size（Modifier）

---

## has_non_aggression_pact_with

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Check if country has non aggression pact with the specified country

```pdx
has_non_aggression_pact_with = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: non_damaged_building_level（Trigger）；non_core_manpower（Modifier）；local_non_core_manpower（Modifier）；army_non_core_attack_factor（Modifier）；army_non_core_defence_factor（Modifier）；local_non_core_supply_impact_factor（Modifier）；has_war_with（Trigger）

---

## has_occupation_modifier

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: any

compares occupied country that creates resistance to a tag. Example: has_occupation_modifier = modifier_name

Source: Triggers Documentation

**相关条目**: has_core_occupation_modifier（Trigger）；occupation_law（Trigger）；set_occupation_law（Effect）；ai_strategy_occupation_policy（Dynamic Variable）；set_occupation_law_where_available（Effect）；has_combat_modifier（Trigger）；has_dynamic_modifier（Trigger）；has_opinion_modifier（Trigger）

---

## has_offensive_war

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

is country at offensive war

```pdx
has_offensive_war = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_offensive_war_with（Trigger）；has_offensive_war_without_friend（Trigger）；offensive_war_stability_factor（Modifier）；avg_offensive_combat_status（Dynamic Variable）；num_units_offensive_combats（Dynamic Variable）；num_units_offensive_combats_against（Dynamic Variable）；has_war（Trigger）；has_war_with（Trigger）

---

## has_offensive_war_with

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

One country has offensive war against other country.

```pdx
has_offensive_war_with = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_offensive_war（Trigger）；has_offensive_war_without_friend（Trigger）；offensive_war_stability_factor（Modifier）；has_war_with（Trigger）；war_length_with（Trigger）；has_war_with_major（Trigger）；has_border_war_with（Trigger）；has_war_together_with（Trigger）

---

## has_offensive_war_without_friend

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

is country at offensive war without specific ally present

```pdx
has_offensive_war_without_friend = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_offensive_war（Trigger）；has_offensive_war_with（Trigger）；offensive_war_stability_factor（Modifier）；screening_without_screens（Modifier）；avg_offensive_combat_status（Dynamic Variable）；num_units_offensive_combats（Dynamic Variable）；num_units_offensive_combats_against（Dynamic Variable）；has_war（Trigger）

---

## has_officer_name

> 路径: Triggers
> **支持作用域**: Not listed
> **支持目标**: none

checks if division has an officer with the provided name key.

Examples:

```pdx
has_officer_name = FIN_nikke_parmi
```

Source: Triggers Documentation

**相关条目**: promote_officer_to_general（Effect）；field_officer_promotion_penalty（Modifier）；idea_name（Localization Formatter）；constant NAME（Collection Input）；character_name（Localization Formatter）；set_party_name（Effect）；set_state_name（Effect）；collection NAME（Collection Input）

---

## has_operation_token

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if a country has a specific token against another country

```pdx
has_operation_token = {
	tag = GER
	token = some_token_id
}
```

Source: Triggers Documentation

**相关条目**: add_operation_token（Effect）；remove_operation_token（Effect）；is_operation_type（Trigger）；is_running_operation（Trigger）；is_preparing_operation（Trigger）；operative_leader_operation（Trigger）；has_finished_collecting_for_operation（Trigger）；Operation（Localization Object）

---

## has_opinion

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check what opinion the country has towards a specified country

```pdx
has_opinion = {
    target = GER
    value > 50
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_opinion_modifier（Trigger）；opinion（Dynamic Variable）；add_opinion_modifier（Effect）；opinion_gain_monthly（Modifier）；trade_opinion_factor（Modifier）；remove_opinion_modifier（Effect）；opinion_gain_monthly_factor（Modifier）；faction_trade_opinion_factor（Modifier）

---

## has_opinion_modifier

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if a country has the opinion modifier

```pdx
has_opinion_modifier = my_modifier
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: add_opinion_modifier（Effect）；remove_opinion_modifier（Effect）；reverse_add_opinion_modifier（Effect）；has_opinion（Trigger）；opinion（Dynamic Variable）；opinion_gain_monthly（Modifier）；trade_opinion_factor（Modifier）；opinion_gain_monthly_factor（Modifier）

---

## has_political_power

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check amount of political power

```pdx
has_political_power > 100
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_political_power（Dynamic Variable）；political_power_daily（Trigger）；political_power_growth（Trigger）；political_power（Dynamic Variable）；add_political_power（Effect）；set_political_power（Effect）；political_power_cost（Modifier）；political_power_gain（Modifier）

---

## has_power_balance

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks if power balance is active for country

Example:

```pdx
has_power_balance = {
	id = power_balance_id
}
```

Source: Triggers Documentation

**相关条目**: power_balance_value（Trigger）；has_any_power_balance（Trigger）；is_power_balance_in_range（Trigger）；has_power_balance_modifier（Trigger）；power_balance_daily_change（Trigger）；power_balance_weekly_change（Trigger）；is_power_balance_side_active（Trigger）；set_power_balance（Effect）

---

## has_power_balance_modifier

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

checks if the power balance has a modifier added to it

Example:

```pdx
has_power_balance_modifier = {
	id = power_balance_id
	modifier = static_modifier_id
}
```

Source: Triggers Documentation

**相关条目**: add_power_balance_modifier（Effect）；remove_power_balance_modifier（Effect）；has_power_balance（Trigger）；power_balance_value（Trigger）；has_any_power_balance（Trigger）；is_power_balance_in_range（Trigger）；power_balance_daily_change（Trigger）；power_balance_weekly_change（Trigger）

---

## has_project_flag

> 路径: Triggers
> **支持作用域**: Special Project
> **支持目标**: any

Check if flag has been set within the special project in scope.

May checks on the value or date/days since last modified date.

Examples:

```pdx
has_project_flag = my_flag
```

```pdx
has_project_flag = {
	flag = my_flag (mandatory)
	value < 12 (optional)
	date > 1936.3.25 (optional, compare with the date where the flag was last modified )
	days > 365 (optional, compare with the number of days since the flag was last modified )
}
```

Source: Triggers Documentation

**相关条目**: clr_project_flag（Effect）；set_project_flag（Effect）；modify_project_flag（Effect）；is_special_project_completed（Trigger）；is_special_project_being_researched（Trigger）；SpecialProject（Localization Object）；complete_special_project（Effect）；add_project_progress_ratio（Effect）

---

## has_railway_connection

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Checks for an existing rail connection. Uses same params as can_build_railway. Example:

```pdx
has_railway_connection = {
	build_only_on_allied = yes # No by default. If yes and the effect scope is country, it will only build on allied territories for the country

	# The following options are used for picking a path. You can specify multiple options and it will pick in following order:
	fallback = yes # Default no. If yes, each option will try to fallback to next one.
	# option 1: List of provinces to draw railways. If fallback = yes uses start and end provinces of the path as fallback in option 2.
	path = { 10 20 30 40 }
	# option 2: Specify start & end province IDs. It will pick the shortest path. If provinces are not valid and if fallback = yes it will use states of those provs and use in option 3.
	start_province = 42
	target_province = 84
	# option 3: Specify start & end state IDs. It will pick provinces with the best node (capital > nodes > naval )
	start_state = 50
	target_state = 100
}
```

Source: Triggers Documentation

**相关条目**: can_build_railway（Trigger）；has_railway_level（Trigger）；build_railway（Effect）；create_railway_gun（Effect）；railway_gun_bombardment_factor（Modifier）；total_equipment_produced_railway_gun（Dynamic Variable）；teleport_railway_guns_to_deploy_province（Effect）

---

## has_railway_level

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Checks if a state contains a railway at or above the specified level. Example:

```pdx
has_railway_level = {
	level = 3
	state = 1234
}
```

Source: Triggers Documentation

**相关条目**: can_build_railway（Trigger）；has_railway_connection（Trigger）；build_railway（Effect）；create_railway_gun（Effect）；railway_gun_bombardment_factor（Modifier）；total_equipment_produced_railway_gun（Dynamic Variable）；teleport_railway_guns_to_deploy_province（Effect）

---

## has_relation_modifier

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Country has specified relation modifier when dealing with target county

Example:

```pdx
has_relation_modifier = {
	target = TAG # has license from this country, optional
	modifier = static_modifier_here
}
```

Source: Triggers Documentation

**相关条目**: add_relation_modifier（Effect）；remove_relation_modifier（Effect）；set_relation_rule（Effect）；diplomatic_relation（Effect）；add_relation_rule_override（Effect）；remove_relation_rule_override（Effect）；has_combat_modifier（Trigger）；has_dynamic_modifier（Trigger）

---

## has_reserves

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check if side has reserves waiting

```pdx
has_reserves = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: reserves（Trigger）；is_unit_template_reserves（Trigger）

---

## has_resistance

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: any

returns true if state has a resistance

```pdx
has_resistance = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: resistance（Trigger）；core_resistance（Trigger）；resistance_speed（Trigger）；resistance_target（Trigger）；has_active_resistance（Trigger）；add_resistance（Effect）；set_resistance（Effect）

---

## has_resources_amount

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: none

checks for amount of resources in state

Example:

```pdx
has_resources_amount = {
	resource = chromium
	amount > 10
	state = 31 (optional - can be used in state scope instead)
	delivered = no # (optional, default: no) check the actual delivered amount from the state to its controller, with all modifiers applied
```

Source: Triggers Documentation

**相关条目**: has_resources_rights（Trigger）；has_resources_in_country（Trigger）；has_resources_in_collection（Trigger）；local_resources（Modifier）；local_resources_factor（Modifier）；state_resources_factor（Modifier）；modify_building_resources（Effect）；resources_to_overlord_factor（Modifier）

---

## has_resources_in_collection

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks for amount of resources in a given collection.

### Example

```pdx
has_resources_in_collection = {
	collection = {
		game:scope
		operators =  { country_and_all_subjects }
	}
	resource = chromium
	amount > 10
	extracted = yes # (optional, default: no) checks extracted amount instead of country balance
	buildings = no # (optional, default: no) checks only amount from local buildings instead of country balance
	Note: extracted and buildings are mutually exclusive
}
```

Source: Triggers Documentation

**相关条目**: collection_size（Trigger）；collection_contains（Trigger）；count_in_collection（Trigger）；any_collection_element（Trigger）；all_collection_elements（Trigger）；has_resources_amount（Trigger）；has_resources_rights（Trigger）；has_resources_in_country（Trigger）

---

## has_resources_in_country

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks for amount of resources in country (the balance by default)

Example:

```pdx
has_resources_in_country = {
	resource = chromium
	amount > 10
	only_imported = no # (optional, default: no) checks only imported resources instead of country balance
	extracted = no # (optional, default: no) checks extracted amount instead of country balance
	buildings = no # (optional, default: no) checks only amount from local buildings instead of country balance
}
```

Source: Triggers Documentation

**相关条目**: has_resources_amount（Trigger）；has_resources_rights（Trigger）；has_resources_in_collection（Trigger）；local_resources（Modifier）；local_resources_factor（Modifier）；state_resources_factor（Modifier）；modify_building_resources（Effect）；resources_to_overlord_factor（Modifier）

---

## has_resources_rights

> 路径: Triggers
> **支持作用域**: StateCountry
> **支持目标**: none

Checks for resources rights in state.Warning! this always returns false if the state has no resource.

Example:

```pdx
has_resources_rights = {
	state = 60 # optional - can be used in state scope instead
	receiver = GER # optional - can be used in country scope instead
	resources = {steel oil} # optional - if not provided checks all resources.
```

Source: Triggers Documentation

**相关条目**: give_resource_rights（Effect）；remove_resource_rights（Effect）；has_resources_amount（Trigger）；has_resources_in_country（Trigger）；has_resources_in_collection（Trigger）；local_resources（Modifier）；local_resources_factor（Modifier）；state_resources_factor（Modifier）

---

## has_rule

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Checks if a rule set for a country.

Example:

```pdx
has_rule = can_puppet
```

Source: Triggers Documentation

**相关条目**: has_game_rule（Trigger）；has_active_rule（Trigger）；set_rule（Effect）；clear_rule（Effect）；set_party_rule（Effect）；set_faction_rule（Effect）；set_relation_rule（Effect）；add_relation_rule_override（Effect）

---

## has_scientist_level

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

Checks if the scientist of the character in scope matches the skill level condition for a specialization. Supports < > = operators.

```pdx
level = <int>
```

```pdx
specialization = <specialization_token>
```

ex:

```pdx
my_character = {
	has_scientist_level = {
		level > 2
		specialization = specialization_nuclear
	}
}
```

Source: Triggers Documentation

**相关条目**: any_scientist（Trigger）；is_active_scientist（Trigger）；all_active_scientist（Trigger）；any_active_scientist（Trigger）；is_scientist_injured（Trigger）；has_scientist_specialization（Trigger）；can_assign_supportive_scientist_to_faction（Trigger）；scientist（Dynamic Variable）

---

## has_scientist_specialization

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if the country in scope has a scientist with a skill level of at least 1 in specialization.

ex:

```pdx
SOV = {
	has_scientist_specialization = specialization_nuclear
}
```

Source: Triggers Documentation

**相关条目**: has_facility_specialization（Trigger）；any_scientist（Trigger）；has_scientist_level（Trigger）；is_active_scientist（Trigger）；all_active_scientist（Trigger）；any_active_scientist（Trigger）；is_scientist_injured（Trigger）；can_assign_supportive_scientist_to_faction（Trigger）

---

## has_shine_effect_on_focus

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Check if country has shine effect on focus (either manually achieved or by being worked on).

Note that tooltips are only shown in debug mode.

### Example

```pdx
has_shine_effect_on_focus = GER_prioritize_economic_growth
```

Source: Triggers Documentation

**相关条目**: activate_shine_on_focus（Effect）；deactivate_shine_on_focus（Effect）；focus_progress（Trigger）；has_focus_tree（Trigger）；has_completed_focus（Trigger）；is_historical_focus_on（Trigger）；meta_effect（Effect）；tech_effect（Localization Formatter）

---

## has_stability

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check value of stability 0-1: Example has_stability < 0.6

Source: Triggers Documentation

**相关条目**: has_stability（Dynamic Variable）；stability（Dynamic Variable）；add_stability（Effect）；set_stability（Effect）；stability_factor（Modifier）；stability_weekly（Modifier）；war_stability_factor（Modifier）；stability_weekly_factor（Modifier）

---

## has_start_date

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Compare the initial start date of current game.

```pdx
has_start_date > 1950.01.01
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: date（Trigger）；start_civil_war（Effect）；start_border_war（Effect）；start_resistance（Effect）；ships_at_battle_start（Modifier）；start_peace_conference（Effect）；army_leader_start_level（Modifier）

---

## has_state_category

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: none

Check if state has a specific state category

```pdx
has_state_category = rural
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: set_state_category（Effect）；has_mio_research_category（Trigger）；unlock_decision_category_tooltip（Effect）；<IdeaCategory>_category_type_cost_factor（Modifier）；modifier_army_sub_unit_category_special_forces_max_org_factor（Modifier）；modifier_army_sub_unit_category_rocket_artillery_attack_factor（Modifier）；state（Trigger）；all_state（Trigger）

---

## has_state_flag

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: any

has state flag been setCheck flag val date set and days since set.

Example:

```pdx
has_state_flag = test_flag
```

```pdx
has_state_flag = {
	flag = <name> (mandatory)
	value < <int> (optional)
	date > <date> (optional)
	days > <int> (optional)
}
```

Source: Triggers Documentation

**相关条目**: clr_state_flag（Effect）；set_state_flag（Effect）；modify_state_flag（Effect）；has_mio_flag（Trigger）；has_global_flag（Trigger）；has_country_flag（Trigger）；has_project_flag（Trigger）；has_character_flag（Trigger）

---

## has_subdoctrine_in_track

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if any subdoctrine is currently assigned to (any instance of) the given track

### Examples

```pdx
TAG = {
	has_subdoctrine_in_track = infantry
}
```

Source: Triggers Documentation

**相关条目**: has_completed_subdoctrine（Trigger）；has_completed_track（Trigger）；<Doctrine>_track_mastery_gain_factor（Modifier）

---

## has_subject

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if the country has for subject the given country

```pdx
has_subject = GRE
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_subject（Trigger）；is_subject_of（Trigger）；any_subject_country（Trigger）；all_subject_countries（Trigger）；every_subject_country（Effect）；random_subject_country（Effect）；annex_subject_cost_factor（Modifier）；autonomy_gain_ll_to_subject（Modifier）

---

## has_tactic

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Check if the given tactic is unlocked (or active by default) for the country.

### Examples

```pdx
TAG = {
	has_tactic = tactic_masterful_blitz
}
```

Source: Triggers Documentation

**相关条目**: unlock_tactic（Effect）

---

## has_tech

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if country has technology

```pdx
has_tech = my_technology
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_tech_bonus（Trigger）；num_tech_sharing_groups（Trigger）；is_in_tech_sharing_group（Trigger）；tech_effect（Localization Formatter）；add_tech_bonus（Effect）；tech_air_damage_factor（Modifier）；steal_random_tech_bonus（Effect）

---

## has_tech_bonus

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

checks if the country has a bonus for the specified technology or category

Example:

```pdx
has_tech_bonus = {
	technology =  <tech>
	category = <tech cat>
}
```

Source: Triggers Documentation

**相关条目**: add_tech_bonus（Effect）；steal_random_tech_bonus（Effect）；modify_tech_sharing_bonus（Effect）；has_tech（Trigger）；num_tech_sharing_groups（Trigger）；is_in_tech_sharing_group（Trigger）；tech_effect（Localization Formatter）；tech_air_damage_factor（Modifier）

---

## has_template

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Check if country has a division template of specific name

```pdx
has_template = "Infantry Division"
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: ai_has_role_template（Trigger）；has_faction_template（Trigger）；is_unit_template_reserves（Trigger）；has_template_majority_unit（Trigger）；has_template_containing_unit（Trigger）；has_template_ai_majority_unit（Trigger）；division_has_majority_template（Trigger）；division_has_battalion_in_template（Trigger）

---

## has_template_ai_majority_unit

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if country has a division template that is majority of specific unit using AI's priorities rather than visual

```pdx
has_template_ai_majority_unit = infantry
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_template_majority_unit（Trigger）；division_has_majority_template（Trigger）；is_unit_template_reserves（Trigger）；has_template_containing_unit（Trigger）；delete_unit_template_and_units（Effect）；has_template（Trigger）；ai_has_role_template（Trigger）；has_faction_template（Trigger）

---

## has_template_containing_unit

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if country has a division template that contains a specific unit

```pdx
has_template_containing_unit = light_armor
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_unit_template_reserves（Trigger）；has_template_majority_unit（Trigger）；has_template_ai_majority_unit（Trigger）；delete_unit_template_and_units（Effect）；has_template（Trigger）；ai_has_role_template（Trigger）；has_faction_template（Trigger）；division_has_majority_template（Trigger）

---

## has_template_majority_unit

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if country has a division template that is majority of specific unit

```pdx
has_template_majority_unit = infantry
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_template_ai_majority_unit（Trigger）；division_has_majority_template（Trigger）；is_unit_template_reserves（Trigger）；has_template_containing_unit（Trigger）；delete_unit_template_and_units（Effect）；has_template（Trigger）；ai_has_role_template（Trigger）；has_faction_template（Trigger）

---

## has_terrain

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if a country has any province of the specified terrain type.

Example:

```pdx
has_terrain = mountain
```

Source: Triggers Documentation

**相关条目**: is_fighting_in_terrain（Trigger）；state_and_terrain_strategic_value（Trigger）；Terrain（Localization Object）；num_terrain_traits（Dynamic Variable）；sum_unit_terrain_modifier（Dynamic Variable）；terrain_penalty_reduction（Modifier）；terrain_trait_xp_gain_factor（Modifier）

---

## has_trait

> 路径: Triggers
> **支持作用域**: CharacterCombatant
> **支持目标**: none

check if sides leader has trait

```pdx
has_trait = really_good_boss
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_mio_trait（Trigger）；can_select_trait（Trigger）；has_idea_with_trait（Trigger）；is_mio_trait_available（Trigger）；is_mio_trait_completed（Trigger）；has_country_leader_with_trait（Trigger）；add_trait（Effect）；remove_trait（Effect）

---

## has_truce_with

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

```pdx
has_truce_with = yes/no
```

Checks if the country has truce with the specified country

Source: Triggers Documentation

**相关条目**: set_truce（Effect）；has_war_with（Trigger）；is_ally_with（Trigger）；war_length_with（Trigger）；compare_intel_with（Trigger）；has_war_with_major（Trigger）；is_in_faction_with（Trigger）；has_border_war_with（Trigger）

---

## has_unit_leader

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if country has unit leader with specified ID. Don't localize this. Tooltip only for debug.

```pdx
has_unit_leader = 1
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_unit_leader（Trigger）；all_unit_leader（Trigger）；any_unit_leader（Trigger）；has_unit_leader_flag（Trigger）；UnitLeader（Localization Object）；every_unit_leader（Effect）；unit_leader_event（Effect）；random_unit_leader（Effect）

---

## has_unit_leader_flag

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: any

This trigger is deprecated in favor of has_character_flag (which does the same)has a character flag been setCheck flag val date set and days since set.

Example:

```pdx
has_unit_leader_flag = test_flag
```

```pdx
has_unit_leader_flag = {
	flag = <name> (mandatory)
	value < <int> (optional)
	date > <date> (optional)
	days > <int> (optional)
}
```

Source: Triggers Documentation

**相关条目**: clr_unit_leader_flag（Effect）；set_unit_leader_flag（Effect）；modify_unit_leader_flag（Effect）；is_unit_leader（Trigger）；all_unit_leader（Trigger）；any_unit_leader（Trigger）；has_unit_leader（Trigger）；UnitLeader（Localization Object）

---

## has_unit_type

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

Check if the combatant has at least one of the provided unit types.

For example:

```pdx
has_unit_type = amphibious_mechanized
```

Source: Triggers Documentation

**相关条目**: is_operation_type（Trigger）；has_mio_equipment_type（Trigger）；operation_type（Dynamic Variable）；num_ships_with_type（Dynamic Variable）；num_units_with_type（Dynamic Variable）；num_armies_with_type（Dynamic Variable）；num_battalions_with_type（Dynamic Variable）

---

## has_variable

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

Checks if a variable exists in a scope

```pdx
has_variable = my_var
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: check_variable（Trigger）；set_temp_variable（Trigger）；clamp_temp_variable（Trigger）；round_temp_variable（Trigger）；add_to_temp_variable（Trigger）；divide_temp_variable（Trigger）；modulo_temp_variable（Trigger）；multiply_temp_variable（Trigger）

---

## has_volunteers_amount_from

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Compares number of volunteers from the country. Example: has_volunteers_amount_from = { tag = ITA count > 1 }

Source: Triggers Documentation

**相关条目**: recall_volunteers_from（Effect）；army_experience_from_volunteers（Modifier）；send_volunteers_tension（Modifier）；ai_strategy_send_volunteers_desire（Dynamic Variable）；has_attache_from（Trigger）；is_exiled_leader_from（Trigger）；is_promoted_from_unit（Trigger）；remove_from_temp_array（Trigger）

---

## has_war

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

is country at war

```pdx
has_war = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_war_with（Trigger）；any_war_score（Trigger）；has_civil_war（Trigger）；is_border_war（Trigger）；has_border_war（Trigger）；has_war_support（Trigger）；war_length_with（Trigger）；has_defensive_war（Trigger）

---

## has_war_support

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check value of war_support 0-1: Example has_war_support < 0.6

Source: Triggers Documentation

**相关条目**: has_war_support（Dynamic Variable）；has_bombing_war_support（Trigger）；has_convoys_war_support（Trigger）；has_casualties_war_support（Trigger）；add_war_support（Effect）；set_war_support（Effect）；war_support_factor（Modifier）；war_support_weekly（Modifier）

---

## has_war_together_with

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Are the countries fighting on the same side of a war

```pdx
has_war_together_with = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_war_with（Trigger）；war_length_with（Trigger）；has_war_with_major（Trigger）；has_border_war_with（Trigger）；has_defensive_war_with（Trigger）；has_offensive_war_with（Trigger）；has_war_with_wargoal_against（Trigger）；is_ally_with（Trigger）

---

## has_war_with

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

is countries at war

```pdx
has_war_with = GER
has_war_with = var:country
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: war_length_with（Trigger）；has_war_with_major（Trigger）；has_border_war_with（Trigger）；has_war_together_with（Trigger）；has_defensive_war_with（Trigger）；has_offensive_war_with（Trigger）；has_war_with_wargoal_against（Trigger）；is_ally_with（Trigger）

---

## has_war_with_major

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

is country at war with a major

```pdx
has_war_with_major = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: justify_war_goal_when_in_major_war_time（Modifier）；has_war_with（Trigger）；war_length_with（Trigger）；has_border_war_with（Trigger）；has_war_together_with（Trigger）；has_defensive_war_with（Trigger）；has_offensive_war_with（Trigger）；has_war_with_wargoal_against（Trigger）

---

## has_war_with_wargoal_against

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if country has a war started with a wargoal against the target.

Example 1:

```pdx
has_war_with_wargoal_against = {
	target = GER
	type = take_state  # (optional: if not specified any wargoal will do)
}
```

Example 2:

```pdx
has_war_with_wargoal_against = GER  # (any wargoal will do)
```

Source: Triggers Documentation

**相关条目**: has_wargoal_against（Trigger）；is_justifying_wargoal_against（Trigger）；generate_wargoal_tension_against（Modifier）；has_war_with（Trigger）；war_length_with（Trigger）；has_war_with_major（Trigger）；has_border_war_with（Trigger）；has_war_together_with（Trigger）

---

## has_wargoal_against

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if country has a wargoal against the target.

Example 1:

```pdx
ENG = { has_wargoal_against = GER }
```

Example 2:

```pdx
ENG = {
	has_wargoal_against = {
		target = GER
		type = take_state  # (optional: if not specified any wargoal will do)
	}
}
```

Source: Triggers Documentation

**相关条目**: has_war_with_wargoal_against（Trigger）；is_justifying_wargoal_against（Trigger）；generate_wargoal_tension_against（Modifier）；create_wargoal（Effect）；remove_wargoal（Effect）；generate_wargoal_tension（Modifier）；has_naval_invasion_against_state（Trigger）；attack_bonus_against（Modifier）

---

## hidden_trigger

> 路径: Triggers
> **支持作用域**: StateCountryCharacterCombatantAceStrategic RegionOperationIndustrial OrgPurchase ContractRaid InstanceSpecial ProjectFaction
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

A hidden trigger, that will not be displayed in the tooltip.

The trigger can still be evaluate when generating a tooltip.

This might be required in the following cases:

- The trigger has a side effect (e.g. temporary variables).

- The trigger uses random numbers (e.g. acts on a random state)

There are three possible evaluation techniques to use when computing tooltips for

hidden_triggers:

- `eval` - Standard evalulation of the trigger.

This is most likely what you need if you have a trigger that has side effects or random parts.

- `no_eval` - If you have no random parts or side effects, then this will give you a slightly faster computation of the tooltip.

- `legacy` - Previous behaviour that is similar to `eval` but a lot less predictable.

Using this explicitly is very likely a bug.

#### Examples

```pdx
hidden_trigger = {
	tooltip_evaluation = eval
	set_temp_variable = { unlock_compare = 0 }
	all_collection_elements = {
		collection = {
			input = game:scope
			operators =  { faction_members }
		}
		add_to_temp_variable = { unlock_compare = num_armies }
	}
}
```

```pdx
hidden_trigger = {
	tooltip_evaluation = no_eval
	add_political_power = 10
}
```

Source: Triggers Documentation

**相关条目**: hidden_effect（Effect）；meta_trigger（Trigger）；building_count_trigger（Trigger）；custom_trigger_tooltip（Trigger）；resource_count_trigger（Trigger）；ideology_support_trigger（Trigger）

---

## ic_ratio

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Compares the ratio of total industrial capacity between the scope country and the one set with 'tag'

```pdx
ic_ratio = {
    tag = GER
    ratio > 0.5
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: fuel_ratio（Trigger）；energy_ratio（Trigger）；strength_ratio（Trigger）；stockpile_ratio（Trigger）；has_cavalry_ratio（Trigger）；conscription_ratio（Trigger）；has_artillery_ratio（Trigger）；naval_strength_ratio（Trigger）

---

## ideology_support_trigger

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if the current scope has the specified ideology above the specified amount.

Usage: <Ideology> < <float>

Supported Ideologies: democratic, communism, fascism, neutrality.

```pdx
fascism > 0.5
democratic > party_popularity@communism
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: meta_trigger（Trigger）；hidden_trigger（Trigger）；building_count_trigger（Trigger）；custom_trigger_tooltip（Trigger）；resource_count_trigger（Trigger）；has_ideology（Trigger）；has_ideology_group（Trigger）；has_country_leader_ideology（Trigger）

---

## if

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

if_, CIfTrigger, A conditional trigger

```pdx
if = { limit = { <triggers> } <trigger> }
```

Source: Triggers Documentation

**相关条目**: if（Effect）

---

## impassable

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: any

checks if a state is impassable

```pdx
impassable = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

---

## intel_level_over

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Compare the absolute, percentage based, intel level the scoped country has over

the specified one:

```pdx
GER = {
	# is true if all predicates are satisfied
	intel_level_over = {
		target = POL
		civilian_intel > 0.5  # GER has more than 50% civ. intel over POL
		army_intel = 0  # GER has no army intel over POL
		navy_intel > 0  # GER has at least some navy intel over POL
		# airforce_intel is not specified and thus ignored in the comparison

		# NOTE: since we are comparing the intel level of a country over another,
		# checking for values less than 0 does not make sense
		# NOTE: since we are comparing percentages, using values greater than 1
		# does not make sense.
	}
}
```

Source: Triggers Documentation

**相关条目**: enemy_intel_network_gain_factor_over_occupied_tag（Modifier）；enemy_operative_detection_chance_over_occupied_tag（Modifier）；enemy_operative_detection_chance_factor_over_occupied_tag（Modifier）；compare_intel_with（Trigger）；num_fake_intel_divisions（Trigger）；estimated_intel_max_armor（Trigger）；estimated_intel_max_piercing（Trigger）；add_intel（Effect）

---

## is_active_decryption_bonuses_enabled

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

checks if the country activated their active cipher decryption bonuses. Example is_active_decryption_bonuses_enabled = GER

Source: Triggers Documentation

**相关条目**: air_ace_bonuses_factor（Modifier）；crypto_department_enabled（Modifier）；has_active_rule（Trigger）；has_active_mission（Trigger）；is_active_scientist（Trigger）；all_active_scientist（Trigger）；any_active_scientist（Trigger）；has_active_resistance（Trigger）

---

## is_active_scientist

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: any

Checks if the scientist of the character in scope is assigned to a project

```pdx
is_scientist_active = <bool>
```

ex:

```pdx
my_character = {
	is_scientist_active = yes
	is_scientist_active = no
}
```

Source: Triggers Documentation

**相关条目**: all_active_scientist（Trigger）；any_active_scientist（Trigger）；every_active_scientist（Effect）；random_active_scientist（Effect）；has_active_rule（Trigger）；has_active_mission（Trigger）；has_active_resistance（Trigger）；has_mio_policy_active（Trigger）

---

## is_advisor

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
is_advisor = yes/no
```

Checks if the current character is an advisor

Source: Triggers Documentation

**相关条目**: has_advisor_role（Trigger）；is_hired_as_advisor（Trigger）；advisor_can_be_fired（Trigger）；is_political_advisor（Trigger）；advisor_desc（Localization Formatter）；activate_advisor（Effect）；add_advisor_role（Effect）；political_advisor（Dynamic Variable）

---

## is_ai

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if country is AI controlled.

```pdx
is_ai = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

---

## is_air_chief

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
_is_air_chief = yes/no
```

Checks if the character in scope is hired as an air chief

Source: Triggers Documentation

**相关条目**: air_chief（Dynamic Variable）；is_army_chief（Trigger）；is_navy_chief（Trigger）；army_chief（Dynamic Variable）；navy_chief（Dynamic Variable）；has_air_ledger（Trigger）；has_air_experience（Trigger）；is_fighting_air_units（Trigger）

---

## is_ally_with

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

checks if a country is ally with another country. will check if two countries are same/in same faction/has subject master relation

Example:

```pdx
is_ally_with = ITA
```

Source: Triggers Documentation

**相关条目**: ai_attitude_wants_ally（Dynamic Variable）；ai_get_ally_desire_factor（Modifier）；ai_call_ally_desire_factor（Modifier）；ai_join_ally_desire_factor（Modifier）；ai_strategy_dont_defend_ally_borders（Dynamic Variable）；ai_strategy_force_defend_ally_borders（Dynamic Variable）；has_war_with（Trigger）；has_truce_with（Trigger）

---

## is_amphibious_invasion

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check if combat is at night

```pdx
is_amphibious_invasion = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: amphibious_invasion（Modifier）；amphibious_invasion_against（Modifier）；amphibious_invasion_defence（Modifier）；total_equipment_produced_amphibious（Dynamic Variable）；has_naval_invasion_against_state（Trigger）；invasion_preparation（Modifier）；air_invasion_plan_cap（Modifier）；air_invasion_prep_days（Modifier）

---

## is_army_chief

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
is_army_chief = yes/no
```

Checks if the character in scope is hired as an army chief

Source: Triggers Documentation

**相关条目**: army_chief（Dynamic Variable）；is_air_chief（Trigger）；is_navy_chief（Trigger）；air_chief（Dynamic Variable）；navy_chief（Dynamic Variable）；has_army_size（Trigger）；is_army_leader（Trigger）；all_army_leader（Trigger）

---

## is_army_leader

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
is_army_leader = yes/no
```

Checks if the current character is a army leader

Source: Triggers Documentation

**相关条目**: all_army_leader（Trigger）；any_army_leader（Trigger）；every_army_leader（Effect）；random_army_leader（Effect）；army_leader_cost_factor（Modifier）；army_leader_start_level（Modifier）；global_every_army_leader（Effect）；assign_army_leader_cp_cost（Modifier）

---

## is_assigned

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
is_assigned = yes/no
```

Checks if the current unit leader is assigned to command an army/navy

Source: Triggers Documentation

**相关条目**: is_mio_assigned_to_task（Trigger）；num_assigned_traits（Dynamic Variable）；number_of_currently_assigned_tasks（Dynamic Variable）

---

## is_attacker

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check if attacker side in combat

```pdx
is_attacker = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

---

## is_border_conflict

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: any

checks if a state is in border conflict

```pdx
is_border_conflict = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_border_war（Trigger）；has_border_war（Trigger）；has_border_war_with（Trigger）；has_border_war_between（Trigger）；divisions_in_border_state（Trigger）；set_border_war（Effect）；start_border_war（Effect）；cancel_border_war（Effect）

---

## is_border_war

> 路径: Triggers
> **支持作用域**: CharacterCombatant
> **支持目标**: any

Checks if a the combatant or leader has a border war

```pdx
is_border_war = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_border_war（Trigger）；has_border_war_with（Trigger）；has_border_war_between（Trigger）；set_border_war（Effect）；start_border_war（Effect）；cancel_border_war（Effect）；finalize_border_war（Effect）；set_border_war_data（Effect）

---

## is_capital

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: none

Is scope state a capital. 169 = { is_capital = yes }

```pdx
is_capital = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: capital（Dynamic Variable）；set_capital（Effect）；navy_capital_ship_attack_factor（Modifier）；navy_capital_ship_defence_factor（Modifier）；total_equipment_produced_capital_ship（Dynamic Variable）；navy_capital_ship_attack_factor_against（Modifier）；navy_capital_ship_defence_factor_against（Modifier）

---

## is_character

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

Checks whether the character in scope matches the character in input

```pdx
is_character = POL_test_character
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: all_character（Trigger）；any_character（Trigger）；has_character（Trigger）；is_character_slot（Trigger）；has_character_flag（Trigger）；Character（Localization Object）；character_name（Localization Formatter）；every_character（Effect）

---

## is_character_slot

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

alias of has_advisor_role

```pdx
is_character_slot = political_advisor
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: operative_slot（Modifier）；add_research_slot（Effect）；add_faction_goal_slot（Effect）；new_operative_slot_bonus（Modifier）；is_character（Trigger）；all_character（Trigger）；any_character（Trigger）；has_character（Trigger）

---

## is_claimed_by

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if state is claimed by country

```pdx
is_claimed_by = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: pc_is_state_claimed（Trigger）；pc_is_state_claimed_by（Trigger）；pc_is_state_claimed_and_taken_by（Trigger）

---

## is_coastal

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: none

check if state is coastal

```pdx
is_coastal = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: coastal_bunker_effectiveness_factor（Modifier）

---

## is_controlled_by

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if state is controlled by

```pdx
is_controlled_by = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: all_controlled_state（Trigger）；any_controlled_state（Trigger）；is_fully_controlled_by（Trigger）；num_of_controlled_states（Trigger）；is_owned_and_controlled_by（Trigger）；num_of_controlled_factories（Trigger）；controlled_states（Dynamic Variable）

---

## is_core_of

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if state is core of country

```pdx
is_core_of = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: all_core_state（Trigger）；any_core_state（Trigger）；core_compliance（Trigger）；core_resistance（Trigger）；any_country_with_core（Trigger）；has_core_occupation_modifier（Trigger）；add_core_of（Effect）；core_states（Dynamic Variable）

---

## is_corps_commander

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
is_corps_commander = yes/no
```

Checks if the current character is a corps commander

Source: Triggers Documentation

**相关条目**: create_corps_commander（Effect）；add_corps_commander_role（Effect）；max_commander_army_size（Modifier）；add_naval_commander_role（Effect）；reseed_division_commander（Effect）；add_divisional_commander_xp（Effect）；female_divisional_commander_chance（Modifier）

---

## is_country_leader

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
is_country_leader = yes/no
```

Checks if the current character is a country leader

Source: Triggers Documentation

**相关条目**: has_country_leader（Trigger）；can_be_country_leader（Trigger）；has_country_leader_ideology（Trigger）；has_country_leader_with_trait（Trigger）；country_leader（Dynamic Variable）；country_leader_desc（Localization Formatter）；kill_country_leader（Effect）；create_country_leader（Effect）

---

## is_cryptology_department_active

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

has country an active cryptology department

```pdx
is_cryptology_department_active = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: cryptology_defense_level（Dynamic Variable）；crypto_department_enabled（Modifier）；has_active_rule（Trigger）；has_active_mission（Trigger）；is_active_scientist（Trigger）；all_active_scientist（Trigger）；any_active_scientist（Trigger）；has_active_resistance（Trigger）

---

## is_debug

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

returns true if game is in debug mode (launched with -debug argument)

```pdx
is_debug = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: debug_math_expr（Trigger）

---

## is_decrypting

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

checks if is currently decrypting a cipher. Example is_decrypting = GER

Source: Triggers Documentation

---

## is_defender

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check if defender side in combat

```pdx
is_defender = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

---

## is_demilitarized_zone

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: any

checks if a state is a demilitarized zone

```pdx
is_demilitarized_zone = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: set_demilitarized_zone（Effect）；pc_does_state_stack_demilitarized（Trigger）

---

## is_dynamic_country

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

returns true if the country is a dynamic country (tag is D01-D50)

```pdx
is_dynamic_country = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: create_dynamic_country（Effect）；reserve_dynamic_country（Effect）；has_dynamic_modifier（Trigger）；add_dynamic_modifier（Effect）；remove_dynamic_modifier（Effect）；force_update_dynamic_modifier（Effect）；all_country（Trigger）；any_country（Trigger）

---

## is_embargoed_by

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if embargoed by specified country

```pdx
is_embargoed_by = USA
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

---

## is_embargoing

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if country is embargoing specified country

```pdx
is_embargoing = CUB
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

---

## is_exile_host

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks if scope country is hosting an exile. is_exile_host = yes

```pdx
is_exile_host = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: host（Dynamic Variable）；is_hosting_exile（Trigger）；is_government_in_exile（Trigger）；end_exile（Effect）；remove_exile_tag（Effect）；exile_manpower_factor（Modifier）

---

## is_exiled_in

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if scope country is a government in exile in target tag. is_exiled_in = ENG

```pdx
is_exiled_in = POL
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_exiled_leader（Trigger）；is_exiled_leader_from（Trigger）；become_exiled_in（Effect）；exiled_divisions_attack_factor（Modifier）；exiled_divisions_defense_factor（Modifier）；exiled_government_weekly_manpower（Modifier）；own_exiled_divisions_attack_factor（Modifier）；own_exiled_divisions_defense_factor（Modifier）

---

## is_exiled_leader

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

Checks if scope leader is from an exiled government. is_exiled_leader = yes

```pdx
is_exiled_leader = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_exiled_leader_from（Trigger）；is_exiled_in（Trigger）；become_exiled_in（Effect）；exiled_divisions_attack_factor（Modifier）；exiled_divisions_defense_factor（Modifier）；exiled_government_weekly_manpower（Modifier）；own_exiled_divisions_attack_factor（Modifier）；own_exiled_divisions_defense_factor（Modifier）

---

## is_exiled_leader_from

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if scope leader is from specified exiled government. is_exiled_leader_from = FRA

```pdx
is_exiled_leader_from = POL
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_exiled_leader（Trigger）；is_exiled_in（Trigger）；become_exiled_in（Effect）；exiled_divisions_attack_factor（Modifier）；exiled_divisions_defense_factor（Modifier）；exiled_government_weekly_manpower（Modifier）；own_exiled_divisions_attack_factor（Modifier）；own_exiled_divisions_defense_factor（Modifier）

---

## is_faction_leader

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if country leads a faction

```pdx
is_faction_leader = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: faction_leader（Dynamic Variable）；set_faction_leader（Effect）；is_in_faction（Trigger）；has_faction_goal（Trigger）；is_in_faction_with（Trigger）；num_faction_members（Trigger）；has_faction_template（Trigger）；faction_upgrade_level（Trigger）

---

## is_female

> 路径: Triggers
> **支持作用域**: CountryCharacterAce
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

checks if scoped unit leader, ace or country is female

```pdx
is_female = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: female_random_admiral_chance（Modifier）；female_random_operative_chance（Modifier）；female_random_scientist_chance（Modifier）；female_random_army_leader_chance（Modifier）；female_divisional_commander_chance（Modifier）；female_random_country_leader_chance（Modifier）

---

## is_field_marshal

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
is_field_marshal = yes/no
```

Checks if the current unit leader is a field marshall

Source: Triggers Documentation

**相关条目**: create_field_marshal（Effect）；add_field_marshal_role（Effect）；field_officer_promotion_penalty（Modifier）

---

## is_fighting_air_units

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check if side is fighting air units

```pdx
is_fighting_air_units = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_fighting_in_terrain（Trigger）；is_fighting_in_weather（Trigger）；fighting_army_strength_ratio（Trigger）；num_units（Trigger）；damage_units（Effect）；delete_units（Effect）；supply_units（Effect）

---

## is_fighting_in_terrain

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check what terrain is in combat

```pdx
is_fighting_in_terrain = desert
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_fighting_air_units（Trigger）；is_fighting_in_weather（Trigger）；fighting_army_strength_ratio（Trigger）；has_terrain（Trigger）；state_and_terrain_strategic_value（Trigger）；Terrain（Localization Object）；num_terrain_traits（Dynamic Variable）；sum_unit_terrain_modifier（Dynamic Variable）

---

## is_fighting_in_weather

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks the weather on a combat

Example:

```pdx
# true if weather is artic water
is_fighting_in_weather = artic_water
```

```pdx
# true if weather is either artic_water or snow
is_fighting_in_weather = { artic_water snow }
```

Source: Triggers Documentation

**相关条目**: is_fighting_air_units（Trigger）；is_fighting_in_terrain（Trigger）；fighting_army_strength_ratio（Trigger）；randomize_weather（Effect）；air_weather_penalty（Modifier）；navy_weather_penalty（Modifier）

---

## is_fully_controlled_by

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if state is fully controlled by specified tag

```pdx
is_fully_controlled_by = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_fully_decrypted（Trigger）；is_controlled_by（Trigger）；all_controlled_state（Trigger）；any_controlled_state（Trigger）；num_of_controlled_states（Trigger）；is_owned_and_controlled_by（Trigger）；num_of_controlled_factories（Trigger）；controlled_states（Dynamic Variable）

---

## is_fully_decrypted

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

checks if fully decrypted a cipher. Example is_fully_decrypted = GER

Source: Triggers Documentation

**相关条目**: is_fully_controlled_by（Trigger）

---

## is_general_captured

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

Checks if the scoped unit leader (general) is captured (by any country)

### Examples

```pdx
my_character = {
	is_general_captured = yes
}
```

Source: Triggers Documentation

**相关条目**: has_any_captured_general（Trigger）；has_any_general_captured_by（Trigger）；promote_officer_to_general（Effect）；can_be_captured（Trigger）；is_operative_captured（Trigger）；has_captured_operative（Trigger）；release_captured_generals_from（Effect）

---

## is_government_in_exile

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks if scope country an exiled government. is_government_in_exile = yes

```pdx
is_government_in_exile = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_government（Trigger）；pc_is_forced_government（Trigger）；pc_is_forced_government_by（Trigger）；pc_is_forced_government_to（Trigger）；is_exile_host（Trigger）；is_hosting_exile（Trigger）；exiled_government_weekly_manpower（Modifier）；end_exile（Effect）

---

## is_guaranteed_by

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if guaranteed by specified country

```pdx
is_guaranteed_by = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_guaranteed（Trigger）；all_guaranteed_country（Trigger）；any_guaranteed_country（Trigger）

---

## is_high_command

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
_is_high_command_ = yes/no
```

Checks if the character in scope is hired as high command

Source: Triggers Documentation

**相关条目**: high_command（Dynamic Variable）；command_power（Trigger）；command_power_daily（Trigger）；add_command_power（Effect）；max_command_power（Modifier）；command_power_gain（Modifier）

---

## is_hired_as_advisor

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
is_hired_as_advisor = yes/no
```

Checks if the current character has at least one advisor role for which they are hired

Source: Triggers Documentation

**相关条目**: not_already_hired_except_as（Trigger）；is_advisor（Trigger）；has_advisor_role（Trigger）；advisor_can_be_fired（Trigger）；is_political_advisor（Trigger）；advisor_desc（Localization Formatter）；activate_advisor（Effect）；add_advisor_role（Effect）

---

## is_historical_focus_on

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

check if the historical focus is active

```pdx
is_historical_focus_on = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: focus_progress（Trigger）；has_focus_tree（Trigger）；has_completed_focus（Trigger）；has_shine_effect_on_focus（Trigger）；load_focus_tree（Effect）；ai_focus_naval_factor（Modifier）；unlock_national_focus（Effect）；activate_shine_on_focus（Effect）

---

## is_hosting_exile

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if scope country is hosting target tag as an exile. is_hosting_exile = FRA

```pdx
is_hosting_exile = POL
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_exile_host（Trigger）；is_government_in_exile（Trigger）；end_exile（Effect）；remove_exile_tag（Effect）；exile_manpower_factor（Modifier）

---

## is_in_array

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Checks if an element is in array

Example:

```pdx
is_in_array = {
	array = array_name
	value = 42
}
```

```pdx
#shorter usage: is_in_array = { array_name = 42 }
```

Source: Triggers Documentation

**相关条目**: clear_temp_array（Trigger）；add_to_temp_array（Trigger）；resize_temp_array（Trigger）；find_lowest_in_array（Trigger）；find_highest_in_array（Trigger）；remove_from_temp_array（Trigger）；clear_array（Effect）；add_to_array（Effect）

---

## is_in_faction

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if member of any faction

```pdx
is_in_faction = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_faction_goal（Trigger）；is_faction_leader（Trigger）；is_in_faction_with（Trigger）；num_faction_members（Trigger）；has_faction_template（Trigger）；faction_upgrade_level（Trigger）；faction_influence_rank（Trigger）；faction_influence_ratio（Trigger）

---

## is_in_faction_with

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if member of same faction as specified country

```pdx
is_in_faction_with = GER
is_in_faction_with = var:country
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: compare_ideology_with_faction（Trigger）；has_war_with（Trigger）；is_ally_with（Trigger）；has_truce_with（Trigger）；war_length_with（Trigger）；compare_intel_with（Trigger）；has_war_with_major（Trigger）；has_border_war_with（Trigger）

---

## is_in_home_area

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: any

Checks if the first province in the state is connected to the capital of its owner

```pdx
is_in_home_area = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: any_home_area_neighbor_country（Trigger）；area（Trigger）；ships_in_area（Trigger）；air_home_defence_factor（Modifier）

---

## is_in_peace_conference

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if the country is currently in a peaceconference

```pdx
is_in_peace_conference = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: start_peace_conference（Effect）；white_peace（Effect）；peace_score_ratio_transferred_to_players（Modifier）；peace_score_ratio_transferred_to_overlord（Modifier）

---

## is_in_state

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: THISROOTPREVFROMCAPITAL

Checks if the character is in a specific state.

Works for deployed generals (HQ location), scientists (facility location including faction programs), and operatives (mission location).

### Example

```pdx
# Check if a general is in a specific state
any_unit_leader = {
	is_in_state = 64 # Brandenburg
}
```

```pdx
# Check if any scientist is in the capital
every_character = {
	limit = { is_active_scientist = yes }
	is_in_state = root.capital
}
```

Source: Triggers Documentation

**相关条目**: state（Trigger）；all_state（Trigger）；any_state（Trigger）；owns_state（Trigger）；any_state_in（Trigger）；any_state_of（Trigger）；all_core_state（Trigger）；any_core_state（Trigger）

---

## is_in_tech_sharing_group

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if country is member specified technology sharing group.

Example:

```pdx
is_in_technology_sharing_group = commonwealth_research
```

Source: Triggers Documentation

**相关条目**: add_to_tech_sharing_group（Effect）；remove_from_tech_sharing_group（Effect）；num_tech_sharing_groups（Trigger）；modify_tech_sharing_bonus（Effect）；has_ideology_group（Trigger）；is_leading_army_group（Trigger）；is_leading_volunteer_group（Trigger）

---

## is_ironman

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Check if current game is ironman.

```pdx
is_ironman = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

---

## is_island_state

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: any

return true if the state is composed exclusively of one-province-islands.

More precisly, all provinces in the state have no land neighbor.

Or if they do they are connected by a strait.

(cf. is_one_state_island for checking if the state itself is an island)

ex:

```pdx
145 = {
	is_island_state = yes
	is_island_state = no
}
```

Source: Triggers Documentation

**相关条目**: is_one_state_island（Trigger）；state（Trigger）；all_state（Trigger）；any_state（Trigger）；owns_state（Trigger）；is_in_state（Trigger）；any_state_in（Trigger）；any_state_of（Trigger）

---

## is_justifying_wargoal_against

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if country is justifying a wargoal against the target.

Example:

```pdx
ENG = { is_justifying_wargoal_against = GER }
```

Source: Triggers Documentation

**相关条目**: has_wargoal_against（Trigger）；has_war_with_wargoal_against（Trigger）；generate_wargoal_tension_against（Modifier）；create_wargoal（Effect）；remove_wargoal（Effect）；generate_wargoal_tension（Modifier）；has_naval_invasion_against_state（Trigger）；attack_bonus_against（Modifier）

---

## is_leader_visible

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks if the leader is visible to its owner (is_visible trigger in the leader's script)

Source: Triggers Documentation

**相关条目**: is_mio_visible（Trigger）；is_army_leader（Trigger）；is_navy_leader（Trigger）；is_unit_leader（Trigger）；all_army_leader（Trigger）；all_navy_leader（Trigger）；all_unit_leader（Trigger）；any_army_leader（Trigger）

---

## is_leading_army

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
is_leading_army = yes/no
```

Checks if the current unit leader is leading a single army (not army group)

Source: Triggers Documentation

**相关条目**: is_leading_army_group（Trigger）；is_leading_army_in_province（Trigger）；is_leading_volunteer_group（Trigger）；is_leading_volunteer_group_with_original_country（Trigger）；has_army_size（Trigger）；is_army_chief（Trigger）；is_army_leader（Trigger）；all_army_leader（Trigger）

---

## is_leading_army_group

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
is_leading_army_group = yes/no
```

Checks if the current unit leader is leading an army group (not single army)

Source: Triggers Documentation

**相关条目**: is_leading_volunteer_group（Trigger）；is_leading_volunteer_group_with_original_country（Trigger）；is_leading_army（Trigger）；is_leading_army_in_province（Trigger）；max_army_group_size（Modifier）；has_ideology_group（Trigger）；is_in_tech_sharing_group（Trigger）；has_orders_group（Dynamic Variable）

---

## is_leading_army_in_province

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

is_leading_army_in_province = province_id # checks if the current unit leader is leading an army that has any division in a specific province. Block form { province = X include_field_marshal = yes } also counts a field marshal whose subordinate generals have a division in the province

```pdx
is_leading_army_in_province = 1234
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_leading_army（Trigger）；is_leading_army_group（Trigger）；is_leading_volunteer_group（Trigger）；is_leading_volunteer_group_with_original_country（Trigger）；province_vp（Trigger）；controls_province（Trigger）；any_province_building_level（Trigger）；Province（Localization Object）

---

## is_leading_volunteer_group

> 路径: Triggers
> **支持作用域**: CharacterCombatant
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

```pdx
is_leading_volunteer_group = FRA
```

Source: Triggers Documentation

**相关条目**: is_leading_volunteer_group_with_original_country（Trigger）；is_leading_army_group（Trigger）；is_leading_army（Trigger）；is_leading_army_in_province（Trigger）；air_volunteer_cap（Modifier）；send_volunteer_size（Modifier）；send_volunteer_factor（Modifier）；send_volunteer_divisions_required（Modifier）

---

## is_leading_volunteer_group_with_original_country

> 路径: Triggers
> **支持作用域**: CharacterCombatant
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

```pdx
is_leading_volunteer_group_with_original_country = FRA
```

Source: Triggers Documentation

**相关条目**: is_leading_volunteer_group（Trigger）；all_country_with_original_tag（Trigger）；any_country_with_original_tag（Trigger）；any_country_with_original_tag_of（Trigger）；any_other_country_with_original_tag_of（Trigger）；every_country_with_original_tag（Effect）；random_country_with_original_tag（Effect）；is_leading_army_group（Trigger）

---

## is_lend_leasing

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

is lend-leasing country

```pdx
is_lend_leasing = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: lend_lease_tension（Modifier）；lend_lease_tension_with_overlord（Modifier）

---

## is_licensing_any_to

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Current country is licensing something to target country

Example:

```pdx
is_licensing_any_to = ENG
```

Source: Triggers Documentation

**相关条目**: is_licensing_to（Trigger）

---

## is_licensing_to

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Country is licensing specific equipment to target. License is active

Example:

```pdx
is_licensing_to = {
	target = TAG # licensing to this country
	#if archetype is specified equipment should not be specified
	archetype = light_tank_chassis #any light tank chassis license
	equipment = { # classical equipment reference
		type = light_tank_equipment_2
		version = 0 # optional: omit to match any version of the type
	}
}
```

Source: Triggers Documentation

**相关条目**: is_licensing_any_to（Trigger）

---

## is_major

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if country is a major

```pdx
is_major = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_war_with_major（Trigger）；set_major（Effect）；army_attack_against_major_factor（Modifier）；army_defence_against_major_factor（Modifier）；army_breakthrough_against_major_factor（Modifier）；justify_war_goal_when_in_major_war_time（Modifier）

---

## is_military_industrial_organization

> 路径: Triggers
> **支持作用域**: Industrial Org
> **支持目标**: none

Checks if the Military Industrial Organisation in scope matches the input token

ex:

```pdx
var:my_mio_var = {
	is_military_industrial_organization = my_mio_token
}
```

Source: Triggers Documentation

**相关条目**: all_military_industrial_organization（Trigger）；any_military_industrial_organization（Trigger）；has_military_industrial_organization（Trigger）；every_military_industrial_organization（Effect）；random_military_industrial_organization（Effect）；military_industrial_organization_funds_gain（Modifier）；military_industrial_organization_policy_cost（Modifier）；military_industrial_organization_task_capacity（Modifier）

---

## is_mio_assigned_to_task

> 路径: Triggers
> **支持作用域**: Industrial Org
> **支持目标**: none

Checks if the Military Industrial Organisation in scope is assigned to at least 1 task.

ex:

```pdx
mio:my_mio = {
	is_mio_assigned_to_task = yes
	is_mio_assigned_to_task = no
}
```

Source: Triggers Documentation

**相关条目**: add_mio_task_capacity（Effect）；set_mio_task_capacity（Effect）；is_assigned（Trigger）；num_assigned_traits（Dynamic Variable）；number_of_currently_assigned_tasks（Dynamic Variable）；max_task_capacity（Dynamic Variable）；military_industrial_organization_task_capacity（Modifier）；has_mio_flag（Trigger）

---

## is_mio_available

> 路径: Triggers
> **支持作用域**: Industrial Org
> **支持目标**: none

Checks if the available AND visible triggers in the Military Industrial Organisation in scope return true.

ex:

```pdx
mio:my_mio = {
	is_mio_available = yes
	is_mio_available = no
}
```

Source: Triggers Documentation

**相关条目**: is_mio_trait_available（Trigger）；has_available_idea_with_traits（Trigger）；num_of_available_naval_factories（Trigger）；num_of_available_civilian_factories（Trigger）；num_of_available_military_factories（Trigger）；num_of_civilian_factories_available_for_projects（Trigger）；max_available_manpower（Dynamic Variable）；max_available_manpower_k（Dynamic Variable）

---

## is_mio_trait_available

> 路径: Triggers
> **支持作用域**: Industrial Org
> **支持目标**: none

Checks if the Military Industrial Organisation in scope has a trait matching the input token, which is also available.

ex:

```pdx
mio:my_mio = {
	is_mio_trait_available = my_trait_token
	is_mio_trait_available = {
		trait = my_trait_token
		check_mio_parent_completed = no # Optional, yes by default
		check_mio_mutually_exclusive = no # Optional, yes by default
	}
}
```

Source: Triggers Documentation

**相关条目**: is_mio_available（Trigger）；has_mio_trait（Trigger）；is_mio_trait_completed（Trigger）；complete_mio_trait（Effect）；unlock_mio_trait_tooltip（Effect）；has_available_idea_with_traits（Trigger）；num_of_available_naval_factories（Trigger）；num_of_available_civilian_factories（Trigger）

---

## is_mio_trait_completed

> 路径: Triggers
> **支持作用域**: Industrial Org
> **支持目标**: none

Checks if the Military Industrial Organisation in scope has a trait matching the input token, which is also completed.

ex:

```pdx
mio:my_mio = {
	is_mio_trait_completed = my_trait_token
	is_mio_trait_completed = {
		trait = my_trait_token
	}
}
```

Source: Triggers Documentation

**相关条目**: has_mio_number_of_completed_traits（Trigger）；has_mio_trait（Trigger）；is_mio_trait_available（Trigger）；complete_mio_trait（Effect）；unlock_mio_trait_tooltip（Effect）；has_completed_goal（Trigger）；has_completed_focus（Trigger）；has_completed_track（Trigger）

---

## is_mio_visible

> 路径: Triggers
> **支持作用域**: Industrial Org
> **支持目标**: none

Checks if the visible trigger in the Military Industrial Organisation in scope returns true.

ex:

```pdx
mio:my_mio = {
	is_mio_visible = yes
	is_mio_visible = no
}
```

Source: Triggers Documentation

**相关条目**: is_leader_visible（Trigger）；has_mio_flag（Trigger）；has_mio_size（Trigger）；has_mio_trait（Trigger）；has_mio_policy（Trigger）；is_mio_available（Trigger）；has_mio_policy_active（Trigger）；has_mio_equipment_type（Trigger）

---

## is_navy_chief

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
_is_navy_chief_ = yes/no
```

Checks if the character in scope is hired as a navy chief

Source: Triggers Documentation

**相关条目**: navy_chief（Dynamic Variable）；is_air_chief（Trigger）；is_army_chief（Trigger）；air_chief（Dynamic Variable）；army_chief（Dynamic Variable）；has_navy_size（Trigger）；is_navy_leader（Trigger）；all_navy_leader（Trigger）

---

## is_navy_leader

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
is_navy_leader = yes/no
```

Checks if the current character is a navy leader

Source: Triggers Documentation

**相关条目**: all_navy_leader（Trigger）；any_navy_leader（Trigger）；every_navy_leader（Effect）；create_navy_leader（Effect）；random_navy_leader（Effect）；navy_leader_cost_factor（Modifier）；navy_leader_start_level（Modifier）；assign_navy_leader_cp_cost（Modifier）

---

## is_neighbor_of

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if neighbor ( controlled territory ) with specified country

```pdx
is_neighbor_of = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: all_neighbor_state（Trigger）；any_neighbor_state（Trigger）；all_neighbor_country（Trigger）；any_neighbor_country（Trigger）；is_owner_neighbor_of（Trigger）；any_home_area_neighbor_country（Trigger）；every_neighbor_state（Effect）；random_neighbor_state（Effect）

---

## is_on_continent

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: none

is state located on continent

```pdx
is_on_continent = europe
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_on_same_continent_as（Trigger）

---

## is_on_same_continent_as

> 路径: Triggers
> **支持作用域**: StateCountry
> **支持目标**: any

Checks if the scope state is on the same continent as the given state.

The capital state is used for given country tag.

Example 1:

```pdx
FROM = {
	is_on_same_continent_as = 111
}
```

Example 2:

```pdx
GER = {
	is_on_same_continent_as = ITA
}
```

Source: Triggers Documentation

**相关条目**: is_on_continent（Trigger）；pc_is_on_same_side_as（Trigger）；opinion_gain_monthly_same_ideology（Modifier）；opinion_gain_monthly_same_ideology_factor（Modifier）

---

## is_one_state_island

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: any

return true if the state is a one-state-island.

More precisely, all provinces in the state have no land neighbor.

Or if they do they are connected by a strait or the neighbor is inside the state.

ex:

```pdx
145 = {
	is_one_state_island = yes
	is_one_state_island = no
}
```

Source: Triggers Documentation

**相关条目**: is_island_state（Trigger）；state（Trigger）；all_state（Trigger）；any_state（Trigger）；owns_state（Trigger）；is_in_state（Trigger）；any_state_in（Trigger）；any_state_of（Trigger）

---

## is_operation_type

> 路径: Triggers
> **支持作用域**: Operation
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

checks the type of operation

Source: Triggers Documentation

**相关条目**: operation_type（Dynamic Variable）；has_unit_type（Trigger）；has_mio_equipment_type（Trigger）；num_ships_with_type（Dynamic Variable）；num_units_with_type（Dynamic Variable）；num_armies_with_type（Dynamic Variable）；num_battalions_with_type（Dynamic Variable）

---

## is_operative

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
is_operative = yes/no
```

Checks if the current character is an operative

Source: Triggers Documentation

**相关条目**: num_operative_slots（Trigger）；all_operative_leader（Trigger）；any_operative_leader（Trigger）；is_operative_captured（Trigger）；has_captured_operative（Trigger）；num_free_operative_slots（Trigger）；operative_leader_mission（Trigger）；operative_leader_operation（Trigger）

---

## is_operative_captured

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

Checks whether the operative has the matching captured status

```pdx
is_operative_captured = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_captured_operative（Trigger）；can_be_captured（Trigger）；is_general_captured（Trigger）；has_any_captured_general（Trigger）；has_any_general_captured_by（Trigger）；release_captured_generals_from（Effect）；is_operative（Trigger）；num_operative_slots（Trigger）

---

## is_owned_and_controlled_by

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if state is owned by

```pdx
is_owned_and_controlled_by = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: owned_controlled_states（Dynamic Variable）；num_owned_controlled_states（Dynamic Variable）；random_owned_controlled_state（Effect）；is_owned_by（Trigger）；all_owned_state（Trigger）；any_owned_state（Trigger）；num_of_owned_factories（Trigger）；num_owned_neighbour_states（Trigger）

---

## is_owned_by

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if state is owned by

```pdx
is_owned_by = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: all_owned_state（Trigger）；any_owned_state（Trigger）；num_of_owned_factories（Trigger）；is_owned_and_controlled_by（Trigger）；num_owned_neighbour_states（Trigger）；owned_states（Dynamic Variable）；neighbors_owned（Dynamic Variable）

---

## is_owner_neighbor_of

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if neighbor ( owned territory ) with specified country

```pdx
is_owner_neighbor_of = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_contested_owner（Trigger）；is_neighbor_of（Trigger）；all_neighbor_state（Trigger）；any_neighbor_state（Trigger）；all_neighbor_country（Trigger）；any_neighbor_country（Trigger）；any_home_area_neighbor_country（Trigger）；owner（Dynamic Variable）

---

## is_political_advisor

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
is_political_advisor = yes/no
```

Checks if the character in scope is hired as a political advisor

Source: Triggers Documentation

**相关条目**: political_advisor（Dynamic Variable）；has_political_power（Trigger）；political_power_daily（Trigger）；political_power_growth（Trigger）；is_advisor（Trigger）；has_advisor_role（Trigger）；is_hired_as_advisor（Trigger）；advisor_can_be_fired（Trigger）

---

## is_power_balance_in_range

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

checks if current value power balance is within a certain range

Example:

```pdx
is_power_balance_in_range = {
	id = power_balance_id
	range = power_balance_range_id
}
```

Source: Triggers Documentation

**相关条目**: has_power_balance（Trigger）；power_balance_value（Trigger）；has_any_power_balance（Trigger）；has_power_balance_modifier（Trigger）；power_balance_daily_change（Trigger）；power_balance_weekly_change（Trigger）；is_power_balance_side_active（Trigger）；set_power_balance（Effect）

---

## is_power_balance_side_active

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

checks if specified side is currently active

Example:

```pdx
is_power_balance_side_active = {
	id = power_balance_id
	side = side_id
}
```

Source: Triggers Documentation

**相关条目**: has_power_balance（Trigger）；power_balance_value（Trigger）；has_any_power_balance（Trigger）；is_power_balance_in_range（Trigger）；has_power_balance_modifier（Trigger）；power_balance_daily_change（Trigger）；power_balance_weekly_change（Trigger）；set_power_balance（Effect）

---

## is_preparing_operation

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

checks if preparing a specific operation.

Example:

```pdx
is_preparing_operation = {
	target = ITA
	operation = operation_infiltrate_armed_forces_navy}
```

Source: Triggers Documentation

**相关条目**: is_operation_type（Trigger）；has_operation_token（Trigger）；is_running_operation（Trigger）；operative_leader_operation（Trigger）；has_finished_collecting_for_operation（Trigger）；Operation（Localization Object）；operation_cost（Modifier）；operation_type（Dynamic Variable）

---

## is_promoted_from_unit

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

Checks if a unit leader was promoted from a unit (division or ship).

### Example

```pdx
any_unit_leader = {
	is_promoted_from_unit = yes
}
```

Source: Triggers Documentation

**相关条目**: add_random_valid_trait_from_unit（Effect）；has_attache_from（Trigger）；is_exiled_leader_from（Trigger）；remove_from_temp_array（Trigger）；has_volunteers_amount_from（Trigger）；subtract_from_temp_variable（Trigger）；change_tag_from（Effect）；remove_from_array（Effect）

---

## is_puppet

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks if the country is puppet of any other country

```pdx
is_puppet = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_puppet_of（Trigger）；puppet（Effect）；end_puppet（Effect）；release_puppet（Effect）；puppet_cost_factor（Modifier）；release_puppet_on_controlled（Effect）

---

## is_puppet_of

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if the country is puppet of specified country

```pdx
is_puppet_of = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_puppet（Trigger）；puppet（Effect）；end_puppet（Effect）；release_puppet（Effect）；puppet_cost_factor（Modifier）；release_puppet_on_controlled（Effect）

---

## is_researching_technology

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if the country is currently researching a specific technology.

Example:

```pdx
is_researching_technology = mechanised_infantry
```

Source: Triggers Documentation

**相关条目**: technology（Dynamic Variable）；set_technology（Effect）；inherit_technology（Effect）；mark_technology_tree_layout_dirty（Effect）

---

## is_running_operation

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

checks if running a specific operation. operation can be ommitted to check for any operation

Example:

```pdx
is_running_operation = {
	target = ITA
	operation = operation_infiltrate_armed_forces_navy}
```

Source: Triggers Documentation

**相关条目**: is_operation_type（Trigger）；has_operation_token（Trigger）；is_preparing_operation（Trigger）；operative_leader_operation（Trigger）；has_finished_collecting_for_operation（Trigger）；Operation（Localization Object）；operation_cost（Modifier）；operation_type（Dynamic Variable）

---

## is_scientist_injured

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: any

Checks if the scientist of the character in scope is injured

```pdx
is_scientist_injured = <bool>
```

ex:

```pdx
my_character = {
	is_scientist_active = yes
}
```

Source: Triggers Documentation

**相关条目**: any_scientist（Trigger）；has_scientist_level（Trigger）；is_active_scientist（Trigger）；all_active_scientist（Trigger）；any_active_scientist（Trigger）；has_scientist_specialization（Trigger）；can_assign_supportive_scientist_to_faction（Trigger）；scientist（Dynamic Variable）

---

## is_special_project_being_researched

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if the country in scope is currently researching the special project in input.

ex:

```pdx
SOV = {
	is_special_project_being_researched = sp:my_project
	is_special_project_being_researched = var:my_project_var
	is_special_project_being_researched = PREV # accepts variables and keywords
}
```

Source: Triggers Documentation

**相关条目**: is_special_project_completed（Trigger）；SpecialProject（Localization Object）；complete_special_project（Effect）；special_project_speed_factor（Modifier）；special_project_facility_supply_consumption_factor（Modifier）；num_nukes_being_dropped（Trigger）；num_researched_technologies（Trigger）

---

## is_special_project_completed

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if the country in scope has completed the special project in input.

ex:

```pdx
SOV = {
	is_special_project_completed = sp:my_project
	is_special_project_completed = var:my_project_var
	is_special_project_completed = PREV # accepts variables and keywords
}
```

Source: Triggers Documentation

**相关条目**: is_special_project_being_researched（Trigger）；SpecialProject（Localization Object）；complete_special_project（Effect）；special_project_speed_factor（Modifier）；special_project_facility_supply_consumption_factor（Modifier）；has_completed_goal（Trigger）；has_completed_focus（Trigger）；has_completed_track（Trigger）

---

## is_spymaster

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check if country is Spy Master

```pdx
is_spymaster = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: set_faction_spymaster（Effect）

---

## is_staging_coup

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

```pdx
is_staging_coup = yes
```

Returns true if current country is staging a coup in another any country.

Source: Triggers Documentation

**相关条目**: is_target_of_coup（Trigger）

---

## is_subject

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks if the country is subject of any other country

```pdx
is_subject = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_subject（Trigger）；is_subject_of（Trigger）；any_subject_country（Trigger）；all_subject_countries（Trigger）；every_subject_country（Effect）；random_subject_country（Effect）；annex_subject_cost_factor（Modifier）；autonomy_gain_ll_to_subject（Modifier）

---

## is_subject_of

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if the country is subject of specified country

```pdx
is_subject_of = GER
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: is_subject（Trigger）；has_subject（Trigger）；any_subject_country（Trigger）；all_subject_countries（Trigger）；every_subject_country（Effect）；random_subject_country（Effect）；annex_subject_cost_factor（Modifier）；autonomy_gain_ll_to_subject（Modifier）

---

## is_target_of_coup

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

```pdx
is_target_of_coup = yes
```

Returns true if current country is being targeted by a coup from any country.

Source: Triggers Documentation

**相关条目**: is_staging_coup（Trigger）；civilwar_target（Trigger）；has_event_target（Trigger）；resistance_target（Trigger）；target_conscription_amount（Trigger）；add_civil_war_target（Effect）

---

## is_theorist

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
is_theorist = yes/no
```

Checks if the character in scope is hired as a theorist

Source: Triggers Documentation

**相关条目**: theorist（Dynamic Variable）

---

## is_tutorial

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

check if the tutorial is active

```pdx
is_tutorial = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

---

## is_unit_leader

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
is_unit_leader = yes/no
```

Checks if the current character is a unit leader

Source: Triggers Documentation

**相关条目**: all_unit_leader（Trigger）；any_unit_leader（Trigger）；has_unit_leader（Trigger）；has_unit_leader_flag（Trigger）；UnitLeader（Localization Object）；every_unit_leader（Effect）；unit_leader_event（Effect）；random_unit_leader（Effect）

---

## is_unit_template_reserves

> 路径: Triggers
> **支持作用域**: Not listed
> **支持目标**: any

returns true if this unit's template has the reserves priority

```pdx
is_unit_template_reserves = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_template_majority_unit（Trigger）；has_template_containing_unit（Trigger）；has_template_ai_majority_unit（Trigger）；delete_unit_template_and_units（Effect）；reserves（Trigger）；has_reserves（Trigger）；has_template（Trigger）；ai_has_role_template（Trigger）

---

## is_winning

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check if defender side in combat

```pdx
is_winning = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: pc_is_on_winning_side（Trigger）

---

## land_doctrine_level

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks researched land doctrine level

```pdx
land_doctrine_level > 2
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: land_doctrine_level（Dynamic Variable）；land_doctrine_cost_factor（Modifier）；has_doctrine（Trigger）；has_any_grand_doctrine（Trigger）；land_night_attack（Modifier）；land_reinforce_rate（Modifier）；total_constructed_land_fort（Dynamic Variable）；land_equipment_upgrade_xp_cost（Modifier）

---

## less_combat_width_than_opponent

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check if side has more combat width than their opponent

```pdx
less_combat_width_than_opponent = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: combat_width_factor（Modifier）；has_flanked_opponent（Trigger）；has_combat_modifier（Trigger）；has_carrier_airwings_in_own_combat（Trigger）；avg_combat_status（Dynamic Variable）；combat_entrenchment（Modifier）；num_units_in_combat（Dynamic Variable）；intel_from_combat_factor（Modifier）

---

## log

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Print message to game.log - Can be localized

```pdx
log = "Added [?temp_add] to [THIS.GetTag]'s variable [?THIS.varvalue]"
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: log（Effect）

---

## logistics_skill_level

> 路径: Triggers
> **支持作用域**: CharacterCombatant
> **支持目标**: none

Compares logistics skill level of a unit leader.

Example: logistics_skill_level > 5

Source: Triggers Documentation

**相关条目**: logistics_skill_level（Dynamic Variable）；add_logistics（Effect）；logistics_level（Dynamic Variable）；army_leader_start_logistics_level（Modifier）；skill（Trigger）；skill_advantage（Trigger）；attack_skill_level（Trigger）；defense_skill_level（Trigger）

---

## longest_war_length

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Check number of months the country has been at war

```pdx
longest_war_length > 3
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: longest_war_length（Dynamic Variable）；war_length_with（Trigger）；has_war（Trigger）；has_war_with（Trigger）；any_war_score（Trigger）；has_civil_war（Trigger）；is_border_war（Trigger）；has_border_war（Trigger）

---

## manpower_per_military_factory

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Number of available manpower per factory the country has. Excluding dockyards.

manpower_per_military_factory < 1000

```pdx
manpower_per_military_factory > 1000
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: manpower_per_military_factory（Dynamic Variable）；resource_trade_cost_bonus_per_factory（Modifier）；energy_scale_per_trade_factory_export_factor（Modifier）；local_factory_energy_consumption_per_infrastructure（Modifier）；military_factory_donations（Modifier）；total_constructed_military_factory（Dynamic Variable）；research_sharing_per_country_bonus（Modifier）；research_sharing_per_country_bonus_factor（Modifier）

---

## meta_trigger

> 路径: Triggers
> **支持作用域**: StateCountryCharacterCombatantAceStrategic RegionOperationIndustrial OrgPurchase ContractRaid InstanceSpecial ProjectFaction
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

meta triggers can be used for building triggers from strings and running them. following example will test if Germany has 42 pp:

```pdx
meta_trigger = {
	text = {
		[COUNTRY] = {
			political_power > [POW]
		}
	}
	COUNTRY = "GER"
	POW = 42
	debug = no #set to yes if you want to see what game actually executes
}
```

Source: Triggers Documentation

**相关条目**: meta_effect（Effect）；hidden_trigger（Trigger）；building_count_trigger（Trigger）；custom_trigger_tooltip（Trigger）；resource_count_trigger（Trigger）；ideology_support_trigger（Trigger）

---

## min_planning

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check if side has maximal planning bonus

```pdx
min_planning > 0.5
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_max_planning（Trigger）；planning_skill_level（Trigger）；add_planning（Effect）；max_planning（Modifier）；boost_planning（Effect）；planning_level（Dynamic Variable）；planning_speed（Modifier）；max_planning_factor（Modifier）

---

## mine_threat

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

A trigger to check how dangerous enemy mines are for a country. Controlled by NAVAL_MINE_DANGER defines. Returns a value between 0 and 1. Example mine_threat > 0.5

Source: Triggers Documentation

**相关条目**: mine_threat（Dynamic Variable）；naval_mine_hit_chance（Modifier）；threat（Trigger）；convoy_threat（Trigger）；add_threat（Effect）；add_named_threat（Effect）

---

## modulo_temp_variable

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

modulos a temp variable with another. Example:

```pdx
modulo_temp_variable = {
	var = variable_to_modulo
	value = divisior
}
```

Source: Triggers Documentation

**相关条目**: modulo_temp_variable（Effect）；modulo_variable（Effect）；set_temp_variable（Trigger）；clamp_temp_variable（Trigger）；round_temp_variable（Trigger）；add_to_temp_variable（Trigger）；divide_temp_variable（Trigger）；multiply_temp_variable（Trigger）

---

## multiply_temp_variable

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Multiplies a temporary variable by a value, another variable, or a math expression .

### Examples

```pdx
multiply_temp_variable = { num_dogs = 2 }
```

```pdx
multiply_temp_variable = {
	num_dogs = { value = num_cats  add = 1 }
}
```

Source: Triggers Documentation

**相关条目**: multiply_temp_variable（Effect）；multiply_variable（Effect）；set_temp_variable（Trigger）；clamp_temp_variable（Trigger）；round_temp_variable（Trigger）；add_to_temp_variable（Trigger）；divide_temp_variable（Trigger）；modulo_temp_variable（Trigger）

---

## naval_strength_comparison

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Compares navies of two sides.

```pdx
naval_strength_comparison = {
	other = GER # by default compares to the from scope
	tooltip = 'key' #tooltip is 'navy strength' by default, the key can be overridden if wanted
	ratio > 1.5   # default is 1
	sub_unit_def_weights = { # if not specified, it will weigh all ships as 1. otherwise only specified sub unit types will be counted
		carrier = 1
		battleship = 2
	}
}
```

Source: Triggers Documentation

**相关条目**: naval_strength_ratio（Trigger）；enemies_naval_strength_ratio（Trigger）；alliance_naval_strength_ratio（Trigger）；unit_strength（Trigger）；strength_ratio（Trigger）；network_strength（Trigger）

---

## naval_strength_ratio

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Compares the estimated navy strength between the scope country and the one set with 'tag'

```pdx
naval_strength_ratio = {
	tag = GER
	ratio > 0.5
}
```

Source: Triggers Documentation

**相关条目**: enemies_naval_strength_ratio（Trigger）；alliance_naval_strength_ratio（Trigger）；strength_ratio（Trigger）；enemies_strength_ratio（Trigger）；alliance_strength_ratio（Trigger）；fighting_army_strength_ratio（Trigger）

---

## network_national_coverage

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks network national coverage you have over a country. Example:

```pdx
network_national_coverage = {
	target = GER
	value > 0.5
}
```

Source: Triggers Documentation

**相关条目**: network_national_coverage（Dynamic Variable）；network_strength（Trigger）；unlock_national_focus（Effect）；complete_national_focus（Effect）；uncomplete_national_focus（Effect）；intel_network_gain（Modifier）；intel_network_gain_factor（Modifier）；enemy_intel_network_gain_factor_over_occupied_tag（Modifier）

---

## network_strength

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks network strength you have in a country. Examples:

```pdx
# country has a network strength greater than 50% over germany
network_strength = {
	target = GER
	value > 50
}
```

```pdx
# country has a network strength greater than 50% over germany in state 53
network_strength = {
	target = GER
	state = 53 value > 50
}
```

```pdx
# country has a network strength greater than 50% in state 53, regardless of the target
network_strength = {
	state = 53
	value > 50
}
```

Source: Triggers Documentation

**相关条目**: network_national_coverage（Trigger）；intel_network_gain（Modifier）；intel_network_gain_factor（Modifier）；enemy_intel_network_gain_factor_over_occupied_tag（Modifier）；unit_strength（Trigger）；strength_ratio（Trigger）；naval_strength_ratio（Trigger）

---

## night

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check if combat is at night

```pdx
night = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: air_night_penalty（Modifier）；land_night_attack（Modifier）；naval_night_attack（Modifier）；carrier_night_traffic（Modifier）；night_spotting_chance（Modifier）；air_strategic_bomber_night_penalty（Modifier）；air_carrier_night_penalty_reduction_factor（Modifier）

---

## non_damaged_building_level

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: none

check if a state has enough non damaged buildings

Example:

```pdx
non_damaged_building_level = {
	building = arms_factory
	level = 5
}
```

Source: Triggers Documentation

**相关条目**: non_damaged_building_level（Dynamic Variable）；damaged_building_level（Dynamic Variable）；has_damaged_buildings（Trigger）；has_non_aggression_pact_with（Trigger）；non_core_manpower（Modifier）；local_non_core_manpower（Modifier）；army_non_core_attack_factor（Modifier）；army_non_core_defence_factor（Modifier）

---

## not

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

negates content of trigger

Source: Triggers Documentation

---

## not_already_hired_except_as

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

```pdx
not_already_hired_except_as = <slot>
```

For characters with several advisor roles, checks if the current character is already assigned in another advisor slot.

example: let's say a character can be a political advisor and a theorist. But they should only be hired in one role, never both at the same time.

then you may set in the advisor available trigger :

```pdx
advisor = {
	slot = political_advisor
	available = { not_already_hired_except_as = political_advisor }
	...
}
```

```pdx
advisor = {
	slot = theorist
	available = { not_already_hired_except_as = theorist }
	...
}
```

Source: Triggers Documentation

**相关条目**: is_hired_as_advisor（Trigger）

---

## num_battalions_in_states

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks number of battalions in states (optionally filtering on battalion types). Using a custom tooltip is highly recommended since the default tooltip leaves out some information for the sake of readability.

Example:

```pdx
num_battalions_in_states = {
	count > 5 (or <, =)
	states = { 550 559 }
	types = { infantry cavalry } [optional - will count all except excluded if not specified]
	exclude = { light_armor } [optional - will count all (included) if not specified]
}
```

Source: Triggers Documentation

**相关条目**: num_battalions（Dynamic Variable）；num_battalions_with_type（Dynamic Variable）；num_occupied_states（Trigger）；num_divisions_in_states（Trigger）；num_of_controlled_states（Trigger）；num_owned_neighbour_states（Trigger）

---

## num_divisions

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Will compare towards the amount of divisions a country has control over, if strength matters use has_army_size.

```pdx
num_divisions > 5
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_divisions（Dynamic Variable）；ai_wants_divisions（Trigger）；divisions_in_state（Trigger）；num_divisions_in_states（Trigger）；num_fake_intel_divisions（Trigger）；divisions_in_border_state（Trigger）

---

## num_divisions_in_states

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Checks number of divisions in states (optionally filtering on majority division types). Using a custom tooltip is highly recommended since the default tooltip leaves out some information for the sake of readability.

Example:

```pdx
num_divisions_in_states = {
	count > 5 (or <, =)
	states = { 550 559 }
	types = { infantry cavalry } [optional - will count all except excluded if not specified]
	exclude = { light_armor } [optional - will count all (included) if not specified]
}
```

Source: Triggers Documentation

**相关条目**: num_divisions（Trigger）；ai_wants_divisions（Trigger）；divisions_in_state（Trigger）；num_fake_intel_divisions（Trigger）；divisions_in_border_state（Trigger）

---

## num_faction_members

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Compares the number of members in the faction for the current country.

Example: num_faction_members > 10

Source: Triggers Documentation

**相关条目**: num_faction_members（Dynamic Variable）；faction_members（Dynamic Variable）；is_in_faction（Trigger）；has_faction_goal（Trigger）；is_faction_leader（Trigger）；is_in_faction_with（Trigger）；has_faction_template（Trigger）

---

## num_fake_intel_divisions

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Will compare towards the amount of fake intel divisions a country has control over. .

```pdx
num_fake_intel_divisions > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_fake_intel_divisions（Dynamic Variable）；num_divisions（Trigger）；ai_wants_divisions（Trigger）；divisions_in_state（Trigger）；num_divisions_in_states（Trigger）；divisions_in_border_state（Trigger）

---

## num_finished_operations

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: any

Compares number of completed operations.

Example:

```pdx
num_finished_operations = {
	target = ITA
	operation = operation_infiltrate_armed_forces_navy value > 35
}
```

Source: Triggers Documentation

**相关条目**: has_finished_collecting_for_operation（Trigger）；operations（Dynamic Variable）

---

## num_free_operative_slots

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks the number of operative a country can recruit right now.

Note that this is not necessarily greater than zero if num_operative_slots returned a number greater than the number of operative.

```pdx
num_free_operative_slots > 2
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_free_operative_slots（Dynamic Variable）；free_building_slots（Trigger）；free_operative（Effect）；free_random_operative（Effect）；num_operative_slots（Trigger）；industry_free_repair_factor（Modifier）；amount_research_slots（Trigger）

---

## num_nukes_being_dropped

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

total number of nukes that are currently ready to be dropped

Source: Triggers Documentation

**相关条目**: num_nukes_being_dropped（Dynamic Variable）；is_special_project_being_researched（Trigger）；num_of_nukes（Trigger）；num_nukes_left_to_drop（Trigger）

---

## num_nukes_left_to_drop

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

number of nukes left to drop during this game tick (only useful in-between nuke drops, like in on_nuke_drop on-action, for example)

Source: Triggers Documentation

**相关条目**: num_nukes_left_to_drop（Dynamic Variable）；drop_cosmetic_tag（Effect）；num_of_nukes（Trigger）；num_nukes_being_dropped（Trigger）

---

## num_occupied_states

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check the number of states occupied by nation

```pdx
num_occupied_states > 5
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_occupied_states（Dynamic Variable）；resistance_decay_on_our_occupied_states（Modifier）；compliance_growth_on_our_occupied_states（Modifier）；resistance_growth_on_our_occupied_states（Modifier）；resistance_target_on_our_occupied_states（Modifier）；resistance_damage_to_garrison_on_our_occupied_states（Modifier）；all_occupied_country（Trigger）；any_occupied_country（Trigger）

---

## num_of_available_civilian_factories

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check amount of available civilian factories

```pdx
num_of_available_civilian_factories > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_of_available_civilian_factories（Dynamic Variable）；num_of_civilian_factories_available_for_projects（Trigger）；num_of_civilian_factories（Trigger）；num_of_available_naval_factories（Trigger）；num_of_available_military_factories（Trigger）；num_of_civilian_factories_in_cores（Dynamic Variable）

---

## num_of_available_military_factories

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check amount of available military factories

```pdx
num_of_available_military_factories > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_of_available_military_factories（Dynamic Variable）；num_of_available_naval_factories（Trigger）；num_of_available_civilian_factories（Trigger）；num_of_civilian_factories_available_for_projects（Trigger）；num_of_military_factories（Trigger）

---

## num_of_available_naval_factories

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check amount of available naval factories

```pdx
num_of_available_naval_factories > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_of_available_naval_factories（Dynamic Variable）；num_of_available_civilian_factories（Trigger）；num_of_available_military_factories（Trigger）；num_of_civilian_factories_available_for_projects（Trigger）；num_of_naval_factories（Trigger）

---

## num_of_career_profile_points

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: any

check amount of gained career points

Source: Triggers Documentation

**相关条目**: num_of_career_profile_points（Dynamic Variable）；career_profile_check_points（Trigger）；career_profile_check_medal（Trigger）；career_profile_check_ratio（Trigger）；career_profile_check_value（Trigger）；career_profile_check_ribbon（Trigger）；career_profile_has_player_flag（Trigger）；career_profile_set_temp_variable（Trigger）

---

## num_of_civilian_factories

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check amount of civilian factories

```pdx
num_of_civilian_factories > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_of_civilian_factories（Dynamic Variable）；num_of_available_civilian_factories（Trigger）；num_of_civilian_factories_available_for_projects（Trigger）；num_of_civilian_factories_in_cores（Dynamic Variable）；civilian_intel（Dynamic Variable）；civilian_factory_use（Modifier）

---

## num_of_civilian_factories_available_for_projects

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check amount of civilian factories available for a new project to use

```pdx
num_of_civilian_factories_available_for_projects > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_of_civilian_factories_available_for_projects（Dynamic Variable）；num_of_available_civilian_factories（Trigger）；num_of_civilian_factories（Trigger）；num_of_available_naval_factories（Trigger）；num_of_available_military_factories（Trigger）；num_of_civilian_factories_in_cores（Dynamic Variable）

---

## num_of_controlled_factories

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check the number of factories in controlled states excluding any gained or lost through trade, relations, modifiers etc.

```pdx
num_of_controlled_factories > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_of_controlled_factories（Dynamic Variable）；is_controlled_by（Trigger）；all_controlled_state（Trigger）；any_controlled_state（Trigger）；is_fully_controlled_by（Trigger）；num_of_controlled_states（Trigger）；is_owned_and_controlled_by（Trigger）；num_of_factories（Trigger）

---

## num_of_controlled_states

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check amount of controlled stats

```pdx
num_of_controlled_states > 5
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_of_controlled_states（Dynamic Variable）；controlled_states（Dynamic Variable）；num_controlled_states（Dynamic Variable）；owned_controlled_states（Dynamic Variable）；num_owned_controlled_states（Dynamic Variable）；is_controlled_by（Trigger）；all_controlled_state（Trigger）

---

## num_of_factories

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Check amount of available factories (excluding temporary sources like trade and lend-lease)

Example:

```pdx
GER = { num_of_factories < 50 }
```

Source: Triggers Documentation

**相关条目**: num_of_factories（Dynamic Variable）；num_of_naval_factories（Trigger）；num_of_owned_factories（Trigger）；num_of_civilian_factories（Trigger）；num_of_military_factories（Trigger）；num_of_controlled_factories（Trigger）；num_of_available_naval_factories（Trigger）；num_of_available_civilian_factories（Trigger）

---

## num_of_military_factories

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check amount of military factories

```pdx
num_of_military_factories > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_of_military_factories（Dynamic Variable）；num_of_available_military_factories（Trigger）；num_of_military_factories_in_cores（Dynamic Variable）；num_of_factories（Trigger）；num_of_naval_factories（Trigger）；num_of_owned_factories（Trigger）；num_of_civilian_factories（Trigger）

---

## num_of_naval_factories

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check amount of naval factories

```pdx
num_of_naval_factories > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_of_naval_factories（Dynamic Variable）；num_of_available_naval_factories（Trigger）；num_of_naval_factories_in_cores（Dynamic Variable）；num_of_factories（Trigger）；num_of_owned_factories（Trigger）；num_of_civilian_factories（Trigger）；num_of_military_factories（Trigger）

---

## num_of_nukes

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check amount of nukes

```pdx
num_of_nukes > 5
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_of_nukes（Dynamic Variable）；num_nukes_left_to_drop（Trigger）；num_nukes_being_dropped（Trigger）

---

## num_of_operatives

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks the number of operatives the country controls

```pdx
num_of_operatives > 2
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_of_operatives（Dynamic Variable）；operatives（Dynamic Variable）；intel_from_operatives_factor（Modifier）

---

## num_of_owned_factories

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check the number of factories in owned states excluding any gained or lost through trade, relations, modifiers etc.

```pdx
num_of_owned_factories > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_of_owned_factories（Dynamic Variable）；is_owned_by（Trigger）；all_owned_state（Trigger）；any_owned_state（Trigger）；is_owned_and_controlled_by（Trigger）；num_owned_neighbour_states（Trigger）；num_of_factories（Trigger）；num_of_naval_factories（Trigger）

---

## num_of_supply_nodes

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check amount of supply nodes

```pdx
num_of_supply_nodes > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_of_supply_nodes（Dynamic Variable）；get_supply_vehicles_temp（Trigger）；supply_units（Effect）；supply_factor（Modifier）；no_supply_grace（Modifier）；supply_node_range（Modifier）；get_supply_vehicles（Effect）；out_of_supply_factor（Modifier）

---

## num_operative_slots

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks the number of available operative slots a country has.

If this differs from the number of operative, this does not mean the country can recruit an operative, but that it will eventually be able to.

```pdx
num_operative_slots > 2
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_operative_slots（Dynamic Variable）；num_free_operative_slots（Trigger）；free_building_slots（Trigger）；amount_research_slots（Trigger）；original_research_slots（Trigger）；set_research_slots（Effect）；local_building_slots（Modifier）

---

## num_owned_neighbour_states

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if a country owns the amount of states neighbouring the scoped state

```pdx
num_owned_neighbour_states = {
    owner = GER
    count > 2
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: owned_states（Dynamic Variable）；num_owned_states（Dynamic Variable）；owned_controlled_states（Dynamic Variable）；num_owned_controlled_states（Dynamic Variable）；is_owned_by（Trigger）；all_owned_state（Trigger）；any_owned_state（Trigger）

---

## num_planes_stationed_in_regions

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Will compare the number of planes which have bases in the specified regions. Supports < > =

Example:

```pdx
num_planes_stationed_in_regions = {
	value < 100
	regions = { 18 47 }
}
```

Source: Triggers Documentation

**相关条目**: num_deployed_planes（Dynamic Variable）；num_deployed_planes_with_type（Dynamic Variable）

---

## num_researched_technologies

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Number of researched technologies

```pdx
num_researched_technologies > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_researched_technologies（Dynamic Variable）；is_special_project_being_researched（Trigger）；researched_techs（Dynamic Variable）

---

## num_subjects

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check the number of subjects of nation

```pdx
num_subjects > 3
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_subjects（Dynamic Variable）；subjects（Dynamic Variable）；subjects_autonomy_gain（Modifier）；country_and_all_subjects（Collection Operator）；autonomy_manpower_share_from_subjects（Modifier）

---

## num_tech_sharing_groups

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks how many groups a nation is a member of

```pdx
num_tech_sharing_groups > 3
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_tech_sharing_groups（Dynamic Variable）；is_in_tech_sharing_group（Trigger）；add_to_tech_sharing_group（Effect）；modify_tech_sharing_bonus（Effect）；remove_from_tech_sharing_group（Effect）；ideology_groups（Dynamic Variable）；num_orders_groups（Dynamic Variable）；research_sharing_per_country_bonus（Modifier）

---

## num_units

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

Check number of units commanded by the unit leader

num_units > 2

```pdx
num_units > 5
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: num_units（Dynamic Variable）；is_fighting_air_units（Trigger）；damage_units（Effect）；delete_units（Effect）；supply_units（Effect）；raid_damage_units（Effect）；num_units_in_state（Dynamic Variable）；num_units_in_combat（Dynamic Variable）

---

## occupation_law

> 路径: Triggers
> **支持作用域**: StateCountry
> **支持目标**: any

Checks the occupation law for an occupied country, occupied state, or the default occupation law of an occupying country.

- If THIS is a country and it's the same as the PREV country, then THIS's default law is checked.

- If THIS is a country and it's different from the PREV country, then PREV's country law for THIS is checked.

- If THIS is a state, then the occupier's state law is checked.

Example:

```pdx
GER = { occupation_law = autonomous_occupation }
```

```pdx
GER = { POL = { occupation_law = foreign_civilian_oversight } }
```

```pdx
123 = { occupation_law = local_police_force_garrison }
```

Source: Triggers Documentation

**相关条目**: set_occupation_law（Effect）；set_occupation_law_where_available（Effect）；has_occupation_modifier（Trigger）；has_core_occupation_modifier（Trigger）；ai_strategy_occupation_policy（Dynamic Variable）

---

## occupied_country_tag

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

compares occupied country that creates resistance to a tag. Example: occupied_country_tag = ITA

Source: Triggers Documentation

**相关条目**: enemy_intel_network_gain_factor_over_occupied_tag（Modifier）；enemy_operative_detection_chance_over_occupied_tag（Modifier）；enemy_operative_detection_chance_factor_over_occupied_tag（Modifier）；all_occupied_country（Trigger）；any_occupied_country（Trigger）；all_country_with_original_tag（Trigger）；any_country_with_original_tag（Trigger）；any_country_with_original_tag_of（Trigger）

---

## operative_leader_mission

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

Checks whether the operative is performing the given mission:

```pdx
operative_leader_mission = build_intel_network
```

Source: Triggers Documentation

**相关条目**: all_operative_leader（Trigger）；any_operative_leader（Trigger）；operative_leader_operation（Trigger）；harm_operative_leader（Effect）；operative_leader_event（Effect）；create_operative_leader（Effect）；force_operative_leader_into_hiding（Effect）；has_active_mission（Trigger）

---

## operative_leader_operation

> 路径: Triggers
> **支持作用域**: Character
> **支持目标**: none

Checks whether the operative is performing the given operation:

```pdx
operative_leader_operation = operation_rescue_operative
```

Source: Triggers Documentation

**相关条目**: all_operative_leader（Trigger）；any_operative_leader（Trigger）；operative_leader_mission（Trigger）；harm_operative_leader（Effect）；operative_leader_event（Effect）；create_operative_leader（Effect）；force_operative_leader_into_hiding（Effect）；is_operation_type（Trigger）

---

## or

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

at least one entry inside trigger must be true

Source: Triggers Documentation

---

## original_research_slots

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check number of research slots at start of game

```pdx
original_research_slots > 3
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: original_research_slots（Dynamic Variable）；amount_research_slots（Trigger）；set_research_slots（Effect）；original_tag（Trigger）；all_country_with_original_tag（Trigger）；any_country_with_original_tag（Trigger）；any_country_with_original_tag_of（Trigger）

---

## original_tag

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

original tag is ( for civil wars checks )

```pdx
original_tag = GER
original_tag = var:my_country
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: original_tag（Dynamic Variable）；all_country_with_original_tag（Trigger）；any_country_with_original_tag（Trigger）；any_country_with_original_tag_of（Trigger）；any_other_country_with_original_tag_of（Trigger）；every_country_with_original_tag（Effect）；random_country_with_original_tag（Effect）；original_research_slots（Trigger）

---

## owns_any_state_of

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Check if the country owns any of the states in the list.

```pdx
owns_any_state_of = {
  123
  246
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: owns_state（Trigger）；state（Trigger）；all_state（Trigger）；any_state（Trigger）；is_in_state（Trigger）；any_state_in（Trigger）；any_state_of（Trigger）；all_core_state（Trigger）

---

## owns_state

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMCAPITAL

check owner for state(s)

```pdx
owns_state = 39
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: owns_any_state_of（Trigger）；state（Trigger）；all_state（Trigger）；any_state（Trigger）；is_in_state（Trigger）；any_state_in（Trigger）；any_state_of（Trigger）；all_core_state（Trigger）

---

## pc_current_score

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks country's total peace conference score. Only usable if the country is on the winning side.

Example:

```pdx
CZE = { pc_current_score > 400 }
```

Source: Triggers Documentation

**相关条目**: pc_current_score（Dynamic Variable）；current_conscription_amount（Trigger）；current_party_ideology_group（Dynamic Variable）；potential_and_current_enemies（Dynamic Variable）；any_war_score（Trigger）；pc_total_score（Trigger）；faction_influence_score（Trigger）

---

## pc_does_state_stack_demilitarized

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: none

Checks if state got demilitarized stacked on it in the peace conference.

Example:

```pdx
FROM.FROM.FROM = { pc_does_state_stack_demilitarized = yes }
```

Source: Triggers Documentation

**相关条目**: pc_does_state_stack_dismantled（Trigger）；is_demilitarized_zone（Trigger）；set_demilitarized_zone（Effect）；state（Trigger）；all_state（Trigger）；any_state（Trigger）；owns_state（Trigger）；is_in_state（Trigger）

---

## pc_does_state_stack_dismantled

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: none

Checks if state got dismantled stacked on it in the peace conference.

Example:

```pdx
FROM.FROM.FROM = { pc_does_state_stack_dismantled = yes }
```

Source: Triggers Documentation

**相关条目**: pc_does_state_stack_demilitarized（Trigger）；state（Trigger）；all_state（Trigger）；any_state（Trigger）；owns_state（Trigger）；is_in_state（Trigger）；any_state_in（Trigger）；any_state_of（Trigger）

---

## pc_is_forced_government

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if country has had their government force-changed in the peace conference.

Example:

```pdx
CZE = { pc_is_forced_government = yes }
```

Source: Triggers Documentation

**相关条目**: pc_is_forced_government_by（Trigger）；pc_is_forced_government_to（Trigger）；has_government（Trigger）；is_government_in_exile（Trigger）；exiled_government_weekly_manpower（Modifier）；forced_surrender_limit（Modifier）；own_forced_into_hiding_time_factor（Dynamic Variable）；own_operative_forced_into_hiding_time_factor（Modifier）

---

## pc_is_forced_government_by

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if country has had their government force-changed by a certain country in the peace conference.

Example:

```pdx
CZE = { pc_is_forced_government_by = GER }
```

Source: Triggers Documentation

**相关条目**: pc_is_forced_government（Trigger）；pc_is_forced_government_to（Trigger）；has_government（Trigger）；is_government_in_exile（Trigger）；exiled_government_weekly_manpower（Modifier）；forced_surrender_limit（Modifier）；own_forced_into_hiding_time_factor（Dynamic Variable）；own_operative_forced_into_hiding_time_factor（Modifier）

---

## pc_is_forced_government_to

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if country has had their government force-changed to a certain ideology in the peace conference.

Example:

```pdx
CZE = { pc_is_forced_government_to = communism }
```

Source: Triggers Documentation

**相关条目**: pc_is_forced_government（Trigger）；pc_is_forced_government_by（Trigger）；has_government（Trigger）；is_government_in_exile（Trigger）；exiled_government_weekly_manpower（Modifier）；forced_surrender_limit（Modifier）；own_forced_into_hiding_time_factor（Dynamic Variable）；own_operative_forced_into_hiding_time_factor（Modifier）

---

## pc_is_liberated

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if country has been liberated in the peace conference.

Example:

```pdx
CZE = { pc_is_liberated = yes }
```

Source: Triggers Documentation

---

## pc_is_loser

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if country is a loser in the peace conference.

Example:

```pdx
ENG = { pc_is_loser = yes }
```

Source: Triggers Documentation

---

## pc_is_on_same_side_as

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if country is on same side (winning or losing side) as another country in the peace conference.

Example:

```pdx
POL = { pc_is_on_same_side_as = ENG }
```

Source: Triggers Documentation

**相关条目**: pc_is_on_winning_side（Trigger）；is_power_balance_side_active（Trigger）；is_on_same_continent_as（Trigger）；opinion_gain_monthly_same_ideology（Modifier）；opinion_gain_monthly_same_ideology_factor（Modifier）

---

## pc_is_on_winning_side

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if country is on the winning side in the peace conference.

Example:

```pdx
CZE = { pc_is_on_winning_side = yes }
```

Source: Triggers Documentation

**相关条目**: is_winning（Trigger）；pc_is_on_same_side_as（Trigger）；is_power_balance_side_active（Trigger）

---

## pc_is_puppeted

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if country is a puppet, or has been released as a puppet in the peace conference.

Example:

```pdx
CZE = { pc_is_puppeted = yes }
```

Source: Triggers Documentation

**相关条目**: pc_is_puppeted_by（Trigger）

---

## pc_is_puppeted_by

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks if country is a puppet of a certain country, or has been released as a puppet by a certain country in the peace conference.

Example:

```pdx
CZE = { pc_is_puppeted_by = GER }
```

Source: Triggers Documentation

**相关条目**: pc_is_puppeted（Trigger）

---

## pc_is_state_claimed

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: none

Check if state is claimed (and uncontested) in conferenceExample:

```pdx
pc_is_state_claimed = yes/no
```

Source: Triggers Documentation

**相关条目**: pc_is_state_claimed_by（Trigger）；pc_is_state_claimed_and_taken_by（Trigger）；is_claimed_by（Trigger）；state（Trigger）；all_state（Trigger）；any_state（Trigger）；owns_state（Trigger）；is_in_state（Trigger）

---

## pc_is_state_claimed_and_taken_by

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Check if state is claimed with a take_states action in conference for TAG

Example:

```pdx
pc_is_state_claimed_and_taken_by = SOV/ROOT/ROOT.FROM
```

Source: Triggers Documentation

**相关条目**: pc_is_state_claimed（Trigger）；pc_is_state_claimed_by（Trigger）；amount_taken_ideas（Trigger）；is_claimed_by（Trigger）；state（Trigger）；all_state（Trigger）；any_state（Trigger）；owns_state（Trigger）

---

## pc_is_state_claimed_by

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Check if state is claimed in conference by TAG

Example:

```pdx
pc_is_state_claimed_by = SOV/ROOT/ROOT.FROM
```

Source: Triggers Documentation

**相关条目**: pc_is_state_claimed（Trigger）；pc_is_state_claimed_and_taken_by（Trigger）；is_claimed_by（Trigger）；state（Trigger）；all_state（Trigger）；any_state（Trigger）；owns_state（Trigger）；is_in_state（Trigger）

---

## pc_is_state_outside_influence_for_winner

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Check if state is outside valid influence range for winner TAG in the current peace conference

Example:

```pdx
pc_is_state_outside_influence_for_winner = SOV/ROOT/ROOT.FROM
```

Source: Triggers Documentation

**相关条目**: pc_is_winner（Trigger）；faction_influence_rank（Trigger）；faction_influence_ratio（Trigger）；faction_influence_score（Trigger）；has_enough_influence_for_leadership（Trigger）；ai_strategy_influence（Dynamic Variable）

---

## pc_is_winner

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if country is a winner in the peace conference.

Example:

```pdx
ENG = { pc_is_winner = yes }
```

Source: Triggers Documentation

**相关条目**: pc_is_state_outside_influence_for_winner（Trigger）

---

## pc_total_score

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks country's total peace conference score. Only usable if the country is on the winning side.

Example:

```pdx
CZE = { pc_total_score > 400 }
```

Source: Triggers Documentation

**相关条目**: pc_total_score（Dynamic Variable）；any_war_score（Trigger）；pc_current_score（Trigger）；faction_influence_score（Trigger）；add_autonomy_score（Effect）

---

## pc_turn

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Checks turn number in PC.

Example:

pc_turn > 20

Source: Triggers Documentation

**相关条目**: pc_turn（Dynamic Variable）；turn_operative（Effect）

---

## phase

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check if we are in this combat phase

```pdx
phase = yes
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

---

## planning_skill_level

> 路径: Triggers
> **支持作用域**: CharacterCombatant
> **支持目标**: none

Compares planning skill level of a unit leader.

Example: planning_skill_level > 5

Source: Triggers Documentation

**相关条目**: planning_skill_level（Dynamic Variable）；skill（Trigger）；min_planning（Trigger）；skill_advantage（Trigger）；has_max_planning（Trigger）；attack_skill_level（Trigger）；defense_skill_level（Trigger）；logistics_skill_level（Trigger）

---

## political_power_daily

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks if daily political power increase is more or less that specified value

political_power_daily > 1.5

```pdx
political_power_daily > 1
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: political_power_daily（Dynamic Variable）；has_political_power（Trigger）；political_power_growth（Trigger）；political_power（Dynamic Variable）；add_political_power（Effect）；set_political_power（Effect）；political_power_cost（Modifier）

---

## political_power_growth

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Check the value of political power daily growth.Exacmple: political_power_growth > 0

```pdx
political_power_growth > 1
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: political_power_growth（Dynamic Variable）；has_political_power（Trigger）；political_power_daily（Trigger）；political_power（Dynamic Variable）；add_political_power（Effect）；set_political_power（Effect）；political_power_cost（Modifier）

---

## power_balance_daily_change

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

compares current total daily change of a power balance

Example:

```pdx
power_balance_daily_change = {
	id = power_balance_id
	value > 0.5 # supported operators are: >, < and =
}
```

Source: Triggers Documentation

**相关条目**: power_balance_daily_change（Dynamic Variable）；has_power_balance（Trigger）；power_balance_value（Trigger）；has_any_power_balance（Trigger）；is_power_balance_in_range（Trigger）；has_power_balance_modifier（Trigger）；power_balance_weekly_change（Trigger）；is_power_balance_side_active（Trigger）

---

## power_balance_value

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

compares current value of a power balance

Example:

```pdx
power_balance_value = {
	id = power_balance_id
	value > 0.5 # supported operators are: >, < and =
}
```

Source: Triggers Documentation

**相关条目**: power_balance_value（Dynamic Variable）；has_power_balance（Trigger）；has_any_power_balance（Trigger）；is_power_balance_in_range（Trigger）；has_power_balance_modifier（Trigger）；power_balance_daily_change（Trigger）；power_balance_weekly_change（Trigger）

---

## power_balance_weekly_change

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

compares current total weekly change of a power balance

Example:

```pdx
power_balance_weekly_change = {
	id = power_balance_id
	value > 0.5 # supported operators are: >, < and =
}
```

Source: Triggers Documentation

**相关条目**: power_balance_weekly_change（Dynamic Variable）；has_power_balance（Trigger）；power_balance_value（Trigger）；has_any_power_balance（Trigger）；is_power_balance_in_range（Trigger）；has_power_balance_modifier（Trigger）；power_balance_daily_change（Trigger）；is_power_balance_side_active（Trigger）

---

## print_variables

> 路径: Triggers
> **支持作用域**: Any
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

Source: Triggers Documentation

**相关条目**: print_variables（Effect）

---

## province_vp

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

Check if the victory points of the combatants province is larger or less than the provinded amount.

For example:

province_vp > 2

province_vp < 3

Source: Triggers Documentation

**相关条目**: controls_province（Trigger）；any_province_building_level（Trigger）；is_leading_army_in_province（Trigger）；Province（Localization Object）；goto_province（Effect）；set_province_name（Effect）；reset_province_name（Effect）；facility_province_id（Dynamic Variable）

---

## received_expeditionary_forces

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Checks that the country in scope has received the specified amount of expeditionary forces from the specified country

E.g. true if Germany is commaning more than 100 expeditionary forces from Poland:

```pdx
GER = {
	received_expeditionary_forces = {
		sender = POL
		value > 100
	}
}
```

Source: Triggers Documentation

**相关条目**: special_forces_cap（Modifier）；special_forces_min（Modifier）；special_forces_cap_flat（Modifier）；special_forces_attack_factor（Modifier）；special_forces_defence_factor（Modifier）；special_forces_no_supply_grace（Modifier）；special_forces_doctrine_cost_factor（Modifier）；special_forces_out_of_supply_factor（Modifier）

---

## recon_advantage

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

checks if side has an advantage in recon level

```pdx
recon_advantage > 0
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: skill_advantage（Trigger）；recon_factor（Modifier）；recon_factor_while_entrenched（Modifier）；modifier_army_sub_unit_light_tank_recon_speed_factor（Modifier）；modifier_army_sub_unit_armored_car_recon_speed_factor（Modifier）；modifier_army_sub_unit_light_tank_recon_attack_factor（Modifier）；modifier_army_sub_unit_armored_car_recon_attack_factor（Modifier）；modifier_army_sub_unit_light_tank_recon_defence_factor（Modifier）

---

## region

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: none

check state's strategic area id

```pdx
region = 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: add_region_efficiency（Effect）

---

## remove_from_temp_array

> 路径: Triggers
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

Source: Triggers Documentation

**相关条目**: remove_from_temp_array（Effect）；clear_temp_array（Trigger）；add_to_temp_array（Trigger）；resize_temp_array（Trigger）；remove_from_array（Effect）；subtract_from_temp_variable（Trigger）

---

## reserves

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

check amount of reserves

```pdx
reserves > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: has_reserves（Trigger）；is_unit_template_reserves（Trigger）

---

## resistance

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: any

Compares the current resistance level of a state to a value. Example: resistance > 50

Source: Triggers Documentation

**相关条目**: resistance（Dynamic Variable）；has_resistance（Trigger）；core_resistance（Trigger）；resistance_speed（Trigger）；resistance_target（Trigger）；has_active_resistance（Trigger）；add_resistance（Effect）；set_resistance（Effect）

---

## resistance_speed

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: any

Compares the current resistance speed of a state to a value. Example: resistance_speed > 50

Source: Triggers Documentation

**相关条目**: resistance_speed（Dynamic Variable）；resistance（Trigger）；has_resistance（Trigger）；core_resistance（Trigger）；resistance_target（Trigger）；has_active_resistance（Trigger）；add_resistance（Effect）

---

## resistance_target

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: any

Compares the target resistance level of a state to a value. Example: resistance_target > 50

Source: Triggers Documentation

**相关条目**: resistance_target（Modifier）；add_resistance_target（Effect）；remove_resistance_target（Effect）；resistance_target_on_our_occupied_states（Modifier）；civilwar_target（Trigger）；has_event_target（Trigger）；is_target_of_coup（Trigger）

---

## resize_temp_array

> 路径: Triggers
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

Source: Triggers Documentation

**相关条目**: resize_temp_array（Effect）；resize_array（Effect）；clear_temp_array（Trigger）；add_to_temp_array（Trigger）；remove_from_temp_array（Trigger）

---

## resource_count_trigger

> 路径: Triggers
> **支持作用域**: StateCountry
> **支持目标**: none

Checks if the current scope has the specified amount of the specified resource.

Usage: <Resource> < <int>

Supported Resources: oil, aluminium, rubber, tungsten, steel, chromium, coal.

```pdx
tungsten > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: building_count_trigger（Trigger）；count_triggers（Trigger）；count_in_collection（Trigger）；meta_trigger（Trigger）；hidden_trigger（Trigger）；custom_trigger_tooltip（Trigger）；ideology_support_trigger（Trigger）；resource（Dynamic Variable）

---

## round_temp_variable

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Rounds a temporary variable

Example:

```pdx
round_temp_variable = num_dogs
```

Source: Triggers Documentation

**相关条目**: round_temp_variable（Effect）；round_variable（Effect）；set_temp_variable（Trigger）；clamp_temp_variable（Trigger）；add_to_temp_variable（Trigger）；divide_temp_variable（Trigger）；modulo_temp_variable（Trigger）；multiply_temp_variable（Trigger）

---

## scope_exists

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Check if the current scope exist.

This differ from for example exists that checks if the country of the scope exists.

This checks if the scope for the country exists and the other if the country itself exists in the game.

Note that variable scopes are always valid scopes.

Example:

```pdx
DEN = { exists = yes } # Should always be true since DEN is always a valid scope
```

```pdx
sp:sp_land_flamethrower_tank = {
	character = {
		scope_exists = yes
	}
} # True if the project has an assigned scientist.
```

```pdx
var:my_var = {
	scope_exists = yes # Always true since variables are always valid scopes
}
```

Source: Triggers Documentation

**相关条目**: exists（Trigger）；country_exists（Trigger）；Scope（Localization Object）；game scope（Collection Input）；for_each_scope_loop（Effect）；random_scope_in_array（Effect）

---

## seller

> 路径: Triggers
> **支持作用域**: Purchase Contract
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Check the seller country. Example: seller = GER

Source: Triggers Documentation

---

## set_temp_variable

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Sets a temporary variable to a value, another variable, or a math expression .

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

Source: Triggers Documentation

**相关条目**: set_temp_variable（Effect）；clamp_temp_variable（Trigger）；round_temp_variable（Trigger）；add_to_temp_variable（Trigger）；divide_temp_variable（Trigger）；modulo_temp_variable（Trigger）；multiply_temp_variable（Trigger）；set_temp_variable_to_random（Trigger）

---

## set_temp_variable_to_random

> 路径: Triggers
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

Source: Triggers Documentation

**相关条目**: set_temp_variable_to_random（Effect）；set_temp_variable（Trigger）；clamp_temp_variable（Trigger）；round_temp_variable（Trigger）；add_to_temp_variable（Trigger）；divide_temp_variable（Trigger）；modulo_temp_variable（Trigger）；multiply_temp_variable（Trigger）

---

## ships_in_area

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks for amount of ships in specified area

```pdx
ships_in_area = { area = 104 size > 14 }
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: area（Trigger）；is_in_home_area（Trigger）；any_home_area_neighbor_country（Trigger）；ships_in_state_ports（Trigger）；num_ships（Dynamic Variable）；destroy_ships（Effect）；num_ships_with_type（Dynamic Variable）

---

## ships_in_state_ports

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

checks for amount of ships in specified state's ports.

```pdx
ships_in_state_ports = {
	type = ship_category
	state = state_id (or scopped variable)
	size = 42
}
```

Source: Triggers Documentation

**相关条目**: ships_in_area（Trigger）；num_ships（Dynamic Variable）；destroy_ships（Effect）；num_ships_with_type（Dynamic Variable）；ships_at_battle_start（Modifier）；state（Trigger）

---

## skill

> 路径: Triggers
> **支持作用域**: CharacterCombatant
> **支持目标**: none

compare leader skill levels

```pdx
skill > 1
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: skill（Dynamic Variable）；skill_advantage（Trigger）；attack_skill_level（Trigger）；defense_skill_level（Trigger）；planning_skill_level（Trigger）；logistics_skill_level（Trigger）；skill_level（Dynamic Variable）；add_skill_level（Effect）

---

## skill_advantage

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

compare leader skill levels

```pdx
skill_advantage > 1
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: recon_advantage（Trigger）；skill（Trigger）；attack_skill_level（Trigger）；defense_skill_level（Trigger）；planning_skill_level（Trigger）；logistics_skill_level（Trigger）；skill_level（Dynamic Variable）

---

## state

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: THISROOTPREVFROMCAPITAL

check state id

```pdx
state = 10
state = var:state
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: State（Localization Object）；all_state（Trigger）；any_state（Trigger）；owns_state（Trigger）；is_in_state（Trigger）；any_state_in（Trigger）；any_state_of（Trigger）；all_core_state（Trigger）

---

## state_and_terrain_strategic_value

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: none

Checks for state strategic value

```pdx
state_and_terrain_strategic_value > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: state_and_terrain_strategic_value（Dynamic Variable）；state_strategic_value（Trigger）；state_<Building>_max_level_terrain_limit（Modifier）；strategic_state_location（Effect）；has_terrain（Trigger）；is_fighting_in_terrain（Trigger）；days_since_last_strategic_bombing（Trigger）

---

## state_population

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: none

check the population in the state

```pdx
state_population > 10000
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: state_population（Dynamic Variable）；state_population_k（Trigger）；monthly_population（Modifier）；recruitable_population（Modifier）；recruitable_population_factor（Modifier）；state（Trigger）；all_state（Trigger）

---

## state_population_k

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: none

check the population in the state in thousands (use to avoid variable overflows)

```pdx
state_population_k > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: state_population_k（Dynamic Variable）；state_population（Trigger）；monthly_population（Modifier）；recruitable_population（Modifier）；recruitable_population_factor（Modifier）；state（Trigger）；all_state（Trigger）

---

## state_strategic_value

> 路径: Triggers
> **支持作用域**: State
> **支持目标**: none

Checks for state strategic value

```pdx
state_strategic_value > 10
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: state_strategic_value（Dynamic Variable）；state_and_terrain_strategic_value（Trigger）；strategic_state_location（Effect）；days_since_last_strategic_bombing（Trigger）；strategic_bomb_visibility（Modifier）；strategic_province_location（Effect）；disable_strategic_redeployment（Modifier）

---

## stockpile_ratio

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Compares the ratio of equipment archetype in stockpile vs used. a value of 2 means we have double in stockpile of what is fielded or in training.

```pdx
stockpile_ratio = {
    archetype = infantry_equipment
    ratio > 0.5
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: add_equipment_to_stockpile（Effect）；ic_ratio（Trigger）；fuel_ratio（Trigger）；energy_ratio（Trigger）；strength_ratio（Trigger）；has_cavalry_ratio（Trigger）；conscription_ratio（Trigger）；has_artillery_ratio（Trigger）

---

## strength_ratio

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Compares the estimated army strength between the scope country and the one set with 'tag'

```pdx
strength_ratio = {
    tag = GER
    ratio > 1
}
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: naval_strength_ratio（Trigger）；enemies_strength_ratio（Trigger）；alliance_strength_ratio（Trigger）；enemies_naval_strength_ratio（Trigger）；fighting_army_strength_ratio（Trigger）；alliance_naval_strength_ratio（Trigger）

---

## subtract_from_temp_variable

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

Subtracts a value, a variable, or a math expression from a temporary variable.

### Examples

```pdx
subtract_from_temp_variable = { num_dogs = 5 }
```

```pdx
subtract_from_temp_variable = {
	num_dogs = { value = num_cats  multiply = 2 }
}
```

Source: Triggers Documentation

**相关条目**: subtract_from_temp_variable（Effect）；subtract_from_variable（Effect）；remove_from_temp_array（Trigger）；set_temp_variable（Trigger）；clamp_temp_variable（Trigger）；round_temp_variable（Trigger）；add_to_temp_variable（Trigger）；divide_temp_variable（Trigger）

---

## surrender_progress

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

check if a country is close to surrendering

```pdx
surrender_progress > 0.1
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: surrender_progress（Dynamic Variable）；surrender_limit（Modifier）；forced_surrender_limit（Modifier）；max_surrender_limit_offset（Modifier）；focus_progress（Trigger）；decryption_progress（Trigger）；compare_autonomy_progress_ratio（Trigger）

---

## tag

> 路径: Triggers
> **支持作用域**: CountryCharacterCombatant
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

country tag trigger

```pdx
tag = GER
tag = var:my_country
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: original_tag（Trigger）；has_cosmetic_tag（Trigger）；occupied_country_tag（Trigger）；all_country_with_original_tag（Trigger）；any_country_with_original_tag（Trigger）；any_country_with_original_tag_of（Trigger）；any_other_country_with_original_tag_of（Trigger）

---

## target_conscription_amount

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Checks the target conscription amount of the country.

```pdx
target_conscription_amount > 2000
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: conscription_ratio（Trigger）；current_conscription_amount（Trigger）；conscription（Modifier）；conscription_factor（Modifier）；civilwar_target（Trigger）；has_event_target（Trigger）；is_target_of_coup（Trigger）；resistance_target（Trigger）

---

## temperature

> 路径: Triggers
> **支持作用域**: Combatant
> **支持目标**: none

check combat province temperature

```pdx
temperature > 20
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

---

## threat

> 路径: Triggers
> **支持作用域**: Any
> **支持目标**: none

check the global threat value (world tension). 0-1 value

```pdx
threat > 0.5
```

Sources: Triggers Documentation HOI4 Wiki (https://hoi4.paradoxwikis.com/Triggers)

**相关条目**: threat（Dynamic Variable）；mine_threat（Trigger）；convoy_threat（Trigger）；add_threat（Effect）；add_named_threat（Effect）

---

## unit_organization

> 路径: Triggers
> **支持作用域**: Not listed
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Check scope unit organization status 0-1: Example unit_organization < 1

Source: Triggers Documentation

**相关条目**: set_unit_organization（Effect）；is_military_industrial_organization（Trigger）；all_military_industrial_organization（Trigger）；any_military_industrial_organization（Trigger）；has_military_industrial_organization（Trigger）；paradrop_organization_factor（Modifier）；every_military_industrial_organization（Effect）；random_military_industrial_organization（Effect）

---

## unit_strength

> 路径: Triggers
> **支持作用域**: Not listed
> **支持目标**: THISROOTPREVFROMOWNERCONTROLLEROCCUPIEDCAPITAL

Check scope unit strength status 0-1: Example unit_strength < 1

Source: Triggers Documentation

**相关条目**: strength_ratio（Trigger）；network_strength（Trigger）；naval_strength_ratio（Trigger）；enemies_strength_ratio（Trigger）；alliance_strength_ratio（Trigger）；naval_strength_comparison（Trigger）；enemies_naval_strength_ratio（Trigger）；fighting_army_strength_ratio（Trigger）

---

## war_length_with

> 路径: Triggers
> **支持作用域**: Country
> **支持目标**: none

Check number of months the country has been at war with X for Y months.

```pdx
war_length_with = { tag = X months > Y }
```

Source: Triggers Documentation

**相关条目**: longest_war_length（Trigger）；has_war_with（Trigger）；has_war_with_major（Trigger）；has_border_war_with（Trigger）；has_war_together_with（Trigger）；has_defensive_war_with（Trigger）；has_offensive_war_with（Trigger）

---
