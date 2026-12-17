# HOI4 控制台命令 Console Command 速查（含代码示例，430 条）

> 来源: https://hoi4doc.dev/  （官方脚本语法库，英文原文描述 + 代码示例）
> 用法: 关键字搜索 `grep -n "关键字" 本文件`；条目含**作用域 / 目标 / 代码示例 / 相关条目**。
> 中文含义速查另见技能内同主题简表（如 effects-list.md、modifiers-list-full.md、triggers-list.md）。

---

## 3dstats

> 路径: Console Commands
> **种类**: Console Command

Toggles 3D Stats

Source: Console Commands Documentation

---

## acclimatization

> 路径: Console Commands
> **种类**: Console Command
> **别名**: acc

Sets the acclimatization on a division(s).

### Arguments

- <climate_name>
- <value 0-100>

Source: Console Commands Documentation

---

## add_autonomy

> 路径: Console Commands
> **种类**: Console Command

No description in the documentation.

Source: Console Commands Documentation

---

## add_cic_bank

> 路径: Console Commands
> **种类**: Console Command
> **别名**: stonkscicbank

Add CIC to the CIC bank (negative value subtracts)

### Arguments

- <value>

Source: Console Commands Documentation

---

## add_core

> 路径: Console Commands
> **种类**: Console Command

Add core

### Arguments

- <Province ID>

Source: Console Commands Documentation

**相关条目**: remove_core（Console Command）

---

## add_critical_hit

> 路径: Console Commands
> **种类**: Console Command

add critical hit to selected ships

### Arguments

- <critical_hit_name>

Source: Console Commands Documentation

**相关条目**: clear_critical_hits（Console Command）

---

## add_diplo

> 路径: Console Commands
> **种类**: Console Command

Adds diplomatic entroute

Source: Console Commands Documentation

---

## add_equipment

> 路径: Console Commands
> **种类**: Console Command
> **别名**: ae

Gives player amount of equipment that has the specified name

### Arguments

- equipment amount
- equipment name

Source: Console Commands Documentation

**相关条目**: ai_force_equipment（Console Command）；dump_equipment_loc（Console Command）；add_latest_equipment（Console Command）

---

## add_exile_manpower

> 路径: Console Commands
> **种类**: Console Command

Adds legitimacy to specified tag. add_legitimacy TAG amount

### Arguments

- <TAG>
- <value>

Source: Console Commands Documentation

**相关条目**: manpower（Console Command）

---

## add_fake_armies

> 路径: Console Commands
> **种类**: Console Command

Creates fake intel armies for the player

Source: Console Commands Documentation

---

## add_fleet_arrow

> 路径: Console Commands
> **种类**: Console Command

Add an arrow around a strategic region

### Arguments

- color

Source: Console Commands Documentation

---

## add_ideas

> 路径: Console Commands
> **种类**: Console Command

Adds ideas (ministers or national spirits) with <ID> to the country. Use 'all' to add them all

### Arguments

- all|<idea1> <idea2> ...>

Source: Console Commands Documentation

**相关条目**: list_ideas（Console Command）；remove_ideas（Console Command）

---

## add_intel

> 路径: Console Commands
> **种类**: Console Command

Set the values of a static intel pool against a specific country. E.g. `add_intel GER POL army=10`

Source: Console Commands Documentation

**相关条目**: clear_intel_pools（Console Command）；print_radar_intel（Console Command）；grow_intel_network（Console Command）；print_intel_values（Console Command）；print_intel_network（Console Command）；IntelNetwork.Instant（Console Command）

---

## add_latest_equipment

> 路径: Console Commands
> **种类**: Console Command
> **别名**: ale

Gives player amount of latest equipment variants

### Arguments

- equipment amount

Source: Console Commands Documentation

**相关条目**: add_equipment（Console Command）；ai_force_equipment（Console Command）；dump_equipment_loc（Console Command）

---

## add_legitimacy

> 路径: Console Commands
> **种类**: Console Command

Adds legitimacy to specified tag. add_legitimacy TAG amount

### Arguments

- <TAG>
- <value>

Source: Console Commands Documentation

---

## add_mines

> 路径: Console Commands
> **种类**: Console Command
> **别名**: mines

Add naval mines to selected region(s)

### Arguments

- <Amount of naval mines>

Source: Console Commands Documentation

---

## add_opinion

> 路径: Console Commands
> **种类**: Console Command

Add opinion to/from tag

### Arguments

- <Country tag>

Source: Console Commands Documentation

**相关条目**: reduce_opinion（Console Command）

---

## add_party_popularity

> 路径: Console Commands
> **种类**: Console Command

Adds party popularity for specified party to the current country

### Arguments

- <party>
- <amount>

Source: Console Commands Documentation

**相关条目**: set_ruling_party（Console Command）

---

## add_rain

> 路径: Console Commands
> **种类**: Console Command

Adds rain to the selected province

### Arguments

- <rain_amount>

Source: Console Commands Documentation

---

## add_snow

> 路径: Console Commands
> **种类**: Console Command

Adds snow to the selected province

### Arguments

- <snow_amount>

Source: Console Commands Documentation

---

## add_stability

> 路径: Console Commands
> **种类**: Console Command
> **别名**: st

Gives/removes stability from player

### Arguments

- unity amount

Source: Console Commands Documentation

---

## add_subsidies

> 路径: Console Commands
> **种类**: Console Command

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: add_subsidies_second（Console Command）

---

## add_subsidies_second

> 路径: Console Commands
> **种类**: Console Command

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: add_subsidies（Console Command）

---

## add_tech

> 路径: Console Commands
> **种类**: Console Command

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: clear_tech（Console Command）；ShowTechBonus（Console Command）

---

## add_temp_supply_node

> 路径: Console Commands
> **种类**: Console Command

Add temp supply node

Source: Console Commands Documentation

**相关条目**: debug_validate_supply（Console Command）；supply_toggle_flow_penalties（Console Command）；supply_debug.show_debug_rivers（Console Command）；supply_debug.show_debug_lines_rail（Console Command）；supply_debug.show_debug_lines_train（Console Command）；supply_debug.show_debug_lines_supply（Console Command）

---

## add_war_support

> 路径: Console Commands
> **种类**: Console Command
> **别名**: ws

Gives/removes war support from player

### Arguments

- unity amount

Source: Console Commands Documentation

**相关条目**: prep_for_war（Console Command）；war_relations（Console Command）；build_war_blobs（Console Command）

---

## AddFunds

> 路径: Console Commands
> **种类**: Console Command
> **别名**: mio.AddFundsIndustrialOrganisation.AddFunds

Add funds to one or all Military Industrial Organisations

ex:

AddFunds org_token 2000

AddFunds org_token // default added funds is NDefines::NIndustrialOrganisation::FUNDS_FOR_SIZE_UP

AddFunds 2000 // Funds added to all the player's MIOs

AddFunds // default funds amount added to all the player's MIOs

### Arguments

- <Industrial Organisation token> (optional)
- <Funds amount> (optional)

Source: Console Commands Documentation

---

## AddSize

> 路径: Console Commands
> **种类**: Console Command
> **别名**: mio.AddSizeIndustrialOrganisation.AddSize

Add sizes to one or all Military Industrial Organisations.

ex:

AddSize org_token 2

AddSize org_token // adds 1 size

AddSize 2 // adds input size to all the player's MIOs

AddSize // adds 1 size to all the player's MIOs

### Arguments

- <Industrial Organisation token> (optional)
- <capacity amount> (optional)

Source: Console Commands Documentation

---

## AddTaskCapacity

> 路径: Console Commands
> **种类**: Console Command
> **别名**: mio.AddTaskCapacityIndustrialOrganisation.AddTaskCapacity

Add task capacity to one or all Military Industrial Organisations.

Value can be negative but final task capacity will be capped at 0.

ex:

AddTaskCapacity org_token 2

AddTaskCapacity org_token // adds 1 capacity

AddTaskCapacity 2 // adds input capacity to all the player's MIOs

AddTaskCapacity // adds 1 capacity to all the player's MIOs

### Arguments

- <Industrial Organisation token> (optional)
- <capacity amount> (optional)

Source: Console Commands Documentation

**相关条目**: dbg_task_force_role_insignia_assignment（Console Command）

---

## Agency.AutoComplete

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Focus.AutoComplete（Console Command）；auto_unpause（Console Command）；Agency.Instant（Console Command）；Agency.InstantSlotUnlock（Console Command）；Agency.KeepExcessOperatives（Console Command）

---

## Agency.Instant

> 路径: Console Commands
> **种类**: Console Command

Activates Operation.Instant, IntelNetwork.Instant, Agency.InstantSlotUnlock and Agency.Autocomplete

Source: Console Commands Documentation

**相关条目**: Agency.InstantSlotUnlock（Console Command）；sp_instant（Console Command）；instant_prepare（Console Command）；instant_wargoal（Console Command）；Operation.Instant（Console Command）；IntelNetwork.Instant（Console Command）；Agency.AutoComplete（Console Command）；Agency.KeepExcessOperatives（Console Command）

---

## Agency.InstantSlotUnlock

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Agency.Instant（Console Command）；sp_instant（Console Command）；instant_prepare（Console Command）；instant_wargoal（Console Command）；faction_goal_slot（Console Command）；Operation.Instant（Console Command）；IntelNetwork.Instant（Console Command）；sp_unlock_all（Console Command）

---

## Agency.KeepExcessOperatives

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Agency.Instant（Console Command）；Agency.AutoComplete（Console Command）；Agency.InstantSlotUnlock（Console Command）

---

## ai

> 路径: Console Commands
> **种类**: Console Command

Toggles the AI on or off

Source: Console Commands Documentation

---

## ai_accept

> 路径: Console Commands
> **种类**: Console Command
> **别名**: yesman

Toggles AI always accept diplomacy

Source: Console Commands Documentation

---

## ai_dump

> 路径: Console Commands
> **种类**: Console Command
> **别名**: aidump

Dump AI data to log file

Source: Console Commands Documentation

**相关条目**: oos_dump（Console Command）；timer_dump（Console Command）；ai_front_dump（Console Command）；dump_checksum（Console Command）；dump_equipment_loc（Console Command）；dump_cached_random_logs（Console Command）；dump_garrison_templates（Console Command）；dump_synchronized_members（Console Command）

---

## ai_force_equipment

> 路径: Console Commands
> **种类**: Console Command

Force the AI to only spend army XP on equipment design

Source: Console Commands Documentation

**相关条目**: ai_force_template（Console Command）；debug_force_capitulate（Console Command）；force_operative_detection（Console Command）；dbg_task_force_role_insignia_assignment（Console Command）；add_equipment（Console Command）；dump_equipment_loc（Console Command）；add_latest_equipment（Console Command）

---

## ai_force_template

> 路径: Console Commands
> **种类**: Console Command

Force the AI to only spend army XP on template design

Source: Console Commands Documentation

**相关条目**: ai_force_equipment（Console Command）；debug_force_capitulate（Console Command）；force_operative_detection（Console Command）；dbg_task_force_role_insignia_assignment（Console Command）

---

## ai_front_dump

> 路径: Console Commands
> **种类**: Console Command
> **别名**: aifrontdump

Dump AI front data to log file, needs to have a unit selected

Source: Console Commands Documentation

**相关条目**: ai_front_id（Console Command）；debug_front_sections（Console Command）；debug_off_front_snap（Console Command）；ai_dump（Console Command）；oos_dump（Console Command）；timer_dump（Console Command）；dump_checksum（Console Command）；dump_equipment_loc（Console Command）

---

## ai_front_id

> 路径: Console Commands
> **种类**: Console Command

Get the address of selected group's front debug id

Source: Console Commands Documentation

**相关条目**: ai_front_dump（Console Command）；debug_front_sections（Console Command）；debug_off_front_snap（Console Command）

---

## ai_idea_desire_log

> 路径: Console Commands
> **种类**: Console Command

Prints AI desire for ideas to log. For Current country only.

Source: Console Commands Documentation

**相关条目**: test_log（Console Command）；ai_pp_log（Console Command）；ai_research_log（Console Command）；log_advisor_trait_errors（Console Command）

---

## ai_invasion

> 路径: Console Commands
> **种类**: Console Command

Toggles AI AI naval invasions

Source: Console Commands Documentation

**相关条目**: bypass_invasion_superiority_check（Console Command）

---

## ai_pp_log

> 路径: Console Commands
> **种类**: Console Command

Prints AI use of PP to log

Source: Console Commands Documentation

**相关条目**: test_log（Console Command）；ai_research_log（Console Command）；ai_idea_desire_log（Console Command）；log_advisor_trait_errors（Console Command）

---

## ai_research_log

> 路径: Console Commands
> **种类**: Console Command

Toggles ai research logging

Source: Console Commands Documentation

**相关条目**: test_log（Console Command）；ai_pp_log（Console Command）；ai_idea_desire_log（Console Command）；log_advisor_trait_errors（Console Command）；research（Console Command）；research_fast（Console Command）；sp_research_all（Console Command）；research_on_icon_click（Console Command）

---

## ai_trace

> 路径: Console Commands
> **种类**: Console Command

Toggles the AI Trace window

Source: Console Commands Documentation

---

## aircombat

> 路径: Console Commands
> **种类**: Console Command
> **别名**: airc

Spawns an air combat in desired location.

### Arguments

- <scenario name>
- <result name>
- <province id>
- <state id with airbase>
- <state id with airbase>
- <equipment type>
- <equipment type>
- [equipment creator country]
- [equipment creator country]

Source: Console Commands Documentation

---

## airealism

> 路径: Console Commands
> **种类**: Console Command

Enable realistic AI

Source: Console Commands Documentation

---

## aiview

> 路径: Console Commands
> **种类**: Console Command

Enable AI debug info

Source: Console Commands Documentation

---

## allowdiplo

> 路径: Console Commands
> **种类**: Console Command
> **别名**: adiplonocb

Allows to use all diplomatic actions for no matter the rules.

Source: Console Commands Documentation

---

## allowideas

> 路径: Console Commands
> **种类**: Console Command

Allows to learn all ideas.

Source: Console Commands Documentation

---

## allowoperations

> 路径: Console Commands
> **种类**: Console Command

Allows to execute all operations.

Source: Console Commands Documentation

---

## allowtraits

> 路径: Console Commands
> **种类**: Console Command

Allows to learn all traits.

Source: Console Commands Documentation

---

## analyzetheatres

> 路径: Console Commands
> **种类**: Console Command
> **别名**: anth

Analyze theatres for errors.

Source: Console Commands Documentation

---

## annex

> 路径: Console Commands
> **种类**: Console Command

Begin annex/annexes the specified tag

### Arguments

- <Target Country Tag>

Source: Console Commands Documentation

---

## armageddon

> 路径: Console Commands
> **种类**: Console Command

Deliver a thermonuclear strike to every state in the game.

Source: Console Commands Documentation

---

## Audio.Compressor

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Audio.Debug（Console Command）；Audio.PlayEffect（Console Command）；Audio.Debug.ExtendedRange（Console Command）

---

## Audio.Debug

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Audio.Debug.ExtendedRange（Console Command）；Audio.Compressor（Console Command）；Audio.PlayEffect（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）

---

## Audio.Debug.ExtendedRange

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Audio.Debug（Console Command）；Audio.Compressor（Console Command）；Audio.PlayEffect（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）

---

## Audio.PlayEffect

> 路径: Console Commands
> **种类**: Console Command

Play the specified sound effect

### Arguments

- effect_name

Source: Console Commands Documentation

**相关条目**: Audio.Debug（Console Command）；Audio.Compressor（Console Command）；Audio.Debug.ExtendedRange（Console Command）；BattleSound.PlayBackground（Console Command）；effect（Console Command）；eval_effect（Console Command）；PostEffectVolumes.Draw（Console Command）；PostEffectVolumes.Default（Console Command）

---

## auto_unpause

> 路径: Console Commands
> **种类**: Console Command

Auto-unpause at given speed (1-5) when clients catch up. No argument to disable.

### Arguments

- [speed 1-5]

Source: Console Commands Documentation

**相关条目**: Focus.AutoComplete（Console Command）；Agency.AutoComplete（Console Command）

---

## BattleSound.Debug

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: BattleSound.PlayBackground（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）

---

## BattleSound.PlayBackground

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: BattleSound.Debug（Console Command）；Audio.PlayEffect（Console Command）

---

## bloom

> 路径: Console Commands
> **种类**: Console Command

Toggles bloom

Source: Console Commands Documentation

**相关条目**: debug_bloom（Console Command）

---

## bop_add

> 路径: Console Commands
> **种类**: Console Command

Changes the value of the specified power balance.

### Arguments

- <ID>
- <value>

Source: Console Commands Documentation

**相关条目**: bop_set（Console Command）；bop_show（Console Command）；bop_rmmod（Console Command）；bop_addmod（Console Command）；bop_remove（Console Command）

---

## bop_addmod

> 路径: Console Commands
> **种类**: Console Command

Adds static modifier to a power balance.

### Arguments

- <ID>
- <ModID>

Source: Console Commands Documentation

**相关条目**: bop_add（Console Command）；bop_set（Console Command）；bop_show（Console Command）；bop_rmmod（Console Command）；bop_remove（Console Command）

---

## bop_remove

> 路径: Console Commands
> **种类**: Console Command

Deactivates a power balance for the current country.

### Arguments

- <ID>

Source: Console Commands Documentation

**相关条目**: bop_add（Console Command）；bop_set（Console Command）；bop_show（Console Command）；bop_rmmod（Console Command）；bop_addmod（Console Command）

---

## bop_rmmod

> 路径: Console Commands
> **种类**: Console Command

Removes static modifier from a power balance.

### Arguments

- <ID>
- <ModID>

Source: Console Commands Documentation

**相关条目**: bop_add（Console Command）；bop_set（Console Command）；bop_show（Console Command）；bop_addmod（Console Command）；bop_remove（Console Command）

---

## bop_set

> 路径: Console Commands
> **种类**: Console Command

Activates a power balance for the current country.

### Arguments

- <ID>

Source: Console Commands Documentation

**相关条目**: bop_add（Console Command）；bop_show（Console Command）；bop_rmmod（Console Command）；bop_addmod（Console Command）；bop_remove（Console Command）

---

## bop_show

> 路径: Console Commands
> **种类**: Console Command

Shows current country's active power balances.

Source: Console Commands Documentation

**相关条目**: bop_add（Console Command）；bop_set（Console Command）；bop_rmmod（Console Command）；bop_addmod（Console Command）；bop_remove（Console Command）；show_medal（Console Command）；show_ships（Console Command）；show_ribbon（Console Command）

---

## BorderLOD.Threaded

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: ShowBorderTypes（Console Command）

---

## browser

> 路径: Console Commands
> **种类**: Console Command

Show browser window

### Arguments

- url

Source: Console Commands Documentation

---

## build_war_blobs

> 路径: Console Commands
> **种类**: Console Command

Prints a list of all your wars

Source: Console Commands Documentation

**相关条目**: prep_for_war（Console Command）；war_relations（Console Command）；add_war_support（Console Command）

---

## building_health

> 路径: Console Commands
> **种类**: Console Command
> **别名**: bhealth

Changes specified building health

### Arguments

- <building type>
- <state or prov id>
- <building level>
- <health to add>

Source: Console Commands Documentation

---

## bypass_invasion_superiority_check

> 路径: Console Commands
> **种类**: Console Command
> **别名**: bisc

Ignore superiority in the strategic areas crossed by a naval invasion order

Source: Console Commands Documentation

**相关条目**: loc_check（Console Command）；loc_check_events（Console Command）；loc_check_focuses（Console Command）；loc_check_decisions（Console Command）；loc_check_modifiers（Console Command）；loc_check_characters（Console Command）；loc_check_national_spirits（Console Command）；ai_invasion（Console Command）

---

## cameraclamp

> 路径: Console Commands
> **种类**: Console Command

Toggles the camera clamping

Source: Console Commands Documentation

---

## capture_commander

> 路径: Console Commands
> **种类**: Console Command

Capture an enemy commander for the player country. <province_id> is required if the commander is not deployed.

### Arguments

- <owner_tag>
- <leader>

Source: Console Commands Documentation

---

## cityreload

> 路径: Console Commands
> **种类**: Console Command

Reloads the cities

Source: Console Commands Documentation

---

## civilwar

> 路径: Console Commands
> **种类**: Console Command

Spawns a civil war

### Arguments

- <ideology>
- [target country tag]

Source: Console Commands Documentation

---

## clear_critical_hits

> 路径: Console Commands
> **种类**: Console Command

clear all critical hits

Source: Console Commands Documentation

**相关条目**: add_critical_hit（Console Command）

---

## clear_intel_pools

> 路径: Console Commands
> **种类**: Console Command

Reset the specified intel pool

Source: Console Commands Documentation

**相关条目**: add_intel（Console Command）；print_radar_intel（Console Command）；grow_intel_network（Console Command）；print_intel_values（Console Command）；print_intel_network（Console Command）；IntelNetwork.Instant（Console Command）

---

## clear_tech

> 路径: Console Commands
> **种类**: Console Command

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: add_tech（Console Command）；ShowTechBonus（Console Command）

---

## collaboration

> 路径: Console Commands
> **种类**: Console Command

Adds collaborations against selected country. Right click to select a country and use "collaboration 0.3

Source: Console Commands Documentation

---

## collision

> 路径: Console Commands
> **种类**: Console Command
> **别名**: debug_collision

Toggles debug display of normals/bounding boxes/collision

Source: Console Commands Documentation

---

## combat_analyzer

> 路径: Console Commands
> **种类**: Console Command

Runs a combat between the 2 OOBs owned by the two TAGs either until done or for the specified number of days.

Using <num runs> the combat will be run multiple times and the averages are printed

### Arguments

- <TAG1>
- <TAG2>
- <OOB1>
- <OOB2>
- <num runs> OPTIONAL
- <num days> OPTIONAL

Source: Console Commands Documentation

**相关条目**: Debug.OldCombat（Console Command）

---

## combatsound

> 路径: Console Commands
> **种类**: Console Command

How often does the combat view give a random sound? 0-50

Source: Console Commands Documentation

---

## combattest

> 路径: Console Commands
> **种类**: Console Command

combat simulation process

Source: Console Commands Documentation

---

## compare_to_last_checksum

> 路径: Console Commands
> **种类**: Console Command

Compare current checksum with the most recent dump

Source: Console Commands Documentation

**相关条目**: dump_checksum（Console Command）

---

## compliance

> 路径: Console Commands
> **种类**: Console Command

increases decreases compliance in a state

### Arguments

- amount

Source: Console Commands Documentation

---

## CounterIntelligence.TestShieldColors

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: test（Console Command）；test_log（Console Command）；test_save_mode（Console Command）；test_naval_move_danger（Console Command）；operation_test_phase_selection（Console Command）

---

## cp

> 路径: Console Commands
> **种类**: Console Command

Gives command power to player

### Arguments

- CP amount

Source: Console Commands Documentation

---

## CrashReporter.DeleteCrashData

> 路径: Console Commands
> **种类**: Console Command

Delete local crash dumps older than X days.

Source: Console Commands Documentation

**相关条目**: CrashReporter.SimulateCrash（Console Command）；debug_crash（Console Command）；Debug.DeleteUnitEachTick（Console Command）

---

## CrashReporter.SimulateCrash

> 路径: Console Commands
> **种类**: Console Command

Simulates a crash (resulting in the game exiting).

Source: Console Commands Documentation

**相关条目**: CrashReporter.DeleteCrashData（Console Command）；debug_crash（Console Command）

---

## createarmygroup

> 路径: Console Commands
> **种类**: Console Command

Create field marshal group from selected groups

Source: Console Commands Documentation

---

## createlean

> 路径: Console Commands
> **种类**: Console Command

Create LEAN textures

Source: Console Commands Documentation

---

## ct

> 路径: Console Commands
> **种类**: Console Command

Puts timer info in clipboard

Source: Console Commands Documentation

---

## damage_units

> 路径: Console Commands
> **种类**: Console Command

Damage or heal selected units or units under pointer if there is none selected. Enter 1 argument to apply damage for both types, two for individual both types

### Arguments

- <org>
- <str>
- <num>

Source: Console Commands Documentation

**相关条目**: railwaygun_damage（Console Command）

---

## dbg_enable_scripted_gui

> 路径: Console Commands
> **种类**: Console Command

Enables scripted GUIs

### Arguments

- <scope>

Source: Console Commands Documentation

**相关条目**: dbg_prov（Console Command）；enable_ai（Console Command）；enable_weather（Console Command）；dbg_tf_fulfillment（Console Command）；dbg_task_force_role_insignia_assignment（Console Command）

---

## dbg_prov

> 路径: Console Commands
> **种类**: Console Command

Sets type of debugging information on provinces.

### Arguments

- <int>

Source: Console Commands Documentation

**相关条目**: dbg_tf_fulfillment（Console Command）；dbg_enable_scripted_gui（Console Command）；dbg_task_force_role_insignia_assignment（Console Command）

---

## dbg_task_force_role_insignia_assignment

> 路径: Console Commands
> **种类**: Console Command
> **别名**: tfria

print the role that would be deduced for the selected task force

Source: Console Commands Documentation

**相关条目**: emulate_ai_operative_assignment（Console Command）；dbg_prov（Console Command）；dbg_tf_fulfillment（Console Command）；dbg_enable_scripted_gui（Console Command）；AddTaskCapacity（Console Command）；ai_force_template（Console Command）；ai_force_equipment（Console Command）；debug_force_capitulate（Console Command）

---

## dbg_tf_fulfillment

> 路径: Console Commands
> **种类**: Console Command

Show the managed fulfillment of a taskforce (exepected number of ships after all ships have been merged in)

Source: Console Commands Documentation

**相关条目**: dbg_prov（Console Command）；dbg_enable_scripted_gui（Console Command）；dbg_task_force_role_insignia_assignment（Console Command）

---

## debug

> 路径: Console Commands
> **种类**: Console Command

Toggle debug mode on/off.

Source: Console Commands Documentation

**相关条目**: debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）；debug_lines（Console Command）

---

## Debug.DeleteUnitEachTick

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: debug_unit_entity（Console Command）；set_debug_unit_controller（Console Command）；debug_unit_controller_weights（Console Command）；CrashReporter.DeleteCrashData（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）

---

## Debug.OldCombat

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: combat_analyzer（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）

---

## debug_achievements

> 路径: Console Commands
> **种类**: Console Command

Enables popups for achievements to debug them

Source: Console Commands Documentation

**相关条目**: debug_achievements_clear（Console Command）；debug_custom_achievements（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）

---

## debug_achievements_clear

> 路径: Console Commands
> **种类**: Console Command

Clear all achievements and user stats

Source: Console Commands Documentation

**相关条目**: debug_achievements（Console Command）；debug_custom_achievements（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）

---

## debug_air_vs_land

> 路径: Console Commands
> **种类**: Console Command
> **别名**: dbg_cas

Toggle debug mode for air vs land combat.

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_army_entity

> 路径: Console Commands
> **种类**: Console Command
> **别名**: dae

Shows debug entity for all armies

Source: Console Commands Documentation

**相关条目**: debug_unit_entity（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）

---

## debug_assert

> 路径: Console Commands
> **种类**: Console Command

Toggles asserts on/off

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_bloom

> 路径: Console Commands
> **种类**: Console Command

Toggles Bloom on/off

Source: Console Commands Documentation

**相关条目**: bloom（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_crash（Console Command）

---

## debug_borders

> 路径: Console Commands
> **种类**: Console Command

Toggles Borders on/off

Source: Console Commands Documentation

**相关条目**: Draw.Borders（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）

---

## debug_checkportraitssanity

> 路径: Console Commands
> **种类**: Console Command

Analyse all characters' portraits and write failures in error log

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_cities

> 路径: Console Commands
> **种类**: Console Command

Toggles Cities painting mode on/off

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_crash

> 路径: Console Commands
> **种类**: Console Command
> **别名**: crash

Crash!

Source: Console Commands Documentation

**相关条目**: CrashReporter.SimulateCrash（Console Command）；CrashReporter.DeleteCrashData（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）

---

## debug_custom_achievements

> 路径: Console Commands
> **种类**: Console Command

For testing custom achievements, clear completion status (delete files on cloud storage) and reload mod achievement files

Source: Console Commands Documentation

**相关条目**: debug_achievements（Console Command）；debug_achievements_clear（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）

---

## debug_diploactions

> 路径: Console Commands
> **种类**: Console Command

Start Counting diplomatic actions

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_dumpdiploactions

> 路径: Console Commands
> **种类**: Console Command

Dump diplomatic action data to game log

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_dumpevents

> 路径: Console Commands
> **种类**: Console Command

Dump Event data to game log

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_entities

> 路径: Console Commands
> **种类**: Console Command

Toggles Debug entities

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_events

> 路径: Console Commands
> **种类**: Console Command

Start Counting events

Source: Console Commands Documentation

**相关条目**: loc_check_events（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）

---

## debug_force_capitulate

> 路径: Console Commands
> **种类**: Console Command
> **别名**: dfc

forces capitulation of a country on next daily tick

### Arguments

- <tag>

Source: Console Commands Documentation

**相关条目**: ai_force_template（Console Command）；ai_force_equipment（Console Command）；force_operative_detection（Console Command）；dbg_task_force_role_insignia_assignment（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）

---

## debug_front_sections

> 路径: Console Commands
> **种类**: Console Command
> **别名**: dbg_fs

Visual debug of theatres, fronts and sections.

### Arguments

- <Theatre index>
- <Front index>
- <Section index>

Source: Console Commands Documentation

**相关条目**: debug_off_front_snap（Console Command）；ai_front_id（Console Command）；ai_front_dump（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）

---

## debug_fronts

> 路径: Console Commands
> **种类**: Console Command

Toggles interpolated fronts debug

Source: Console Commands Documentation

**相关条目**: fronts（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）

---

## debug_info

> 路径: Console Commands
> **种类**: Console Command

Toggles Debug info

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）；debug_lines（Console Command）

---

## debug_lines

> 路径: Console Commands
> **种类**: Console Command

Toggles Debuglines

Source: Console Commands Documentation

**相关条目**: supply_debug.show_debug_lines_rail（Console Command）；supply_debug.show_debug_lines_train（Console Command）；supply_debug.show_debug_lines_supply（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）

---

## debug_lockcamera

> 路径: Console Commands
> **种类**: Console Command

Toggles Camera locked on/off

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_nogui

> 路径: Console Commands
> **种类**: Console Command

Toggles GUI on/off

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_nomouse

> 路径: Console Commands
> **种类**: Console Command

Toggles mouse scrollwheel on/off

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_norender

> 路径: Console Commands
> **种类**: Console Command

Toggle rendering of map

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_off_front_snap

> 路径: Console Commands
> **种类**: Console Command
> **别名**: dbg_fsnap

Toggles offensive fronts snapping debug

Source: Console Commands Documentation

**相关条目**: debug_front_sections（Console Command）；ai_front_id（Console Command）；ai_front_dump（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）

---

## debug_orders_tree

> 路径: Console Commands
> **种类**: Console Command
> **别名**: dot

Print out debug about orders chain.

Source: Console Commands Documentation

**相关条目**: Draw.Tree（Console Command）；Tree.MipLevels（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）

---

## debug_particle

> 路径: Console Commands
> **种类**: Console Command

Toggles Particles Debug info

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_postfx

> 路径: Console Commands
> **种类**: Console Command

Toggles PostFX on/off

Source: Console Commands Documentation

**相关条目**: Draw.Postfx（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）

---

## debug_rivers

> 路径: Console Commands
> **种类**: Console Command

Toggles Rivers on/off

Source: Console Commands Documentation

**相关条目**: supply_debug.show_debug_rivers（Console Command）；Draw.Rivers（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）

---

## debug_show_event_ID

> 路径: Console Commands
> **种类**: Console Command

Shows event ID

Source: Console Commands Documentation

**相关条目**: supply_debug.show_debug_rivers（Console Command）；supply_debug.show_debug_lines_rail（Console Command）；supply_debug.show_debug_lines_train（Console Command）；supply_debug.show_debug_lines_supply（Console Command）；event（Console Command）；bop_show（Console Command）；show_medal（Console Command）；show_ships（Console Command）

---

## debug_sky

> 路径: Console Commands
> **种类**: Console Command

Toggles Sky on/off

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）；debug_lines（Console Command）

---

## debug_smooth

> 路径: Console Commands
> **种类**: Console Command

Toggle framesmoothing

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_tactics

> 路径: Console Commands
> **种类**: Console Command

Toggle visibility of debug tooltip for tactics

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_terrain

> 路径: Console Commands
> **种类**: Console Command

Toggles Terrain on/off

Source: Console Commands Documentation

**相关条目**: Draw.Terrain（Console Command）；Terrain.MipLevels（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）

---

## debug_texture

> 路径: Console Commands
> **种类**: Console Command

draws textures like bloom

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_textures

> 路径: Console Commands
> **种类**: Console Command

Writes Texture info to application debug log

Source: Console Commands Documentation

**相关条目**: reload_textures（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）

---

## debug_tooltip

> 路径: Console Commands
> **种类**: Console Command

Toggles Tooltips on/off

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_trees

> 路径: Console Commands
> **种类**: Console Command

Toggles Trees on/off

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_types

> 路径: Console Commands
> **种类**: Console Command

Will print the data type for all dynamic reference objects. Can only be used if using RTTI.

Source: Console Commands Documentation

**相关条目**: ShowBorderTypes（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）

---

## debug_unit_controller_weights

> 路径: Console Commands
> **种类**: Console Command
> **别名**: dbg_ucw

Visual debug of unit controller weights. Enable track_unit_controller_weights first!

### Arguments

- <weight token>

Source: Console Commands Documentation

**相关条目**: track_unit_controller_weights（Console Command）；set_debug_unit_controller（Console Command）；debug_unit_entity（Console Command）；Debug.DeleteUnitEachTick（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）

---

## debug_unit_entity

> 路径: Console Commands
> **种类**: Console Command
> **别名**: dbg_ue

Print out the entity hierarchy.

Source: Console Commands Documentation

**相关条目**: debug_army_entity（Console Command）；Debug.DeleteUnitEachTick（Console Command）；set_debug_unit_controller（Console Command）；debug_unit_controller_weights（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）

---

## debug_validate_supply

> 路径: Console Commands
> **种类**: Console Command
> **别名**: dbg_sply

Toggle debug validate supply cache.

Source: Console Commands Documentation

**相关条目**: supply_debug.show_debug_rivers（Console Command）；supply_debug.show_debug_lines_rail（Console Command）；supply_debug.show_debug_lines_train（Console Command）；supply_debug.show_debug_lines_supply（Console Command）；add_temp_supply_node（Console Command）；supply_toggle_flow_penalties（Console Command）；debug（Console Command）；debug_sky（Console Command）

---

## debug_water

> 路径: Console Commands
> **种类**: Console Command

Toggles Water on/off

Source: Console Commands Documentation

**相关条目**: Draw.Water（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）

---

## debug_wireframe

> 路径: Console Commands
> **种类**: Console Command

Toggles forced wireframe on/off

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## debug_zoom

> 路径: Console Commands
> **种类**: Console Command

Zooms in the game

Source: Console Commands Documentation

**相关条目**: debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）；debug_lines（Console Command）

---

## Decision.FastRemove

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: sp_fast（Console Command）；fast_forward（Console Command）；research_fast（Console Command）；finish_decision（Console Command）；Decision.NoChecks（Console Command）

---

## Decision.NoChecks

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Focus.NoChecks（Console Command）；finish_decision（Console Command）；Decision.FastRemove（Console Command）

---

## deironman

> 路径: Console Commands
> **种类**: Console Command

Removes Ironman status from current game.

Source: Console Commands Documentation

---

## deleteallairwings

> 路径: Console Commands
> **种类**: Console Command
> **别名**: delallair

Delete all airwings.

Source: Console Commands Documentation

---

## deleteallunits

> 路径: Console Commands
> **种类**: Console Command
> **别名**: delall

Delete all armies and fleets of the specified countries.

Source: Console Commands Documentation

---

## deleteallunitsbut

> 路径: Console Commands
> **种类**: Console Command
> **别名**: delallbut

Delete all armies and fleets of ALL countries, except specified one.

Source: Console Commands Documentation

---

## deltat

> 路径: Console Commands
> **种类**: Console Command

control animation speeds

### Arguments

- <speed factor>

Source: Console Commands Documentation

---

## disable_ai

> 路径: Console Commands
> **种类**: Console Command

Disables the AI

Source: Console Commands Documentation

**相关条目**: disable_weather（Console Command）

---

## disable_weather

> 路径: Console Commands
> **种类**: Console Command

Disable weather simulation

Source: Console Commands Documentation

**相关条目**: disable_ai（Console Command）；weather（Console Command）；set_weather（Console Command）；enable_weather（Console Command）

---

## Draw.Borders

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: debug_borders（Console Command）；Draw.Tree（Console Command）；Draw.Water（Console Command）；Draw.Postfx（Console Command）；Draw.Rivers（Console Command）；Draw.Objects（Console Command）；Draw.Shadows（Console Command）；Draw.Terrain（Console Command）

---

## Draw.Objects

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Draw.Tree（Console Command）；Draw.Water（Console Command）；Draw.Postfx（Console Command）；Draw.Rivers（Console Command）；Draw.Borders（Console Command）；Draw.Shadows（Console Command）；Draw.Terrain（Console Command）；Draw.ShadowBlur（Console Command）

---

## Draw.Postfx

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: debug_postfx（Console Command）；Draw.Tree（Console Command）；Draw.Water（Console Command）；Draw.Rivers（Console Command）；Draw.Borders（Console Command）；Draw.Objects（Console Command）；Draw.Shadows（Console Command）；Draw.Terrain（Console Command）

---

## Draw.Refractions

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Draw.Tree（Console Command）；Draw.Water（Console Command）；Draw.Postfx（Console Command）；Draw.Rivers（Console Command）；Draw.Borders（Console Command）；Draw.Objects（Console Command）；Draw.Shadows（Console Command）；Draw.Terrain（Console Command）

---

## Draw.Rivers

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: debug_rivers（Console Command）；supply_debug.show_debug_rivers（Console Command）；Draw.Tree（Console Command）；Draw.Water（Console Command）；Draw.Postfx（Console Command）；Draw.Borders（Console Command）；Draw.Objects（Console Command）；Draw.Shadows（Console Command）

---

## Draw.ShadowBlur

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Draw.Tree（Console Command）；Draw.Water（Console Command）；Draw.Postfx（Console Command）；Draw.Rivers（Console Command）；Draw.Borders（Console Command）；Draw.Objects（Console Command）；Draw.Shadows（Console Command）；Draw.Terrain（Console Command）

---

## Draw.Shadows

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Draw.Tree（Console Command）；Draw.Water（Console Command）；Draw.Postfx（Console Command）；Draw.Rivers（Console Command）；Draw.Borders（Console Command）；Draw.Objects（Console Command）；Draw.Terrain（Console Command）；Draw.ShadowBlur（Console Command）

---

## Draw.Terrain

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Draw.Tree（Console Command）；Draw.Water（Console Command）；Draw.Postfx（Console Command）；Draw.Rivers（Console Command）；Draw.Borders（Console Command）；Draw.Objects（Console Command）；Draw.Shadows（Console Command）；Draw.ShadowBlur（Console Command）

---

## Draw.Transparent

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Draw.Tree（Console Command）；Draw.Water（Console Command）；Draw.Postfx（Console Command）；Draw.Rivers（Console Command）；Draw.Borders（Console Command）；Draw.Objects（Console Command）；Draw.Shadows（Console Command）；Draw.Terrain（Console Command）

---

## Draw.Tree

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Tree.MipLevels（Console Command）；debug_orders_tree（Console Command）；Draw.Water（Console Command）；Draw.Postfx（Console Command）；Draw.Rivers（Console Command）；Draw.Borders（Console Command）；Draw.Objects（Console Command）；Draw.Shadows（Console Command）

---

## Draw.Water

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: debug_water（Console Command）；Draw.Tree（Console Command）；Draw.Postfx（Console Command）；Draw.Rivers（Console Command）；Draw.Borders（Console Command）；Draw.Objects（Console Command）；Draw.Shadows（Console Command）；Draw.Terrain（Console Command）

---

## drop_cosmetic_tag

> 路径: Console Commands
> **种类**: Console Command

Drops 'cosmetic tag' for a specified country

### Arguments

- <country tag>

Source: Console Commands Documentation

**相关条目**: set_cosmetic_tag（Console Command）；tag（Console Command）；tag_color（Console Command）

---

## dump_cached_random_logs

> 路径: Console Commands
> **种类**: Console Command

dumps cached random logs

Source: Console Commands Documentation

**相关条目**: ai_dump（Console Command）；oos_dump（Console Command）；timer_dump（Console Command）；ai_front_dump（Console Command）；dump_checksum（Console Command）；dump_equipment_loc（Console Command）；dump_garrison_templates（Console Command）；dump_synchronized_members（Console Command）

---

## dump_checksum

> 路径: Console Commands
> **种类**: Console Command

Compute and store the checksum in a file

Source: Console Commands Documentation

**相关条目**: compare_to_last_checksum（Console Command）；ai_dump（Console Command）；oos_dump（Console Command）；timer_dump（Console Command）；ai_front_dump（Console Command）；dump_equipment_loc（Console Command）；dump_cached_random_logs（Console Command）；dump_garrison_templates（Console Command）

---

## dump_equipment_loc

> 路径: Console Commands
> **种类**: Console Command

Dumps equipment loc strings to file. All arguments are optional.

### Arguments

- desc: Dump equipment descriptions instead of the names
- <country_tag>: Multiple allowed. Only include loc strings for the given countries. Generic loc strings are included if no tags are given
- or with argument 'generic'.
- <type>: Multiple allowed. Only include equipment that are all of the given types
- e.g. 'armor anti_tank' will only include tank destroyers.
- path=<filepath>: File path to write the dump to. Default is 'logs/equipment_loc.csv'.

Source: Console Commands Documentation

**相关条目**: ai_dump（Console Command）；oos_dump（Console Command）；loc_check（Console Command）；timer_dump（Console Command）；update_loc（Console Command）；ai_front_dump（Console Command）；dump_checksum（Console Command）；loc_check_events（Console Command）

---

## dump_garrison_templates

> 路径: Console Commands
> **种类**: Console Command

Dump garrison templates to game log

Source: Console Commands Documentation

**相关条目**: ai_dump（Console Command）；oos_dump（Console Command）；timer_dump（Console Command）；ai_front_dump（Console Command）；dump_checksum（Console Command）；dump_equipment_loc（Console Command）；dump_cached_random_logs（Console Command）；dump_synchronized_members（Console Command）

---

## dump_synchronized_members

> 路径: Console Commands
> **种类**: Console Command

Dump the synchronized game state (the one that has checksum ID 2)

Source: Console Commands Documentation

**相关条目**: ai_dump（Console Command）；oos_dump（Console Command）；timer_dump（Console Command）；ai_front_dump（Console Command）；dump_checksum（Console Command）；dump_equipment_loc（Console Command）；dump_cached_random_logs（Console Command）；dump_garrison_templates（Console Command）

---

## easy_decisions

> 路径: Console Commands
> **种类**: Console Command
> **别名**: ezd

Toggles Easy Decisions Mode which makes all decisions with days_remove take only 1 day to be removed, and all decisions with cost not have any cost or cost trigger.

Source: Console Commands Documentation

**相关条目**: loc_check_decisions（Console Command）

---

## effect

> 路径: Console Commands
> **种类**: Console Command
> **别名**: e

Runs a scripted effect on selected scope

### Arguments

- <tag> scripted_effect_name

Source: Console Commands Documentation

**相关条目**: eval_effect（Console Command）；Audio.PlayEffect（Console Command）；PostEffectVolumes.Draw（Console Command）；PostEffectVolumes.Default（Console Command）；PostEffectVolumes.Enabled（Console Command）

---

## empty_fuel_tanks

> 路径: Console Commands
> **种类**: Console Command

Clear fuel tanks of all armies

### Arguments

- Fuel amount

Source: Console Commands Documentation

**相关条目**: fuel（Console Command）；fuel_gain（Console Command）

---

## emulate_ai_operative_assignment

> 路径: Console Commands
> **种类**: Console Command

Log ai operative assignment if it were to run this tick. Takes as first argument the tag of the country to test, default to the player's.

Source: Console Commands Documentation

**相关条目**: dbg_task_force_role_insignia_assignment（Console Command）；force_operative_detection（Console Command）；prevent_operative_detection（Console Command）

---

## enable_ai

> 路径: Console Commands
> **种类**: Console Command

Enables the AI

Source: Console Commands Documentation

**相关条目**: enable_weather（Console Command）；dbg_enable_scripted_gui（Console Command）

---

## enable_weather

> 路径: Console Commands
> **种类**: Console Command

Enable weather simulation

Source: Console Commands Documentation

**相关条目**: enable_ai（Console Command）；dbg_enable_scripted_gui（Console Command）；weather（Console Command）；set_weather（Console Command）；disable_weather（Console Command）

---

## endraids

> 路径: Console Commands
> **种类**: Console Command

Instantly end all active raids, optionally with a specific success level

### Arguments

- <Success Level: 1-4 OR { failure
- limitedsuccess
- success
- criticalsuccess}>

Source: Console Commands Documentation

---

## energy_ratio

> 路径: Console Commands
> **种类**: Console Command
> **别名**: er

Set Energy Ratio for the factories without coal consumption

### Arguments

- Energy ratio

Source: Console Commands Documentation

---

## error

> 路径: Console Commands
> **种类**: Console Command

Show errors in log

Source: Console Commands Documentation

---

## eval_effect

> 路径: Console Commands
> **种类**: Console Command

Runs the inlined effect on a selected scope

Source: Console Commands Documentation

**相关条目**: eval_trigger（Console Command）；effect（Console Command）；Audio.PlayEffect（Console Command）；PostEffectVolumes.Draw（Console Command）；PostEffectVolumes.Default（Console Command）；PostEffectVolumes.Enabled（Console Command）

---

## eval_trigger

> 路径: Console Commands
> **种类**: Console Command

Runs the inlined trigger on a selected scope

Source: Console Commands Documentation

**相关条目**: eval_effect（Console Command）；trigger（Console Command）；trigger_docs（Console Command）；trigger_ability（Console Command）；pause_on_trigger（Console Command）；InternationalMarket.AddSubsidyForTrigger（Console Command）

---

## event

> 路径: Console Commands
> **种类**: Console Command

Executes an event

### Arguments

- event id
- <Target Country Tag>

Source: Console Commands Documentation

**相关条目**: debug_show_event_ID（Console Command）

---

## fa

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

---

## faction_goal_slot

> 路径: Console Commands
> **种类**: Console Command
> **别名**: fgs

Adds a faction goal slot, categories are short medium long

### Arguments

- category
- amount

Source: Console Commands Documentation

**相关条目**: Agency.InstantSlotUnlock（Console Command）；faction_unlock（Console Command）；faction_influence（Console Command）；faction_initiative（Console Command）

---

## faction_influence

> 路径: Console Commands
> **种类**: Console Command
> **别名**: finf

Adds faction influence (stored) to the country, on default it takes the player country if no tag is provided

### Arguments

- amount
- countrytag

Source: Console Commands Documentation

**相关条目**: faction_unlock（Console Command）；faction_goal_slot（Console Command）；faction_initiative（Console Command）

---

## faction_initiative

> 路径: Console Commands
> **种类**: Console Command
> **别名**: fi

Adds faction initiative to the country, on default it takes the player country if no tag is provided

### Arguments

- amount
- countrytag

Source: Console Commands Documentation

**相关条目**: faction_unlock（Console Command）；faction_goal_slot（Console Command）；faction_influence（Console Command）

---

## faction_unlock

> 路径: Console Commands
> **种类**: Console Command
> **别名**: fu

Unlocks a part of the faction, can take the argument military (m) or research (r)

### Arguments

- type

Source: Console Commands Documentation

**相关条目**: sp_unlock_all（Console Command）；Agency.InstantSlotUnlock（Console Command）；faction_goal_slot（Console Command）；faction_influence（Console Command）；faction_initiative（Console Command）

---

## fast_forward

> 路径: Console Commands
> **种类**: Console Command

Fast forward a set amount of days

### Arguments

- <amount of days>
- <observer>

Source: Console Commands Documentation

**相关条目**: sp_fast（Console Command）；research_fast（Console Command）；Decision.FastRemove（Console Command）

---

## finish_decision

> 路径: Console Commands
> **种类**: Console Command

Finish timed missions instantly

### Arguments

- <decision id> or "all"

Source: Console Commands Documentation

**相关条目**: Decision.NoChecks（Console Command）；Decision.FastRemove（Console Command）

---

## flagsoutput

> 路径: Console Commands
> **种类**: Console Command

Creates texture atlas files from memory.

### Arguments

- <path>

Source: Console Commands Documentation

---

## Focus.AutoComplete

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Agency.AutoComplete（Console Command）；auto_unpause（Console Command）；focus_count（Console Command）；Focus.NoChecks（Console Command）；Focus.IgnorePrerequisites（Console Command）

---

## Focus.IgnorePrerequisites

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: focus_count（Console Command）；Focus.NoChecks（Console Command）；Focus.AutoComplete（Console Command）

---

## Focus.NoChecks

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Decision.NoChecks（Console Command）；focus_count（Console Command）；Focus.AutoComplete（Console Command）；Focus.IgnorePrerequisites（Console Command）

---

## focus_count

> 路径: Console Commands
> **种类**: Console Command

Counts how many focuses a tag has. For science

### Arguments

- <Target Country Tag>

Source: Console Commands Documentation

**相关条目**: SetRandomCount（Console Command）；Focus.NoChecks（Console Command）；Focus.AutoComplete（Console Command）；Focus.IgnorePrerequisites（Console Command）

---

## force_operative_detection

> 路径: Console Commands
> **种类**: Console Command
> **别名**: snitch

Print intel network related information

Source: Console Commands Documentation

**相关条目**: prevent_operative_detection（Console Command）；ai_force_template（Console Command）；ai_force_equipment（Console Command）；debug_force_capitulate（Console Command）；dbg_task_force_role_insignia_assignment（Console Command）；emulate_ai_operative_assignment（Console Command）

---

## forget_medals_and_ribbons

> 路径: Console Commands
> **种类**: Console Command

Make the game forget that you have earned medals and ribbons.

Source: Console Commands Documentation

**相关条目**: show_all_medals（Console Command）；show_all_ribbons（Console Command）

---

## fow

> 路径: Console Commands
> **种类**: Console Command
> **别名**: debug_fow

Turns off fog of war in a province or in general

### Arguments

- <Province ID> OPTIONAL

Source: Console Commands Documentation

---

## freefocuses

> 路径: Console Commands
> **种类**: Console Command
> **别名**: ff

Enable freely activating any focuses

Source: Console Commands Documentation

---

## fronts

> 路径: Console Commands
> **种类**: Console Command

Toggle visibility of the foreign fronts

Source: Console Commands Documentation

**相关条目**: debug_fronts（Console Command）

---

## fuel

> 路径: Console Commands
> **种类**: Console Command
> **别名**: army_juice

Adds/removes fuel to the player

### Arguments

- Fuel amount

Source: Console Commands Documentation

**相关条目**: fuel_gain（Console Command）；empty_fuel_tanks（Console Command）

---

## fuel_gain

> 路径: Console Commands
> **种类**: Console Command

Adds/removes daily fuel gain for player

### Arguments

- Daily Fuel amount

Source: Console Commands Documentation

**相关条目**: fuel（Console Command）；empty_fuel_tanks（Console Command）；gain_xp（Console Command）；show_xp_gain（Console Command）

---

## fullscreen

> 路径: Console Commands
> **种类**: Console Command

Toggles fullscreen

Source: Console Commands Documentation

---

## gain_xp

> 路径: Console Commands
> **种类**: Console Command

Gain xp for selected leader or for a leader trait

### Arguments

- <trait>

Source: Console Commands Documentation

**相关条目**: fuel_gain（Console Command）；show_xp_gain（Console Command）

---

## gamespeed

> 路径: Console Commands
> **种类**: Console Command

Set the current game speed, pausing the game at speed 0.

### Arguments

- speed <0-5>

Source: Console Commands Documentation

---

## gamestate_timer

> 路径: Console Commands
> **种类**: Console Command
> **别名**: gstimer

Enable / Disable recording of how long an hour / day / week etc takes to process.

### Arguments

- on / off

Source: Console Commands Documentation

**相关条目**: timer（Console Command）；timer_dump（Console Command）；timer_stop（Console Command）；timer_reset（Console Command）；timer_start（Console Command）；timer_restart（Console Command）

---

## gbpaint

> 路径: Console Commands
> **种类**: Console Command

Toggles gradient border painting

### Arguments

- layer
- channel

Source: Console Commands Documentation

---

## gbreload

> 路径: Console Commands
> **种类**: Console Command

Reloads gradient borders

Source: Console Commands Documentation

---

## get_capital

> 路径: Console Commands
> **种类**: Console Command

Get the capital of a country

### Arguments

- <Country tag>

Source: Console Commands Documentation

---

## get_country_flag

> 路径: Console Commands
> **种类**: Console Command

Gets country flag on specified TAG. Defaults to current country

### Arguments

- <flag name>

Source: Console Commands Documentation

**相关条目**: set_country_flag（Console Command）；get_flag（Console Command）；set_flag（Console Command）；set_global_flag（Console Command）；retire_country_leader（Console Command）

---

## get_flag

> 路径: Console Commands
> **种类**: Console Command

Get a flag

### Arguments

- <flag name>

Source: Console Commands Documentation

**相关条目**: set_flag（Console Command）；set_global_flag（Console Command）；get_country_flag（Console Command）；set_country_flag（Console Command）

---

## get_var

> 路径: Console Commands
> **种类**: Console Command

Gets a variable

### Arguments

- <var name>

Source: Console Commands Documentation

**相关条目**: set_var（Console Command）

---

## goto_province

> 路径: Console Commands
> **种类**: Console Command

Centers to province

### Arguments

- province id

Source: Console Commands Documentation

**相关条目**: goto_state（Console Command）；goto_region（Console Command）；province_ids（Console Command）

---

## goto_region

> 路径: Console Commands
> **种类**: Console Command

Centers to region

### Arguments

- region id

Source: Console Commands Documentation

**相关条目**: goto_state（Console Command）；goto_province（Console Command）

---

## goto_state

> 路径: Console Commands
> **种类**: Console Command

Centers to state

### Arguments

- state id

Source: Console Commands Documentation

**相关条目**: goto_region（Console Command）；goto_province（Console Command）

---

## grow_intel_network

> 路径: Console Commands
> **种类**: Console Command

Grow the intel network in the specified tag

Source: Console Commands Documentation

**相关条目**: print_intel_network（Console Command）；IntelNetwork.Instant（Console Command）；add_intel（Console Command）；clear_intel_pools（Console Command）；print_radar_intel（Console Command）；print_intel_values（Console Command）

---

## guibounds

> 路径: Console Commands
> **种类**: Console Command
> **别名**: gui

Toggles GUI bounds debug

Source: Console Commands Documentation

---

## hdr

> 路径: Console Commands
> **种类**: Console Command

Toggles hdr

Source: Console Commands Documentation

**相关条目**: hdr_debug（Console Command）

---

## hdr_debug

> 路径: Console Commands
> **种类**: Console Command

Toggles hdr debugging

Source: Console Commands Documentation

**相关条目**: hdr（Console Command）；debug（Console Command）；debug_sky（Console Command）；debug_info（Console Command）；debug_zoom（Console Command）；Audio.Debug（Console Command）；debug_bloom（Console Command）；debug_crash（Console Command）

---

## help

> 路径: Console Commands
> **种类**: Console Command

Print out all console commands or a specific command description.

### Arguments

- command name

Source: Console Commands Documentation

---

## helphelp

> 路径: Console Commands
> **种类**: Console Command

Double Rainbow help.

Source: Console Commands Documentation

---

## helplog

> 路径: Console Commands
> **种类**: Console Command

Print out all console commands to game.log file.

Source: Console Commands Documentation

---

## highlight_encirclements

> 路径: Console Commands
> **种类**: Console Command

Toggle highlighting of detected encirclements

Source: Console Commands Documentation

---

## history_logger

> 路径: Console Commands
> **种类**: Console Command

Toggle history logger

Source: Console Commands Documentation

---

## hsv

> 路径: Console Commands
> **种类**: Console Command

Converts RGB to HSV

Source: Console Commands Documentation

---

## human_ai

> 路径: Console Commands
> **种类**: Console Command

Toggles AI for Human countries

Source: Console Commands Documentation

---

## imgui

> 路径: Console Commands
> **种类**: Console Command

Controls ImGui UIs. See the sub commands.

Source: Console Commands Documentation

---

## instant_prepare

> 路径: Console Commands
> **种类**: Console Command

Instantly prepares naval invasions

Source: Console Commands Documentation

**相关条目**: sp_instant（Console Command）；Agency.Instant（Console Command）；instant_wargoal（Console Command）；Operation.Instant（Console Command）；IntelNetwork.Instant（Console Command）；Agency.InstantSlotUnlock（Console Command）

---

## instant_wargoal

> 路径: Console Commands
> **种类**: Console Command

Generation of wargoals are instant

Source: Console Commands Documentation

**相关条目**: sp_instant（Console Command）；Agency.Instant（Console Command）；instant_prepare（Console Command）；Operation.Instant（Console Command）；IntelNetwork.Instant（Console Command）；Agency.InstantSlotUnlock（Console Command）；no_wargoal（Console Command）

---

## instantconstruction

> 路径: Console Commands
> **种类**: Console Command
> **别名**: ic

Toggles instant construction cheat.

Source: Console Commands Documentation

---

## instantevents

> 路径: Console Commands
> **种类**: Console Command

Ignores event mth s

Source: Console Commands Documentation

---

## instantshiprefit

> 路径: Console Commands
> **种类**: Console Command
> **别名**: isr

Toggles instant ship refitting cheat.

Source: Console Commands Documentation

---

## instanttraining

> 路径: Console Commands
> **种类**: Console Command
> **别名**: it

Toggles instant army training cheat.

Source: Console Commands Documentation

---

## IntelNetwork.Instant

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: grow_intel_network（Console Command）；print_intel_network（Console Command）；sp_instant（Console Command）；Agency.Instant（Console Command）；instant_prepare（Console Command）；instant_wargoal（Console Command）；Operation.Instant（Console Command）；Agency.InstantSlotUnlock（Console Command）

---

## InternationalMarket.AddSubsidyForTags

> 路径: Console Commands
> **种类**: Console Command

Add a Equipment Subsidy to the player's international market.

### Arguments

- <CIC>
- <Archetype>
- <Tag>

Source: Console Commands Documentation

**相关条目**: InternationalMarket.AddSubsidyForTrigger（Console Command）；InternationalMarket.SetPriceLevel（Console Command）；InternationalMarket.CancelPurchase（Console Command）；InternationalMarket.RequestPurchase（Console Command）；InternationalMarket.ReserveToMarketStockpile（Console Command）；InternationalMarket.ReleaseFromMarketStockpile（Console Command）；InternationalMarket.Dev.SetMarketRequestAutomation（Console Command）

---

## InternationalMarket.AddSubsidyForTrigger

> 路径: Console Commands
> **种类**: Console Command

Add a Equipment Subsidy to the player's international market.

### Arguments

- <CIC>
- <Archetype>
- <ScriptedTrigger>

Source: Console Commands Documentation

**相关条目**: InternationalMarket.AddSubsidyForTags（Console Command）；InternationalMarket.SetPriceLevel（Console Command）；InternationalMarket.CancelPurchase（Console Command）；InternationalMarket.RequestPurchase（Console Command）；InternationalMarket.ReserveToMarketStockpile（Console Command）；InternationalMarket.ReleaseFromMarketStockpile（Console Command）；InternationalMarket.Dev.SetMarketRequestAutomation（Console Command）；trigger（Console Command）

---

## InternationalMarket.CancelPurchase

> 路径: Console Commands
> **种类**: Console Command

Cancel the purchase contract between the seller and the buyer

### Arguments

- <SellerTag>
- <BuyerTag>
- <ContractIndex>

Source: Console Commands Documentation

**相关条目**: InternationalMarket.RequestPurchase（Console Command）；InternationalMarket.SetPriceLevel（Console Command）；InternationalMarket.AddSubsidyForTags（Console Command）；InternationalMarket.AddSubsidyForTrigger（Console Command）；InternationalMarket.ReserveToMarketStockpile（Console Command）；InternationalMarket.ReleaseFromMarketStockpile（Console Command）；InternationalMarket.Dev.SetMarketRequestAutomation（Console Command）

---

## InternationalMarket.Dev.SetMarketRequestAutomation

> 路径: Console Commands
> **种类**: Console Command

Set the market requests automation state

### Arguments

- <AcceptMarketAccess>
- <SendMarketAccess>
- <AcceptPurchase>

Source: Console Commands Documentation

**相关条目**: InternationalMarket.RequestPurchase（Console Command）；InternationalMarket.SetPriceLevel（Console Command）；InternationalMarket.CancelPurchase（Console Command）；InternationalMarket.AddSubsidyForTags（Console Command）；InternationalMarket.AddSubsidyForTrigger（Console Command）；InternationalMarket.ReserveToMarketStockpile（Console Command）；InternationalMarket.ReleaseFromMarketStockpile（Console Command）

---

## InternationalMarket.ReleaseFromMarketStockpile

> 路径: Console Commands
> **种类**: Console Command

Release equipment to main stockpile from market stockpile

### Arguments

- <EquipmentName>
- <EquipmentAmount>

Source: Console Commands Documentation

**相关条目**: InternationalMarket.ReserveToMarketStockpile（Console Command）；InternationalMarket.SetPriceLevel（Console Command）；InternationalMarket.CancelPurchase（Console Command）；InternationalMarket.RequestPurchase（Console Command）；InternationalMarket.AddSubsidyForTags（Console Command）；InternationalMarket.AddSubsidyForTrigger（Console Command）；InternationalMarket.Dev.SetMarketRequestAutomation（Console Command）；release（Console Command）

---

## InternationalMarket.RequestPurchase

> 路径: Console Commands
> **种类**: Console Command

Request Equipment Purchase.

### Arguments

- <SellerTag>
- <BuyerTag>
- <PaidCivs>
- <EquipmentName>
- <EquipmentAmount>

Source: Console Commands Documentation

**相关条目**: InternationalMarket.Dev.SetMarketRequestAutomation（Console Command）；InternationalMarket.CancelPurchase（Console Command）；InternationalMarket.SetPriceLevel（Console Command）；InternationalMarket.AddSubsidyForTags（Console Command）；InternationalMarket.AddSubsidyForTrigger（Console Command）；InternationalMarket.ReserveToMarketStockpile（Console Command）；InternationalMarket.ReleaseFromMarketStockpile（Console Command）

---

## InternationalMarket.ReserveToMarketStockpile

> 路径: Console Commands
> **种类**: Console Command

Reserve equipment from main stockpile to market stockpile

### Arguments

- <EquipmentName>
- <EquipmentAmount>

Source: Console Commands Documentation

**相关条目**: InternationalMarket.ReleaseFromMarketStockpile（Console Command）；InternationalMarket.SetPriceLevel（Console Command）；InternationalMarket.CancelPurchase（Console Command）；InternationalMarket.RequestPurchase（Console Command）；InternationalMarket.AddSubsidyForTags（Console Command）；InternationalMarket.AddSubsidyForTrigger（Console Command）；InternationalMarket.Dev.SetMarketRequestAutomation（Console Command）

---

## InternationalMarket.SetPriceLevel

> 路径: Console Commands
> **种类**: Console Command

Sets the price level for the given equipment in the Market Stockpile

### Arguments

- <EquipmentName>
- <Level>

Source: Console Commands Documentation

**相关条目**: InternationalMarket.CancelPurchase（Console Command）；InternationalMarket.RequestPurchase（Console Command）；InternationalMarket.AddSubsidyForTags（Console Command）；InternationalMarket.AddSubsidyForTrigger（Console Command）；InternationalMarket.ReserveToMarketStockpile（Console Command）；InternationalMarket.ReleaseFromMarketStockpile（Console Command）；InternationalMarket.Dev.SetMarketRequestAutomation（Console Command）

---

## IP

> 路径: Console Commands
> **种类**: Console Command

Shows your IP

Source: Console Commands Documentation

---

## ironman

> 路径: Console Commands
> **种类**: Console Command

Applies Ironman status to current game.

Source: Console Commands Documentation

---

## launch_nuke

> 路径: Console Commands
> **种类**: Console Command
> **别名**: ln

Launch nuke to any specified province(s) without checking any conditions.

### Arguments

- [Nuke Type]
- <Province ID>
- ...

Source: Console Commands Documentation

---

## list_flags

> 路径: Console Commands
> **种类**: Console Command

Lists all flags in a scope or for the selected country/state/unitleader

### Arguments

- <scope>

Source: Console Commands Documentation

**相关条目**: list_vars（Console Command）；list_ideas（Console Command）；list_modifiers（Console Command）；list_hidden_focuses（Console Command）；list_leader_modifiers（Console Command）；ListIncorrectCenterOfRegions（Console Command）

---

## list_hidden_focuses

> 路径: Console Commands
> **种类**: Console Command
> **别名**: list_hd

lists all of the hidden focuses from a country

### Arguments

- country tag

Source: Console Commands Documentation

**相关条目**: show_focuses（Console Command）；loc_check_focuses（Console Command）；toggle_hidden_techs（Console Command）；list_vars（Console Command）；list_flags（Console Command）；list_ideas（Console Command）；list_modifiers（Console Command）；list_leader_modifiers（Console Command）

---

## list_ideas

> 路径: Console Commands
> **种类**: Console Command

Dump all ideas to console (ministers or national spirits)

Source: Console Commands Documentation

**相关条目**: list_vars（Console Command）；list_flags（Console Command）；list_modifiers（Console Command）；list_hidden_focuses（Console Command）；list_leader_modifiers（Console Command）；ListIncorrectCenterOfRegions（Console Command）；add_ideas（Console Command）；remove_ideas（Console Command）

---

## list_leader_modifiers

> 路径: Console Commands
> **种类**: Console Command

Lists the leader and unit modifiers on the leader of each selected army

Source: Console Commands Documentation

**相关条目**: list_modifiers（Console Command）；loc_check_modifiers（Console Command）；list_vars（Console Command）；list_flags（Console Command）；list_ideas（Console Command）；list_hidden_focuses（Console Command）；ListIncorrectCenterOfRegions（Console Command）；retire_country_leader（Console Command）

---

## list_modifiers

> 路径: Console Commands
> **种类**: Console Command

Lists all modifiers in a scope or for the selected country/state/unitleader

### Arguments

- <scope>

Source: Console Commands Documentation

**相关条目**: list_leader_modifiers（Console Command）；loc_check_modifiers（Console Command）；list_vars（Console Command）；list_flags（Console Command）；list_ideas（Console Command）；list_hidden_focuses（Console Command）；ListIncorrectCenterOfRegions（Console Command）

---

## list_vars

> 路径: Console Commands
> **种类**: Console Command

Lists all variables in a scope or for the selected country/state/unitleader

### Arguments

- <scope>

Source: Console Commands Documentation

**相关条目**: list_flags（Console Command）；list_ideas（Console Command）；list_modifiers（Console Command）；list_hidden_focuses（Console Command）；list_leader_modifiers（Console Command）；ListIncorrectCenterOfRegions（Console Command）

---

## ListIncorrectCenterOfRegions

> 路径: Console Commands
> **种类**: Console Command

List regions center point that is located within another region

Source: Console Commands Documentation

**相关条目**: list_vars（Console Command）；list_flags（Console Command）；list_ideas（Console Command）；list_modifiers（Console Command）；list_hidden_focuses（Console Command）；list_leader_modifiers（Console Command）

---

## loc_check

> 路径: Console Commands
> **种类**: Console Command

Check for missing localization

Source: Console Commands Documentation

**相关条目**: loc_check_events（Console Command）；loc_check_focuses（Console Command）；loc_check_decisions（Console Command）；loc_check_modifiers（Console Command）；loc_check_characters（Console Command）；loc_check_national_spirits（Console Command）；update_loc（Console Command）；dump_equipment_loc（Console Command）

---

## loc_check_characters

> 路径: Console Commands
> **种类**: Console Command

Check characters for missing localization

Source: Console Commands Documentation

**相关条目**: loc_check（Console Command）；loc_check_events（Console Command）；loc_check_focuses（Console Command）；loc_check_decisions（Console Command）；loc_check_modifiers（Console Command）；loc_check_national_spirits（Console Command）；update_loc（Console Command）；dump_equipment_loc（Console Command）

---

## loc_check_decisions

> 路径: Console Commands
> **种类**: Console Command

Check decisions for missing localization

Source: Console Commands Documentation

**相关条目**: loc_check（Console Command）；loc_check_events（Console Command）；loc_check_focuses（Console Command）；loc_check_modifiers（Console Command）；loc_check_characters（Console Command）；loc_check_national_spirits（Console Command）；easy_decisions（Console Command）；update_loc（Console Command）

---

## loc_check_events

> 路径: Console Commands
> **种类**: Console Command

Check events for missing localization

Source: Console Commands Documentation

**相关条目**: loc_check（Console Command）；loc_check_focuses（Console Command）；loc_check_decisions（Console Command）；loc_check_modifiers（Console Command）；loc_check_characters（Console Command）；loc_check_national_spirits（Console Command）；debug_events（Console Command）；update_loc（Console Command）

---

## loc_check_focuses

> 路径: Console Commands
> **种类**: Console Command

Check national focuses for missing localization

Source: Console Commands Documentation

**相关条目**: loc_check（Console Command）；loc_check_events（Console Command）；loc_check_decisions（Console Command）；loc_check_modifiers（Console Command）；loc_check_characters（Console Command）；loc_check_national_spirits（Console Command）；show_focuses（Console Command）；list_hidden_focuses（Console Command）

---

## loc_check_modifiers

> 路径: Console Commands
> **种类**: Console Command

Check modifiers for missing localization

Source: Console Commands Documentation

**相关条目**: loc_check（Console Command）；loc_check_events（Console Command）；loc_check_focuses（Console Command）；loc_check_decisions（Console Command）；loc_check_characters（Console Command）；loc_check_national_spirits（Console Command）；list_modifiers（Console Command）；list_leader_modifiers（Console Command）

---

## loc_check_national_spirits

> 路径: Console Commands
> **种类**: Console Command

Check national spirits for missing localization

Source: Console Commands Documentation

**相关条目**: loc_check（Console Command）；loc_check_events（Console Command）；loc_check_focuses（Console Command）；loc_check_decisions（Console Command）；loc_check_modifiers（Console Command）；loc_check_characters（Console Command）；update_loc（Console Command）；dump_equipment_loc（Console Command）

---

## lock_air_det

> 路径: Console Commands
> **种类**: Console Command

Locks Air Detection for a country, omit detection value to reset

### Arguments

- <CountryTag>
- <Detection> (0.0-1.0) OPTIONAL

Source: Console Commands Documentation

**相关条目**: lock_air_eff（Console Command）；debug_air_vs_land（Console Command）

---

## lock_air_eff

> 路径: Console Commands
> **种类**: Console Command

Locks Air Efficiency for a country, omit efficiency value to reset

### Arguments

- <CountryTag>
- <Efficiency> (0.0-1.0) OPTIONAL

Source: Console Commands Documentation

**相关条目**: lock_air_det（Console Command）；debug_air_vs_land（Console Command）

---

## log_advisor_trait_errors

> 路径: Console Commands
> **种类**: Console Command

Logs all instances of unit leader advisors not having the corresponding unit leader traits.

Source: Console Commands Documentation

**相关条目**: test_log（Console Command）；ai_pp_log（Console Command）；ai_research_log（Console Command）；ai_idea_desire_log（Console Command）；sp_add_selected_scientist_trait（Console Command）；sp_remove_selected_scientist_trait（Console Command）

---

## manpower

> 路径: Console Commands
> **种类**: Console Command

Adds manpower to player

### Arguments

- <Amount>

Source: Console Commands Documentation

**相关条目**: add_exile_manpower（Console Command）

---

## map_icon_reload_type

> 路径: Console Commands
> **种类**: Console Command

Specify a map icon type to reload

### Arguments

- <NUM> or <help>

Source: Console Commands Documentation

**相关条目**: reload_textures（Console Command）；research_on_icon_click（Console Command）

---

## mapmode

> 路径: Console Commands
> **种类**: Console Command

Change mapmode.

### Arguments

- Mapmode type (int)

Source: Console Commands Documentation

---

## mapnames

> 路径: Console Commands
> **种类**: Console Command

Toggle map names

Source: Console Commands Documentation

---

## massconquer

> 路径: Console Commands
> **种类**: Console Command
> **别名**: massc

Mass conquer tool.

Source: Console Commands Documentation

---

## mastery

> 路径: Console Commands
> **种类**: Console Command

Give doctrine mastery, globally or to a specific track

### Arguments

- mastery amount
- [optional] track name

Source: Console Commands Documentation

---

## metrics

> 路径: Console Commands
> **种类**: Console Command

Toggles collecting metrics

### Arguments

- log_units|log_pools|player|air_mission|global|unit_assignments <days>|decision|log|file<=file_name>|tag=<country_tag>|add_tag=<country_tag>

Source: Console Commands Documentation

---

## morehumans

> 路径: Console Commands
> **种类**: Console Command
> **别名**: humans

Adds more humans

### Arguments

- num

Source: Console Commands Documentation

---

## morehumanswithcountries

> 路径: Console Commands
> **种类**: Console Command

Adds more humans and assigns them to the highest scoring countries available

### Arguments

- num

Source: Console Commands Documentation

---

## moveunit

> 路径: Console Commands
> **种类**: Console Command

Moves a unit to a province

### Arguments

- <Unit ID>
- <Province ID>

Source: Console Commands Documentation

---

## navalcombatlog

> 路径: Console Commands
> **种类**: Console Command

logs naval combat

Source: Console Commands Documentation

---

## night

> 路径: Console Commands
> **种类**: Console Command

Toggles night

Source: Console Commands Documentation

---

## no_wargoal

> 路径: Console Commands
> **种类**: Console Command

No need to have a wargoal for declaring war

Source: Console Commands Documentation

**相关条目**: instant_wargoal（Console Command）

---

## nomapicons

> 路径: Console Commands
> **种类**: Console Command

Toggles map icons.

Source: Console Commands Documentation

---

## nopausetext

> 路径: Console Commands
> **种类**: Console Command

Toggles the pausebanner for nicer screenshots.

Source: Console Commands Documentation

---

## nudge

> 路径: Console Commands
> **种类**: Console Command

Go to the nudge tool

Source: Console Commands Documentation

---

## nukes

> 路径: Console Commands
> **种类**: Console Command
> **别名**: nuke

add nukes

### Arguments

- <count>

Source: Console Commands Documentation

---

## observe

> 路径: Console Commands
> **种类**: Console Command
> **别名**: spectator

Switches to play no country at all, and no longer shows messages or pauses the game

Source: Console Commands Documentation

---

## occupationpaint

> 路径: Console Commands
> **种类**: Console Command
> **别名**: op

Toggles occupation painting. If specifying a tag, that country will be occupied.

### Arguments

- tag<OPTIONAL>

Source: Console Commands Documentation

---

## oos

> 路径: Console Commands
> **种类**: Console Command

Out of Synch

Source: Console Commands Documentation

**相关条目**: oos_dump（Console Command）

---

## oos_dump

> 路径: Console Commands
> **种类**: Console Command
> **别名**: oosdump

Generates an oos dump on demand for local client.

Source: Console Commands Documentation

**相关条目**: oos（Console Command）；ai_dump（Console Command）；timer_dump（Console Command）；ai_front_dump（Console Command）；dump_checksum（Console Command）；dump_equipment_loc（Console Command）；dump_cached_random_logs（Console Command）；dump_garrison_templates（Console Command）

---

## Operation.Instant

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: sp_instant（Console Command）；Agency.Instant（Console Command）；instant_prepare（Console Command）；instant_wargoal（Console Command）；IntelNetwork.Instant（Console Command）；Agency.InstantSlotUnlock（Console Command）；operation_debug（Console Command）；operation_start（Console Command）

---

## operation_debug

> 路径: Console Commands
> **种类**: Console Command

Allows to execute all operations.

### Arguments

- Operation ID
- Target Tag

Source: Console Commands Documentation

**相关条目**: operation_start（Console Command）；Operation.Instant（Console Command）；print_operation_tokens（Console Command）；operation_test_phase_selection（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）

---

## operation_start

> 路径: Console Commands
> **种类**: Console Command

Allows to execute all operations.

### Arguments

- Operation ID
- Target Tag

Source: Console Commands Documentation

**相关条目**: timer_start（Console Command）；operation_debug（Console Command）；Operation.Instant（Console Command）；print_operation_tokens（Console Command）；operation_test_phase_selection（Console Command）

---

## operation_test_phase_selection

> 路径: Console Commands
> **种类**: Console Command

Test an operation phase.

### Arguments

- Operation ID
- Target Tag

Source: Console Commands Documentation

**相关条目**: test（Console Command）；test_log（Console Command）；test_save_mode（Console Command）；test_naval_move_danger（Console Command）；CounterIntelligence.TestShieldColors（Console Command）；operation_debug（Console Command）；operation_start（Console Command）；Operation.Instant（Console Command）

---

## pathfind_cache

> 路径: Console Commands
> **种类**: Console Command

Enable / Disable the PathFind Cache

### Arguments

- on / off

Source: Console Commands Documentation

**相关条目**: pathfind_stats（Console Command）

---

## pathfind_stats

> 路径: Console Commands
> **种类**: Console Command

Print PathFind Cache Stats

Source: Console Commands Documentation

**相关条目**: pathfind_cache（Console Command）；unit_stats（Console Command）

---

## pause_in_hours

> 路径: Console Commands
> **种类**: Console Command

Pauses the game after X hours have passed after command is called

Source: Console Commands Documentation

**相关条目**: pause_on_trigger（Console Command）

---

## pause_on_trigger

> 路径: Console Commands
> **种类**: Console Command

Pauses the game when trigger activates

Source: Console Commands Documentation

**相关条目**: pause_in_hours（Console Command）；trigger（Console Command）；eval_trigger（Console Command）；trigger_docs（Console Command）；trigger_ability（Console Command）；InternationalMarket.AddSubsidyForTrigger（Console Command）

---

## PostEffectVolumes.Default

> 路径: Console Commands
> **种类**: Console Command

Toggles default posteffect values

### Arguments

- posteffect_values name

Source: Console Commands Documentation

**相关条目**: PostEffectVolumes.Draw（Console Command）；PostEffectVolumes.Enabled（Console Command）；effect（Console Command）；eval_effect（Console Command）；Audio.PlayEffect（Console Command）

---

## PostEffectVolumes.Draw

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: PostEffectVolumes.Default（Console Command）；PostEffectVolumes.Enabled（Console Command）；Draw.Tree（Console Command）；Draw.Water（Console Command）；Draw.Postfx（Console Command）；Draw.Rivers（Console Command）；Draw.Borders（Console Command）；Draw.Objects（Console Command）

---

## PostEffectVolumes.Enabled

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: PostEffectVolumes.Draw（Console Command）；PostEffectVolumes.Default（Console Command）；effect（Console Command）；eval_effect（Console Command）；Audio.PlayEffect（Console Command）

---

## pp

> 路径: Console Commands
> **种类**: Console Command
> **别名**: political_power

Gives political power to player

### Arguments

- PP amount

Source: Console Commands Documentation

---

## prep_for_war

> 路径: Console Commands
> **种类**: Console Command

Make AI country with specified TAG to prepare fight for another country

### Arguments

- <TAG>

Source: Console Commands Documentation

**相关条目**: war_relations（Console Command）；add_war_support（Console Command）；build_war_blobs（Console Command）

---

## prepareraids

> 路径: Console Commands
> **种类**: Console Command

Instantly complete preparation of all active raids, optionally to a specific progress level

### Arguments

- <[Optional] the degree to which the raid should be prepared (0.0-1.0)>

Source: Console Commands Documentation

---

## prevent_operative_detection

> 路径: Console Commands
> **种类**: Console Command

Prevent a country from detecting and harming foreign operatives

Source: Console Commands Documentation

**相关条目**: force_operative_detection（Console Command）；emulate_ai_operative_assignment（Console Command）

---

## prices

> 路径: Console Commands
> **种类**: Console Command

Price Info

Source: Console Commands Documentation

---

## print_controllers

> 路径: Console Commands
> **种类**: Console Command

Prints countries controlled by human players.

Source: Console Commands Documentation

**相关条目**: PrintSynchStuff（Console Command）；print_radar_intel（Console Command）；print_intel_values（Console Command）；print_intel_network（Console Command）；print_operation_tokens（Console Command）

---

## print_intel_network

> 路径: Console Commands
> **种类**: Console Command

Print intel network related information

Source: Console Commands Documentation

**相关条目**: print_radar_intel（Console Command）；print_intel_values（Console Command）；grow_intel_network（Console Command）；IntelNetwork.Instant（Console Command）；PrintSynchStuff（Console Command）；print_controllers（Console Command）；print_operation_tokens（Console Command）；add_intel（Console Command）

---

## print_intel_values

> 路径: Console Commands
> **种类**: Console Command

Print the intel a country has over another

Source: Console Commands Documentation

**相关条目**: print_radar_intel（Console Command）；print_intel_network（Console Command）；PrintSynchStuff（Console Command）；print_controllers（Console Command）；print_operation_tokens（Console Command）；add_intel（Console Command）；clear_intel_pools（Console Command）；grow_intel_network（Console Command）

---

## print_operation_tokens

> 路径: Console Commands
> **种类**: Console Command

Runs a scripted effect on selected scope

Source: Console Commands Documentation

**相关条目**: PrintSynchStuff（Console Command）；print_controllers（Console Command）；print_radar_intel（Console Command）；print_intel_values（Console Command）；print_intel_network（Console Command）；operation_debug（Console Command）；operation_start（Console Command）；Operation.Instant（Console Command）

---

## print_radar_intel

> 路径: Console Commands
> **种类**: Console Command

Print the intel value breakdown generated by radar

Source: Console Commands Documentation

**相关条目**: print_intel_values（Console Command）；print_intel_network（Console Command）；PrintSynchStuff（Console Command）；print_controllers（Console Command）；print_operation_tokens（Console Command）；add_intel（Console Command）；clear_intel_pools（Console Command）；grow_intel_network（Console Command）

---

## PrintSynchStuff

> 路径: Console Commands
> **种类**: Console Command

Prints random count and seed

Source: Console Commands Documentation

**相关条目**: print_controllers（Console Command）；print_radar_intel（Console Command）；print_intel_values（Console Command）；print_intel_network（Console Command）；print_operation_tokens（Console Command）

---

## profile

> 路径: Console Commands
> **种类**: Console Command

profile options

### Arguments

- <on> <off> <print> <clear>

Source: Console Commands Documentation

---

## province_ids

> 路径: Console Commands
> **种类**: Console Command
> **别名**: pid

Show province IDs on the map

Source: Console Commands Documentation

**相关条目**: goto_province（Console Command）

---

## provtooltipdebug

> 路径: Console Commands
> **种类**: Console Command
> **别名**: tdebug

Toggles the debug info in province tooltip

Source: Console Commands Documentation

---

## puppet

> 路径: Console Commands
> **种类**: Console Command

Puppets the specified tag

### Arguments

- <Target Country Tag>

Source: Console Commands Documentation

---

## railroads

> 路径: Console Commands
> **种类**: Console Command

Toggle rendering of railroads

Source: Console Commands Documentation

---

## railwaygun

> 路径: Console Commands
> **种类**: Console Command
> **别名**: rg

create railway gun in supply capital

Source: Console Commands Documentation

**相关条目**: railwaygun_damage（Console Command）

---

## railwaygun_damage

> 路径: Console Commands
> **种类**: Console Command
> **别名**: rg_damage

damage railway guns

Source: Console Commands Documentation

**相关条目**: railwaygun（Console Command）；damage_units（Console Command）

---

## random_seed

> 路径: Console Commands
> **种类**: Console Command

reseeds random with specified seed or reseeds random

Source: Console Commands Documentation

---

## randomlog

> 路径: Console Commands
> **种类**: Console Command
> **别名**: rlog

Toggles the random logs.

Source: Console Commands Documentation

---

## rebuildfronts

> 路径: Console Commands
> **种类**: Console Command

Rebuild fronts.

### Arguments

- <Country tag>

Source: Console Commands Documentation

---

## rebuildlayers

> 路径: Console Commands
> **种类**: Console Command

Reload mapmodes.

Source: Console Commands Documentation

---

## reduce_opinion

> 路径: Console Commands
> **种类**: Console Command

Reduce opinion to/from tag

### Arguments

- <Country tag>

Source: Console Commands Documentation

**相关条目**: add_opinion（Console Command）

---

## release

> 路径: Console Commands
> **种类**: Console Command
> **别名**: rls

Released a given country

### Arguments

- Tag of a country to be released

Source: Console Commands Documentation

**相关条目**: InternationalMarket.ReleaseFromMarketStockpile（Console Command）

---

## reload_textures

> 路径: Console Commands
> **种类**: Console Command
> **别名**: rtreload_texture

Reloads all textures, with an optional filter to reload only files that include the given text

### Arguments

- <optional file name filters...>

Source: Console Commands Documentation

**相关条目**: debug_textures（Console Command）；map_icon_reload_type（Console Command）

---

## reloadfx

> 路径: Console Commands
> **种类**: Console Command

Reloads the shader

### Arguments

- Arguments: map/mapname/postfx or *.fx filename

Source: Console Commands Documentation

---

## reloadinterface

> 路径: Console Commands
> **种类**: Console Command

Reloads the entire interface

Source: Console Commands Documentation

---

## reloadoob

> 路径: Console Commands
> **种类**: Console Command

Reloads OOBs

### Arguments

- <Target Country Tag>

Source: Console Commands Documentation

---

## reloadtechnologies

> 路径: Console Commands
> **种类**: Console Command

Reloads the technology database

Source: Console Commands Documentation

---

## reloadweather

> 路径: Console Commands
> **种类**: Console Command

Reload and regenerate weather

### Arguments

- <randomseed>

Source: Console Commands Documentation

---

## remove_core

> 路径: Console Commands
> **种类**: Console Command

Remove core

### Arguments

- <Province ID>

Source: Console Commands Documentation

**相关条目**: add_core（Console Command）

---

## remove_ideas

> 路径: Console Commands
> **种类**: Console Command

Removes ideas (ministers or national spirits) with <ID> to the country. Use 'all' to remove them all

### Arguments

- all|<idea1> <idea2> ...

Source: Console Commands Documentation

**相关条目**: add_ideas（Console Command）；list_ideas（Console Command）

---

## research

> 路径: Console Commands
> **种类**: Console Command

Researches an technology from research slot or all.

### Arguments

- <slot id> or "all"

Source: Console Commands Documentation

**相关条目**: research_fast（Console Command）；ai_research_log（Console Command）；sp_research_all（Console Command）；research_on_icon_click（Console Command）

---

## research_fast

> 路径: Console Commands
> **种类**: Console Command

Base cost of every technology is set to 1 RP

Source: Console Commands Documentation

**相关条目**: sp_fast（Console Command）；fast_forward（Console Command）；Decision.FastRemove（Console Command）；research（Console Command）；ai_research_log（Console Command）；sp_research_all（Console Command）；research_on_icon_click（Console Command）

---

## research_on_icon_click

> 路径: Console Commands
> **种类**: Console Command
> **别名**: roic

Research a technology when clicking on technology tree icon

Source: Console Commands Documentation

**相关条目**: map_icon_reload_type（Console Command）；research（Console Command）；research_fast（Console Command）；ai_research_log（Console Command）；sp_research_all（Console Command）

---

## resign

> 路径: Console Commands
> **种类**: Console Command

Resign from the game

Source: Console Commands Documentation

---

## resistance

> 路径: Console Commands
> **种类**: Console Command

increases decreases resistance in a state

### Arguments

- amount

Source: Console Commands Documentation

**相关条目**: resistance_system（Console Command）

---

## resistance_system

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: resistance（Console Command）

---

## restart

> 路径: Console Commands
> **种类**: Console Command

Restart the game as the current country

Source: Console Commands Documentation

**相关条目**: timer_restart（Console Command）

---

## retire_country_leader

> 路径: Console Commands
> **种类**: Console Command

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: get_country_flag（Console Command）；set_country_flag（Console Command）；list_leader_modifiers（Console Command）

---

## run

> 路径: Console Commands
> **种类**: Console Command

Runs the specified file with list of commands

Source: Console Commands Documentation

---

## savecheck

> 路径: Console Commands
> **种类**: Console Command

Makes a savegame (Test_01), loads the savegame, makes a new savegame (Test_02). Those savegames should look the same.

Source: Console Commands Documentation

---

## savegame

> 路径: Console Commands
> **种类**: Console Command
> **别名**: save

Creates a save file.

Source: Console Commands Documentation

---

## select

> 路径: Console Commands
> **种类**: Console Command
> **别名**: sel

select object by id

### Arguments

- <object id>
- <object type id> (optional)

Source: Console Commands Documentation

---

## set_cosmetic_tag

> 路径: Console Commands
> **种类**: Console Command

Sets 'cosmetic tag' for a specified country

### Arguments

- <country tag>
- <cosmetic tag>

Source: Console Commands Documentation

**相关条目**: drop_cosmetic_tag（Console Command）；tag（Console Command）；tag_color（Console Command）

---

## set_country_flag

> 路径: Console Commands
> **种类**: Console Command

Sets country flag on specified TAG for a duration. Defaults to current country and value 1 with infinite duration.

### Arguments

- <flag name>

Source: Console Commands Documentation

**相关条目**: get_country_flag（Console Command）；get_flag（Console Command）；set_flag（Console Command）；set_global_flag（Console Command）；retire_country_leader（Console Command）

---

## set_debug_unit_controller

> 路径: Console Commands
> **种类**: Console Command
> **别名**: dbg_unit_controller

Sets debug unit controller tag, other countries will not update units

Source: Console Commands Documentation

**相关条目**: debug_unit_controller_weights（Console Command）；track_unit_controller_weights（Console Command）；debug_unit_entity（Console Command）；Debug.DeleteUnitEachTick（Console Command）；debug（Console Command）；debug_sky（Console Command）；hdr_debug（Console Command）；debug_info（Console Command）

---

## set_flag

> 路径: Console Commands
> **种类**: Console Command

Set a flag

### Arguments

- <flag name>

Source: Console Commands Documentation

**相关条目**: get_flag（Console Command）；set_global_flag（Console Command）；get_country_flag（Console Command）；set_country_flag（Console Command）

---

## set_global_flag

> 路径: Console Commands
> **种类**: Console Command

Sets the specified global flag to a value. Defaults to 1

### Arguments

- <flag name>

Source: Console Commands Documentation

**相关条目**: get_flag（Console Command）；set_flag（Console Command）；get_country_flag（Console Command）；set_country_flag（Console Command）

---

## set_mud

> 路径: Console Commands
> **种类**: Console Command

Sets mud for the selected province

Source: Console Commands Documentation

---

## set_ruling_party

> 路径: Console Commands
> **种类**: Console Command

Sets ruling party for the country

### Arguments

- <ideology>

Source: Console Commands Documentation

**相关条目**: add_party_popularity（Console Command）

---

## set_var

> 路径: Console Commands
> **种类**: Console Command

Set a variable

### Arguments

- <var name>

Source: Console Commands Documentation

**相关条目**: get_var（Console Command）

---

## set_weather

> 路径: Console Commands
> **种类**: Console Command

Sets the weather for the selected province (and corresponding region)

### Arguments

- <weather_type>

Source: Console Commands Documentation

**相关条目**: weather（Console Command）；enable_weather（Console Command）；disable_weather（Console Command）

---

## setcontroller

> 路径: Console Commands
> **种类**: Console Command

Sets province controller

### Arguments

- country tag
- province id

Source: Console Commands Documentation

---

## setowner

> 路径: Console Commands
> **种类**: Console Command

Sets state owner

### Arguments

- country tag
- state id

Source: Console Commands Documentation

---

## SetRandomCount

> 路径: Console Commands
> **种类**: Console Command

Sets the randomcount to 0 or arg

Source: Console Commands Documentation

**相关条目**: focus_count（Console Command）

---

## show_all_medals

> 路径: Console Commands
> **种类**: Console Command

Show all medals as achieved in the grid without actually earning them.

### Arguments

- <bronze|silver|gold>

Source: Console Commands Documentation

**相关条目**: forget_medals_and_ribbons（Console Command）；bop_show（Console Command）；show_medal（Console Command）；show_ships（Console Command）；show_ribbon（Console Command）；show_focuses（Console Command）；show_xp_gain（Console Command）；ShowTechBonus（Console Command）

---

## show_all_ribbons

> 路径: Console Commands
> **种类**: Console Command

Show all ribbons as achieved in the grid without actually earning them.

Source: Console Commands Documentation

**相关条目**: forget_medals_and_ribbons（Console Command）；bop_show（Console Command）；show_medal（Console Command）；show_ships（Console Command）；show_ribbon（Console Command）；show_focuses（Console Command）；show_xp_gain（Console Command）；ShowTechBonus（Console Command）

---

## show_enemy_ships

> 路径: Console Commands
> **种类**: Console Command

Toggle always showing of enemy ships

Source: Console Commands Documentation

**相关条目**: show_ships（Console Command）；bop_show（Console Command）；show_medal（Console Command）；show_ribbon（Console Command）；show_focuses（Console Command）；show_xp_gain（Console Command）；ShowTechBonus（Console Command）；show_all_medals（Console Command）

---

## show_focuses

> 路径: Console Commands
> **种类**: Console Command

shows all the hidden focuses

Source: Console Commands Documentation

**相关条目**: loc_check_focuses（Console Command）；list_hidden_focuses（Console Command）；bop_show（Console Command）；show_medal（Console Command）；show_ships（Console Command）；show_ribbon（Console Command）；show_xp_gain（Console Command）；ShowTechBonus（Console Command）

---

## show_medal

> 路径: Console Commands
> **种类**: Console Command

Show the popup for earning a medal without actually earning it.

### Arguments

- <medal_token>
- <bronze|silver|gold>

Source: Console Commands Documentation

**相关条目**: bop_show（Console Command）；show_ships（Console Command）；show_ribbon（Console Command）；show_focuses（Console Command）；show_xp_gain（Console Command）；ShowTechBonus（Console Command）；show_all_medals（Console Command）；ShowBorderTypes（Console Command）

---

## show_ribbon

> 路径: Console Commands
> **种类**: Console Command

Show the popup for earning a ribbon without actually earning it.

### Arguments

- <ribbon_token>

Source: Console Commands Documentation

**相关条目**: bop_show（Console Command）；show_medal（Console Command）；show_ships（Console Command）；show_focuses（Console Command）；show_xp_gain（Console Command）；ShowTechBonus（Console Command）；show_all_medals（Console Command）；ShowBorderTypes（Console Command）

---

## show_ships

> 路径: Console Commands
> **种类**: Console Command

Toggle always showing of player ships

Source: Console Commands Documentation

**相关条目**: show_enemy_ships（Console Command）；bop_show（Console Command）；show_medal（Console Command）；show_ribbon（Console Command）；show_focuses（Console Command）；show_xp_gain（Console Command）；ShowTechBonus（Console Command）；show_all_medals（Console Command）

---

## show_xp_gain

> 路径: Console Commands
> **种类**: Console Command
> **别名**: xp_gain

Show XP gain information.

Source: Console Commands Documentation

**相关条目**: bop_show（Console Command）；show_medal（Console Command）；show_ships（Console Command）；show_ribbon（Console Command）；show_focuses（Console Command）；ShowTechBonus（Console Command）；show_all_medals（Console Command）；ShowBorderTypes（Console Command）

---

## ShowBorderTypes

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: debug_types（Console Command）；BorderLOD.Threaded（Console Command）；bop_show（Console Command）；show_medal（Console Command）；show_ships（Console Command）；show_ribbon（Console Command）；show_focuses（Console Command）；show_xp_gain（Console Command）

---

## ShowTechBonus

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: bop_show（Console Command）；show_medal（Console Command）；show_ships（Console Command）；show_ribbon（Console Command）；show_focuses（Console Command）；show_xp_gain（Console Command）；show_all_medals（Console Command）；ShowBorderTypes（Console Command）

---

## simplified_transport

> 路径: Console Commands
> **种类**: Console Command

Toggle simplified naval transports

Source: Console Commands Documentation

---

## sleep

> 路径: Console Commands
> **种类**: Console Command
> **别名**: wait

Sleep

### Arguments

- time in sec

Source: Console Commands Documentation

---

## sp_add_mastermind

> 路径: Console Commands
> **种类**: Console Command

Add a scientist with max skill in all specializations

Source: Console Commands Documentation

---

## sp_add_scientist

> 路径: Console Commands
> **种类**: Console Command

Add a scientist. Is specified a specialization and level that will be applied to the scientist. If no specialization is specified the level will be applied to all.

ex:

sp_add_scientist 3 nuclear

sp_add_scientist 2

sp_add_scientist

### Arguments

- <Level> (optional)
- <Specialization> (optional)

Source: Console Commands Documentation

**相关条目**: sp_add_selected_scientist_level（Console Command）；sp_add_selected_scientist_trait（Console Command）；sp_set_selected_scientist_level（Console Command）；sp_remove_selected_scientist_trait（Console Command）

---

## sp_add_selected_scientist_level

> 路径: Console Commands
> **种类**: Console Command

Add level and if specified, specifically to a specialization for a scientist. If no specialization is specified, the level will be added for each specialization. Requires the facility view with an attached scientist to be open.

ex:

sp_add_scientist_level 3 nuclear

sp_add_scientist_level 2

### Arguments

- <Level>
- <Specialization> (optional)

Source: Console Commands Documentation

**相关条目**: sp_add_selected_scientist_trait（Console Command）；sp_set_selected_scientist_level（Console Command）；sp_remove_selected_scientist_trait（Console Command）；sp_add_scientist（Console Command）

---

## sp_add_selected_scientist_trait

> 路径: Console Commands
> **种类**: Console Command

Add a trait to the scientist. Requires the facility view with an attached scientist to be open.

ex:

sp_add_scientist_trait my_trait_token

### Arguments

- <Trait>

Source: Console Commands Documentation

**相关条目**: sp_remove_selected_scientist_trait（Console Command）；sp_add_selected_scientist_level（Console Command）；sp_set_selected_scientist_level（Console Command）；sp_add_scientist（Console Command）；log_advisor_trait_errors（Console Command）

---

## sp_available

> 路径: Console Commands
> **种类**: Console Command

Trigger available returns true for all Special Projects.

ex:

sp_available

Source: Console Commands Documentation

---

## sp_breakthrough

> 路径: Console Commands
> **种类**: Console Command
> **别名**: sp_br

Create breakthrough points.

### Arguments

- <amount> optional <specialization>

Source: Console Commands Documentation

---

## sp_fast

> 路径: Console Commands
> **种类**: Console Command

All phases in Special Projects take now 1 day to complete.

For prototype phase, it's the iterations that will take 1 day. And it will require as many iterations as usual.

ex:

sp_fast

Source: Console Commands Documentation

**相关条目**: fast_forward（Console Command）；research_fast（Console Command）；Decision.FastRemove（Console Command）

---

## sp_instant

> 路径: Console Commands
> **种类**: Console Command

All started Special Projects finish on the daily tick. It skips the iterations of the Prototyping phase and their reward.

ex:

sp_instant

Source: Console Commands Documentation

**相关条目**: Agency.Instant（Console Command）；instant_prepare（Console Command）；instant_wargoal（Console Command）；Operation.Instant（Console Command）；IntelNetwork.Instant（Console Command）；Agency.InstantSlotUnlock（Console Command）

---

## sp_prototype_reward

> 路径: Console Commands
> **种类**: Console Command
> **别名**: spr

Trigger a specified prototype reward during a project.

Source: Console Commands Documentation

---

## sp_remove_selected_scientist_trait

> 路径: Console Commands
> **种类**: Console Command

Remove a trait from the scientist. Requires the facility view with an attached scientist to be open.

ex:

sp_remove_selected_scientist_trait my_trait_token

Source: Console Commands Documentation

**相关条目**: sp_add_selected_scientist_trait（Console Command）；sp_add_selected_scientist_level（Console Command）；sp_set_selected_scientist_level（Console Command）；sp_add_scientist（Console Command）；log_advisor_trait_errors（Console Command）

---

## sp_research_all

> 路径: Console Commands
> **种类**: Console Command
> **别名**: sp_ra

Research all special projects. If no scientist exist it will create one, otherwise it will pick an arbitrary one. Imagine there is a secret hidden facility

in a controlled province where the projects are researched.

Source: Console Commands Documentation

**相关条目**: research（Console Command）；research_fast（Console Command）；ai_research_log（Console Command）；research_on_icon_click（Console Command）

---

## sp_set_selected_scientist_level

> 路径: Console Commands
> **种类**: Console Command

Set level and if specified, specifically to a specialization for a scientist. If no specialization is specified, the level will be added for each specialization. Requires the facility view with an attached scientist to be open.

ex:

sp_set_scientist_level 3 nuclear

sp_set_scientist_level 2

### Arguments

- <Level>
- <Specialization> (optional)

Source: Console Commands Documentation

**相关条目**: sp_add_selected_scientist_level（Console Command）；sp_add_selected_scientist_trait（Console Command）；sp_remove_selected_scientist_trait（Console Command）；sp_add_scientist（Console Command）

---

## sp_unlock_all

> 路径: Console Commands
> **种类**: Console Command

All Special Projects are always visible and available. Whether or not the triggers returns true, and whether the parents are completed.

ex:

sp_unlock_all

Source: Console Commands Documentation

**相关条目**: faction_unlock（Console Command）；Agency.InstantSlotUnlock（Console Command）

---

## spawn

> 路径: Console Commands
> **种类**: Console Command

Spawns a unit in a province

### Arguments

- <SubUnit Type>
- <Province ID>
- <Amount>

Source: Console Commands Documentation

**相关条目**: spawn_3D_models（Console Command）

---

## spawn_3D_models

> 路径: Console Commands
> **种类**: Console Command

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: spawn（Console Command）

---

## spawnactor

> 路径: Console Commands
> **种类**: Console Command

Spawns an actor with an optional animation

### Arguments

- <Actorname>
- <Province ID>
- <Animation> OPTIONAL

Source: Console Commands Documentation

---

## srgb

> 路径: Console Commands
> **种类**: Console Command

Toggles sRGB

Source: Console Commands Documentation

---

## supply_debug.show_debug_lines_rail

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: supply_debug.show_debug_lines_train（Console Command）；supply_debug.show_debug_lines_supply（Console Command）；supply_debug.show_debug_rivers（Console Command）；debug_lines（Console Command）；debug_show_event_ID（Console Command）；debug_validate_supply（Console Command）；bop_show（Console Command）；show_medal（Console Command）

---

## supply_debug.show_debug_lines_supply

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: supply_debug.show_debug_lines_rail（Console Command）；supply_debug.show_debug_lines_train（Console Command）；supply_debug.show_debug_rivers（Console Command）；debug_lines（Console Command）；debug_show_event_ID（Console Command）；debug_validate_supply（Console Command）；bop_show（Console Command）；show_medal（Console Command）

---

## supply_debug.show_debug_lines_train

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: supply_debug.show_debug_lines_rail（Console Command）；supply_debug.show_debug_lines_supply（Console Command）；supply_debug.show_debug_rivers（Console Command）；debug_lines（Console Command）；debug_show_event_ID（Console Command）；debug_validate_supply（Console Command）；bop_show（Console Command）；show_medal（Console Command）

---

## supply_debug.show_debug_rivers

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: supply_debug.show_debug_lines_rail（Console Command）；supply_debug.show_debug_lines_train（Console Command）；supply_debug.show_debug_lines_supply（Console Command）；debug_rivers（Console Command）；debug_show_event_ID（Console Command）；debug_validate_supply（Console Command）；Draw.Rivers（Console Command）；bop_show（Console Command）

---

## supply_toggle_flow_penalties

> 路径: Console Commands
> **种类**: Console Command

Toggle the supply penalties due to bad supply flow

Source: Console Commands Documentation

**相关条目**: toggle_hidden_techs（Console Command）；toggle_silhouette_portraits（Console Command）；toggle_offset_ai_daily_update（Console Command）；add_temp_supply_node（Console Command）；debug_validate_supply（Console Command）；supply_debug.show_debug_rivers（Console Command）；supply_debug.show_debug_lines_rail（Console Command）；supply_debug.show_debug_lines_train（Console Command）

---

## tag

> 路径: Console Commands
> **种类**: Console Command

Switch tag to another country

### Arguments

- <Country tag>

Source: Console Commands Documentation

**相关条目**: tag_color（Console Command）；set_cosmetic_tag（Console Command）；drop_cosmetic_tag（Console Command）

---

## tag_color

> 路径: Console Commands
> **种类**: Console Command

Test setting a country's color

Source: Console Commands Documentation

**相关条目**: tag（Console Command）；set_cosmetic_tag（Console Command）；drop_cosmetic_tag（Console Command）

---

## teleport

> 路径: Console Commands
> **种类**: Console Command
> **别名**: tp

Teleports selected armies or ships to the specified province

### Arguments

- <province_id>

Source: Console Commands Documentation

---

## Terrain.MipLevels

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Tree.MipLevels（Console Command）；Draw.Terrain（Console Command）；debug_terrain（Console Command）

---

## test

> 路径: Console Commands
> **种类**: Console Command

This is a placeholder command. Use it for your debug code if you need to quickly test something locally. Or copy and paste it to create a new console command.

Source: Console Commands Documentation

**相关条目**: test_log（Console Command）；test_save_mode（Console Command）；test_naval_move_danger（Console Command）；operation_test_phase_selection（Console Command）；CounterIntelligence.TestShieldColors（Console Command）

---

## test_log

> 路径: Console Commands
> **种类**: Console Command

Enable / Disable tests

Source: Console Commands Documentation

**相关条目**: test（Console Command）；test_save_mode（Console Command）；test_naval_move_danger（Console Command）；operation_test_phase_selection（Console Command）；CounterIntelligence.TestShieldColors（Console Command）；ai_pp_log（Console Command）；ai_research_log（Console Command）；ai_idea_desire_log（Console Command）

---

## test_naval_move_danger

> 路径: Console Commands
> **种类**: Console Command

Tests if path between two regions is blocked for surface warships

### Arguments

- <from region id>
- <to region id>

Source: Console Commands Documentation

**相关条目**: test（Console Command）；test_log（Console Command）；test_save_mode（Console Command）；operation_test_phase_selection（Console Command）；CounterIntelligence.TestShieldColors（Console Command）

---

## test_save_mode

> 路径: Console Commands
> **种类**: Console Command

Sets if save game for failed test should be for current or previous day

Source: Console Commands Documentation

**相关条目**: test（Console Command）；test_log（Console Command）；test_naval_move_danger（Console Command）；operation_test_phase_selection（Console Command）；CounterIntelligence.TestShieldColors（Console Command）

---

## testevent

> 路径: Console Commands
> **种类**: Console Command

Tests an event without triggering it

### Arguments

- <Event ID>
- <Character ID>

Source: Console Commands Documentation

---

## testrtti

> 路径: Console Commands
> **种类**: Console Command

Tests performance for RTTI

### Arguments

- <test case>

Source: Console Commands Documentation

---

## testtool

> 路径: Console Commands
> **种类**: Console Command

Testing tool.

Source: Console Commands Documentation

---

## theatersrebuild

> 路径: Console Commands
> **种类**: Console Command
> **别名**: trebuild

Rebuilds all theatres in the world. All orders will be cleaned.

Source: Console Commands Documentation

---

## threat

> 路径: Console Commands
> **种类**: Console Command
> **别名**: tension

Adds or show threat level of player

### Arguments

- threat amount

Source: Console Commands Documentation

---

## time

> 路径: Console Commands
> **种类**: Console Command

What time is it?

Source: Console Commands Documentation

---

## timer

> 路径: Console Commands
> **种类**: Console Command

Prints out debug timing info

Source: Console Commands Documentation

**相关条目**: timer_dump（Console Command）；timer_stop（Console Command）；timer_reset（Console Command）；timer_start（Console Command）；timer_restart（Console Command）；gamestate_timer（Console Command）

---

## timer_dump

> 路径: Console Commands
> **种类**: Console Command

Dumps debug timing info

Source: Console Commands Documentation

**相关条目**: timer（Console Command）；timer_stop（Console Command）；timer_reset（Console Command）；timer_start（Console Command）；timer_restart（Console Command）；gamestate_timer（Console Command）；ai_dump（Console Command）；oos_dump（Console Command）

---

## timer_reset

> 路径: Console Commands
> **种类**: Console Command

Resets debug timing

Source: Console Commands Documentation

**相关条目**: timer（Console Command）；timer_dump（Console Command）；timer_stop（Console Command）；timer_start（Console Command）；timer_restart（Console Command）；gamestate_timer（Console Command）

---

## timer_restart

> 路径: Console Commands
> **种类**: Console Command

Restarts (resets and starts) debug timing

Source: Console Commands Documentation

**相关条目**: restart（Console Command）；timer（Console Command）；timer_dump（Console Command）；timer_stop（Console Command）；timer_reset（Console Command）；timer_start（Console Command）；gamestate_timer（Console Command）

---

## timer_start

> 路径: Console Commands
> **种类**: Console Command

Starts debug timing

Source: Console Commands Documentation

**相关条目**: timer（Console Command）；timer_dump（Console Command）；timer_stop（Console Command）；timer_reset（Console Command）；timer_restart（Console Command）；gamestate_timer（Console Command）；operation_start（Console Command）

---

## timer_stop

> 路径: Console Commands
> **种类**: Console Command

Stops debug timing

Source: Console Commands Documentation

**相关条目**: timer（Console Command）；timer_dump（Console Command）；timer_reset（Console Command）；timer_start（Console Command）；timer_restart（Console Command）；gamestate_timer（Console Command）

---

## toggle_hidden_techs

> 路径: Console Commands
> **种类**: Console Command
> **别名**: tht

Toggle show/hide all hidden techs.

Source: Console Commands Documentation

**相关条目**: list_hidden_focuses（Console Command）；toggle_silhouette_portraits（Console Command）；supply_toggle_flow_penalties（Console Command）；toggle_offset_ai_daily_update（Console Command）

---

## toggle_offset_ai_daily_update

> 路径: Console Commands
> **种类**: Console Command

Whether a country's ai daily update should be spread over a day

Source: Console Commands Documentation

**相关条目**: toggle_hidden_techs（Console Command）；toggle_silhouette_portraits（Console Command）；supply_toggle_flow_penalties（Console Command）；update_loc（Console Command）；Update.Particles（Console Command）；Update.Animations（Console Command）

---

## toggle_silhouette_portraits

> 路径: Console Commands
> **种类**: Console Command

Enables and disables silhouette portraits.

Source: Console Commands Documentation

**相关条目**: toggle_hidden_techs（Console Command）；supply_toggle_flow_penalties（Console Command）；toggle_offset_ai_daily_update（Console Command）

---

## track_unit_controller_weights

> 路径: Console Commands
> **种类**: Console Command
> **别名**: track_ucw

Will start tracking unit controller weights for current country, should be used together with debug_unit_controller_weights to view the data.

Source: Console Commands Documentation

**相关条目**: debug_unit_controller_weights（Console Command）；set_debug_unit_controller（Console Command）；unit_stats（Console Command）；unit_address（Console Command）；debug_unit_entity（Console Command）；Debug.DeleteUnitEachTick（Console Command）

---

## traderoutes

> 路径: Console Commands
> **种类**: Console Command

Toggle visibility of trade routes

Source: Console Commands Documentation

---

## Tree.MipLevels

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: Terrain.MipLevels（Console Command）；Draw.Tree（Console Command）；debug_orders_tree（Console Command）

---

## trigger

> 路径: Console Commands
> **种类**: Console Command
> **别名**: t

Runs a scripted trigger on selected scope

### Arguments

- <tag> scripted_trigger_name

Source: Console Commands Documentation

**相关条目**: eval_trigger（Console Command）；trigger_docs（Console Command）；trigger_ability（Console Command）；pause_on_trigger（Console Command）；InternationalMarket.AddSubsidyForTrigger（Console Command）

---

## trigger_ability

> 路径: Console Commands
> **种类**: Console Command

triggers an ability

### Arguments

- <ability_name>

Source: Console Commands Documentation

**相关条目**: trigger（Console Command）；eval_trigger（Console Command）；trigger_docs（Console Command）；pause_on_trigger（Console Command）；InternationalMarket.AddSubsidyForTrigger（Console Command）

---

## trigger_docs

> 路径: Console Commands
> **种类**: Console Command
> **别名**: effect_docsscripting_docsdocs

Print docs for triggers, effects and variables

Source: Console Commands Documentation

**相关条目**: trigger（Console Command）；eval_trigger（Console Command）；trigger_ability（Console Command）；pause_on_trigger（Console Command）；InternationalMarket.AddSubsidyForTrigger（Console Command）

---

## unit_address

> 路径: Console Commands
> **种类**: Console Command

Get the address of the first selected unit, for debugging

Source: Console Commands Documentation

**相关条目**: unit_stats（Console Command）；debug_unit_entity（Console Command）；Debug.DeleteUnitEachTick（Console Command）；set_debug_unit_controller（Console Command）；debug_unit_controller_weights（Console Command）；track_unit_controller_weights（Console Command）

---

## unit_stats

> 路径: Console Commands
> **种类**: Console Command

lists stats of selected units

Source: Console Commands Documentation

**相关条目**: pathfind_stats（Console Command）；unit_address（Console Command）；debug_unit_entity（Console Command）；Debug.DeleteUnitEachTick（Console Command）；set_debug_unit_controller（Console Command）；debug_unit_controller_weights（Console Command）；track_unit_controller_weights（Console Command）

---

## Update.Animations

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: update_loc（Console Command）；Update.Particles（Console Command）；toggle_offset_ai_daily_update（Console Command）

---

## Update.Particles

> 路径: Console Commands
> **值类型**: boolean
> **种类**: Tweakable Variable

No description in the documentation.

Source: Console Commands Documentation

**相关条目**: update_loc（Console Command）；Update.Animations（Console Command）；toggle_offset_ai_daily_update（Console Command）

---

## update_loc

> 路径: Console Commands
> **种类**: Console Command

Updates the localization tag file

### Arguments

- localization tag

Source: Console Commands Documentation

**相关条目**: Update.Particles（Console Command）；Update.Animations（Console Command）；toggle_offset_ai_daily_update（Console Command）；loc_check（Console Command）；loc_check_events（Console Command）；loc_check_focuses（Console Command）；dump_equipment_loc（Console Command）；loc_check_decisions（Console Command）

---

## updateequipments

> 路径: Console Commands
> **种类**: Console Command

Updates the equipment database

Source: Console Commands Documentation

---

## updatesubunits

> 路径: Console Commands
> **种类**: Console Command

Updates the subunit database

Source: Console Commands Documentation

---

## version

> 路径: Console Commands
> **种类**: Console Command

Show current game version

Source: Console Commands Documentation

---

## war_relations

> 路径: Console Commands
> **种类**: Console Command

Prints war relations info

### Arguments

- <tag>

Source: Console Commands Documentation

**相关条目**: prep_for_war（Console Command）；add_war_support（Console Command）；build_war_blobs（Console Command）

---

## weather

> 路径: Console Commands
> **种类**: Console Command

Toggle weather simulation

Source: Console Commands Documentation

**相关条目**: set_weather（Console Command）；enable_weather（Console Command）；disable_weather（Console Command）

---

## whitepeace

> 路径: Console Commands
> **种类**: Console Command
> **别名**: wp

White peace with the specified countries.

### Arguments

- <country tags>

Source: Console Commands Documentation

---

## window

> 路径: Console Commands
> **种类**: Console Command
> **别名**: wnd

Opens or closes the specified window

### Arguments

- Arguments: open/close
- window gui name

Source: Console Commands Documentation

---

## xp

> 路径: Console Commands
> **种类**: Console Command

Gives Army, navy and air experience to player

### Arguments

- XP amount

Source: Console Commands Documentation

---
