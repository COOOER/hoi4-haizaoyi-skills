# HOI4 本地化对象 Localization Object 速查（含代码示例，15 条）

> 来源: https://hoi4doc.dev/  （官方脚本语法库，英文原文描述 + 代码示例）
> 用法: 关键字搜索 `grep -n "关键字" 本文件`；条目含**作用域 / 目标 / 代码示例 / 相关条目**。
> 中文含义速查另见技能内同主题简表（如 effects-list.md、modifiers-list-full.md、triggers-list.md）。

---

## Ace

> 路径: Localization Objects

### Properties (18)

- **GetCallsign** — Gets the callsign of the ace.
- **GetSheHeCap** — Gets She if the ace is a female, otherwise He.
- **GetHerHimCap** — Gets Her if the ace is a female, otherwise Him.
- **GetHerselfHimselfCap** — Gets Herself if the ace is a female, otherwise Himself.
- **GetHerHis** — Gets her if the ace is a female, otherwise his.
- **GetWing** — Gets the name of the wing the ace is in.
- **GetWingShort** — Gets the short name of the wing the ace is in.
- **GetHersHis** — Gets hers if the ace is a female, otherwise his.
- **GetSurname** — Gets the surname of the ace.
- **GetAceType** — Gets the type of the ace.
- **GetHersHisCap** — Gets Hers if the ace is a female, otherwise His.
- **GetName** — Gets the name of the ace.
- **GetSheHe** — Gets she if the ace is a female, otherwise he.
- **GetHerHim** — Gets her if the ace is a female, otherwise him.
- **GetHerselfHimself** — Gets herself if the ace is a female, otherwise himself.
- **GetFullName** — Gets the full name of the ace.
- **GetHerHisCap** — Gets Her if the ace is a female, otherwise His.
- **GetMissionRegion** — Gets the name of the region of the mission the ace is on.
### Promotions (1)

- **Owner** — Gets the owner country of the ace.
Source: Localization Objects Documentation

**相关条目**: add_ace（Effect）；air_ace_bonuses_factor（Modifier）；ace_effectiveness_factor（Modifier）；air_ace_generation_chance_factor（Modifier）

---

## Building

> 路径: Localization Objects

### Properties (1)

- **GetName** — Gets the name of the building.
### Promotions (0)

None documented.

Source: Localization Objects Documentation

**相关条目**: building_level（Dynamic Variable）；damage_building（Effect）；remove_building（Effect）；max_fuel_building（Modifier）；set_building_level（Effect）；free_building_slots（Trigger）；add_offsite_building（Effect）；local_building_slots（Modifier）

---

## Character

> 路径: Localization Objects

### Properties (13)

- **GetSheHeCap** — Gets the pronoun for the character with an initial capital letter.
- **GetHerHimCap** — Gets the pronoun for the character with an initial capital letter.
- **GetHerselfHimselfCap** — Gets the pronoun for the character with an initial capital letter.
- **GetHerHis** — Gets the pronoun for the character.
- **GetHersHis** — Gets the pronoun for the character.
- **GetIdeology** — Gets the ideology of the character.
- **GetHersHisCap** — Gets the pronoun for the character with an initial capital letter.
- **GetName** — Gets the name of the character.
- **GetSheHe** — Gets the pronoun for the character.
- **GetHerHim** — Gets the pronoun for the character.
- **GetHerselfHimself** — Gets the pronoun for the character.
- **GetIdeologyGroup** — Gets the ideology group of the character.
- **GetHerHisCap** — Gets the pronoun for the character with an initial capital letter.
### Promotions (1)

- **Owner** — Gets the owner country of the character.
Source: Localization Objects Documentation

**相关条目**: is_character（Trigger）；all_character（Trigger）；any_character（Trigger）；has_character（Trigger）；character_name（Localization Formatter）；every_character（Effect）；random_character（Effect）；retire_character（Effect）

---

## Country

> 路径: Localization Objects

### Properties (59)

- **GetLeader** — Gets the name of the current country's leader.
- **GetHerHimCap** — Gets Her if the current country's leader is female, otherwise Him.
- **GetChangeRateDesc** — Gets the change rate description of the current country's power balance.
- **GetHerHis** — Gets her if the current country's leader is female, otherwise his.
- **GetActiveRangeModDesc** — Gets the modifier description of the active range of the current country's power balance.
- **GetNonIdeologyNameDef** — Gets the definite name of the current country without considering ideology.
- **GetPowerBalanceModDesc** — Gets the modifier description of the current country's power balance.
- **GetNeutralParty** — Gets the neutral party of the current country.
- **GetHersHisCap** — Gets Hers if the current country's leader is female, otherwise His.
- **GetName** — Gets the name of the current country.
- **GetNameWithFlag** — Gets the name of the current country with its flag.
- **GetPowerBalanceName** — Gets the name of the current country's power balance.
- **GetRulingIdeologyNoun** — Gets the ideology of the current country's ruling party as a noun.
- **GetOldNameDef** — Gets the definite old name of the current country.
- **GetCommunistParty** — Gets the communist party of the current country.
- **GetDemocraticParty** — Gets the democratic party of the current country.
- **GetTag** — Gets the tag of the current country.
- **GetNonIdeologyAdjective** — Gets the adjective of the current country without considering ideology.
- **GetHerHisCap** — Gets Her if the current country's leader is female, otherwise His.
- **GetActiveRangeRuleDesc** — Gets the rule description of the active range of the current country's power balance.
- **GetActiveRangeActivationEffect** — Gets the activation effect description of the active range of the current country's power balance.
- **GetHerselfHimselfCap** — Gets Herself if the current country's leader is female, otherwise Himself.
- **GetSheHeCap** — Gets She if the current country's leader is female, otherwise He.
- **GetRulingParty** — Gets the name of the current country's ruling party.
- **GetDemocraticLeader** — Gets the name of the leader of the democratic party of the current country.
- **GetOldAdjectiveCap** — Gets the capitalized old adjective of the current country.
- **GetCommunistLeader** — Gets the name of the leader of the communistic party of the current country.
- **GetActiveRangeDeactivationEffect** — Gets the deactivation effect description of the active range of the current country's power balance.
- **GetTrendingSideName** — Gets the name of the trending side of the current country's power balance.
- **GetOldAdjective** — Gets the old adjective of the current country.
- **GetRulingIdeology** — Gets the ideology of the current country's ruling party.
- **GetPartySupport** — Gets the support of the current country's ruling party.
- **GetNonIdeologyName** — Gets the name of the current country without considering ideology.
- **GetManpower** — Gets the manpower of the current country.
- **GetNameDef** — Gets the definite name of the current country.
- **GetHersHis** — Gets hers if the current country's leader is female, otherwise his.
- **GetNameDefCap** — Gets the capitalized definite name of the current country.
- **GetSheHe** — Gets she if the current country's leader is female, otherwise he.
- **GetHerselfHimself** — Gets herself if the current country's leader is female, otherwise himself.
- **GetActiveRangeName** — Gets the name of the active range of the current country's power balance.
- **GetOldNameDefCap** — Gets the capitalized definite old name of the current country.
- **GetNeutralLeader** — Gets the name of the leader of the neutral party of the current country.
- **GetAdjective** — Gets the adjective of the current country.
- **GetAgency** — Gets the name of the current country's intelligence agency.
- **GetBopTrendTextIcon** — Gets the icon of the current country's balance of power trend.
- **GetNonIdeologyAdjectiveCap** — Gets the capitalized adjective of the current country without considering ideology.
- **GetAdjectiveCap** — Gets the capitalized adjective of the current country.
- **GetActiveSideName** — Gets the name of the active side of the current country's power balance.
- **GetFlag** — Gets the flag of the current country.
- **GetFactionName** — Gets the name of the current country's faction.
- **GetRightSideName** — Gets the name of the right side of the current country's power balance.
- **GetFascistParty** — Gets the fascist party of the current country.
- **GetLeftSideName** — Gets the name of the left side of the current country's power balance.
- **GetRulingPartyLong** — Gets the long name of the current country's ruling party.
- **GetHerHim** — Gets her if the current country's leader is female, otherwise him.
- **GetLastElection** — Gets the date of the last election in the current country.
- **GetNonIdeologyNameDefCap** — Gets the capitalized definite name of the current country without considering ideology.
- **GetFascistLeader** — Gets the name of the leader of the facist party of the current country.
- **GetOldName** — Gets the old name of the current country.
### Promotions (4)

- **OriginalCapital** — Gets the original capital state of the current country.
- **Capital** — Gets the capital state of the current country.
- **Overlord** — Gets the overlord country of the current country.
- **FactionLeader** — Gets the faction leader country of the current country.
Source: Localization Objects Documentation

**相关条目**: all_country（Trigger）；any_country（Trigger）；annex_country（Effect）；country_event（Effect）；every_country（Effect）；all_country_of（Trigger）；any_country_of（Trigger）；country_exists（Trigger）

---

## Faction

> 路径: Localization Objects

### Properties (1)

- **GetName** — Gets the name of the faction.
### Promotions (1)

- **Leader** — Gets the leader of the faction
Source: Localization Objects Documentation

**相关条目**: is_in_faction（Trigger）；leave_faction（Effect）；add_to_faction（Effect）；create_faction（Effect）；faction_leader（Dynamic Variable）；faction_members（Dynamic Variable）；add_faction_goal（Effect）

---

## IndustrialOrg

> 路径: Localization Objects

### Properties (1)

- **GetName** — Gets the name of the industrial organisation
### Promotions (1)

- **Owner** — Gets the owner country of the industrial organisation
Source: Localization Objects Documentation

**相关条目**: army_org（Modifier）；navy_org（Modifier）；army_org_factor（Modifier）；army_org_regain（Modifier）；navy_org_factor（Modifier）；local_org_regain（Modifier）；org_loss_when_moving（Modifier）；org_damage_multiplier（Modifier）

---

## LocalizationEnvironment

> 路径: Localization Objects

### Properties (0)

None documented.

### Promotions (4)

- **Faction** — Gets the faction in the localization environment.
- **Building** — Gets the building in the localization environment.
- **Province** — Gets the province in the localization environment.
- **Terrain** — Gets the terrain in the localization environment.
Source: Localization Objects Documentation

**相关条目**: Bindable Localization（Script Concept）；Formatted Localization（Script Concept）；Contextual Localization（Script Concept）

---

## Operation

> 路径: Localization Objects

### Properties (1)

- **GetName** — Gets the name of the operation.
### Promotions (6)

- **Target** — Gets the target country of the operation.
- **Initiator** — Gets the initiator country of the operation.
- **Operative0** — Gets the first operative of the operation.
- **Operative2** — Gets the third operative of the operation.
- **Operative1** — Gets the second operative of the operation.
- **Operative3** — Gets the fourth operative of the operation.
Source: Localization Objects Documentation

**相关条目**: operation_cost（Modifier）；operation_type（Dynamic Variable）；operation_state（Dynamic Variable）；is_operation_type（Trigger）；operation_country（Dynamic Variable）；operation_outcome（Modifier）；add_operation_token（Effect）；has_operation_token（Trigger）

---

## Province

> 路径: Localization Objects

### Properties (1)

- **GetName** — Gets the name of the province.
### Promotions (2)

- **Controller** — Gets the controlling country of the province
- **Terrain** — Gets the terrain of the province.
Source: Localization Objects Documentation

**相关条目**: province_vp（Trigger）；goto_province（Effect）；controls_province（Trigger）；set_province_name（Effect）；reset_province_name（Effect）；facility_province_id（Dynamic Variable）；province_controllers（Dynamic Variable）；add_province_modifier（Effect）

---

## PurchaseContract

> 路径: Localization Objects

### Properties (1)

- **GetDeliveredPayment** — Gets the delivered payment of the purchase contract.
### Promotions (2)

- **Buyer** — Gets the buyer country of the purchase contract.
- **Seller** — Gets the seller country of the purchase contract.
Source: Localization Objects Documentation

**相关条目**: any_purchase_contract（Trigger）；every_purchase_contract（Effect）；cancel_purchase_contract（Effect）；create_purchase_contract（Effect）；random_purchase_contract（Effect）；contract_contains_equipment（Trigger）；license_purchase_cost（Modifier）；all_purchase_contracts（Trigger）

---

## Scope

> 路径: Localization Objects

### Properties (4)

- **GetYear** — Gets the current game year.
- **GetDate** — Gets the current game date.
- **GetMonth** — Gets the current game month.
- **GetDateText** — Gets the current game date as a long string.
### Promotions (16)

- **Player** — Gets the player country.
- **This** — Does nothing.
- **THIS** — Does nothing.
- **Root** — Gets the root scope.
- **Operation** — Gets the operation of the current scope.
- **Unit** — Gets the unit of the current scope.
- **Ace** — Gets the ace of the current scope.
- **IndustrialOrganisation** — Gets the industrial organisation of the current scope.
- **Prev** — Gets the previous scope.
- **Character** — Gets the character of the current scope.
- **PurchaseContract** — Gets the purchase contract of the current scope.
- **Country** — Gets the country of the current scope.
- **From** — Gets the from scope.
- **SpecialProject** — Gets the special project of the current scope.
- **State** — Gets the state of the current scope.
- **Combatant** — Gets the combatant of the current scope.
Source: Localization Objects Documentation

**相关条目**: game scope（Collection Input）；scope_exists（Trigger）；for_each_scope_loop（Effect）；random_scope_in_array（Effect）

---

## SpecialProject

> 路径: Localization Objects

### Properties (1)

- **GetName** — Gets the name of the special project
### Promotions (1)

- **Owner** — Gets the owner country of the special project.
Source: Localization Objects Documentation

**相关条目**: complete_special_project（Effect）；is_special_project_completed（Trigger）；special_project_speed_factor（Modifier）；is_special_project_being_researched（Trigger）；special_project_facility_supply_consumption_factor（Modifier）；clr_project_flag（Effect）；has_project_flag（Trigger）；set_project_flag（Effect）

---

## State

> 路径: Localization Objects

### Properties (4)

- **GetID** — Gets the ID of the state.
- **GetCapitalVictoryPointName** — Gets the name of the capital victory point of the state.
- **GetName** — Gets the name of the state.
- **GetContinent** — Gets the name of the continent this state is in.
### Promotions (3)

- **Controller** — Gets the controller country of the state.
- **Occupied** — Gets the occupied country of the state.
- **Owner** — Gets the owner country of the state.
Source: Localization Objects Documentation

**相关条目**: state（Trigger）；all_state（Trigger）；any_state（Trigger）；goto_state（Effect）；owns_state（Trigger）；every_state（Effect）；is_in_state（Trigger）；state_event（Effect）

---

## Terrain

> 路径: Localization Objects

### Properties (1)

- **GetName** — Gets the name of the terrain.
### Promotions (0)

None documented.

Source: Localization Objects Documentation

**相关条目**: has_terrain（Trigger）；num_terrain_traits（Dynamic Variable）；is_fighting_in_terrain（Trigger）；sum_unit_terrain_modifier（Dynamic Variable）；terrain_penalty_reduction（Modifier）；terrain_trait_xp_gain_factor（Modifier）；state_and_terrain_strategic_value（Trigger）

---

## UnitLeader

> 路径: Localization Objects

### Properties (12)

- **GetLeaderSkill** — Gets the skill level of the unit leader.
- **GetSheHeCap** — Gets She if the unit leader is a female, otherwise He.
- **GetHerHimCap** — Gets Her if the unit leader is a female, otherwise Him.
- **GetHerselfHimselfCap** — Gets Herself if the unit leader is a female, otherwise Himself.
- **GetHerHis** — Gets her if the unit leader is a female, otherwise his.
- **GetName** — Gets the name of the unit leader.
- **GetSheHe** — Gets she if the unit leader is a female, otherwise he.
- **GetHerHim** — Gets her if the unit leader is a female, otherwise him.
- **GetHerselfHimself** — Gets herself if the unit leader is a female, otherwise himself.
- **GetRank** — Gets the rank of the unit leader.
- **GetCodeName** — Gets the codename of the operative leader.
- **GetHerHisCap** — Gets Her if the unit leader is a female, otherwise His.
### Promotions (1)

- **Owner** — Gets the owner country of the unit leader.
Source: Localization Objects Documentation

**相关条目**: is_unit_leader（Trigger）；all_unit_leader（Trigger）；any_unit_leader（Trigger）；has_unit_leader（Trigger）；every_unit_leader（Effect）；unit_leader_event（Effect）；random_unit_leader（Effect）；remove_unit_leader（Effect）

---
