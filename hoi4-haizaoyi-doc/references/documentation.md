# HOI4 官方完整文档（Documentation，11 篇）

> 来源: https://hoi4doc.dev/  （官方按作用域整理的效果/触发器/修正/控制台命令/本地化/集合/数学函数完整说明）
> 用法: 每篇为一个章节，内部含目录、按作用域分组的关键字说明与示例，适合系统通读；单条命令速查仍优先查对应 types 文件。

---

## Console Commands Documentation

> 源文件: console_commands_documentation.md
Console commands are split into two categories: actual commands and tweakable
variables.

Tweakable variables differ from console command in that they are more
specialized and usualy modify a single variable in the game. They are often
used to toggle on or off some behavior.

Console command are more general purpose and can affect a wider variety of
stuff, such as reloading some file, toggling off some gfx effects, starting
a civil war, ...

### Table of Content

- All Console Commands

- All Tweakable Variables

### All Console Commands

### 3dstats

Toggles 3D Stats

### AddFunds

- Aliases: mio.AddFunds, IndustrialOrganisation.AddFunds

- Arguments: <Industrial Organisation token> (optional), <Funds amount> (optional)

```pdx
Add funds to one or all Military Industrial Organisations
ex:
AddFunds org_token 2000
AddFunds org_token // default added funds is NDefines::NIndustrialOrganisation::FUNDS_FOR_SIZE_UP
AddFunds 2000 // Funds added to all the player's MIOs
AddFunds // default funds amount added to all the player's MIOs
```

### AddSize

- Aliases: mio.AddSize, IndustrialOrganisation.AddSize

- Arguments: <Industrial Organisation token> (optional), <capacity amount> (optional)

```pdx
Add sizes to one or all Military Industrial Organisations.
ex:
AddSize org_token 2
AddSize org_token // adds 1 size
AddSize 2 // adds input size to all the player's MIOs
AddSize // adds 1 size to all the player's MIOs
```

### AddTaskCapacity

- Aliases: mio.AddTaskCapacity, IndustrialOrganisation.AddTaskCapacity

- Arguments: <Industrial Organisation token> (optional), <capacity amount> (optional)

```pdx
Add task capacity to one or all Military Industrial Organisations.
Value can be negative but final task capacity will be capped at 0.
ex:
AddTaskCapacity org_token 2
AddTaskCapacity org_token // adds 1 capacity
AddTaskCapacity 2 // adds input capacity to all the player's MIOs
AddTaskCapacity // adds 1 capacity to all the player's MIOs
```

### Agency.Instant

Activates Operation.Instant, IntelNetwork.Instant, Agency.InstantSlotUnlock and Agency.Autocomplete

### Audio.PlayEffect

- Arguments: effect_name

Play the specified sound effect

### CrashReporter.DeleteCrashData

Delete local crash dumps older than X days.

### CrashReporter.SimulateCrash

Simulates a crash (resulting in the game exiting).

### IP

Shows your IP

### InternationalMarket.AddSubsidyForTags

- Arguments: <CIC>, <Archetype>, <Tag>

Add a Equipment Subsidy to the player's international market.

### InternationalMarket.AddSubsidyForTrigger

- Arguments: <CIC>, <Archetype>, <ScriptedTrigger>

Add a Equipment Subsidy to the player's international market.

### InternationalMarket.CancelPurchase

- Arguments: <SellerTag>, <BuyerTag>, <ContractIndex>

Cancel the purchase contract between the seller and the buyer

### InternationalMarket.Dev.SetMarketRequestAutomation

- Arguments: <AcceptMarketAccess>, <SendMarketAccess>, <AcceptPurchase>

Set the market requests automation state

### InternationalMarket.ReleaseFromMarketStockpile

- Arguments: <EquipmentName>, <EquipmentAmount>

Release equipment to main stockpile from market stockpile

### InternationalMarket.RequestPurchase

- Arguments: <SellerTag>, <BuyerTag>, <PaidCivs>, <EquipmentName>, <EquipmentAmount>

Request Equipment Purchase.

### InternationalMarket.ReserveToMarketStockpile

- Arguments: <EquipmentName>, <EquipmentAmount>

Reserve equipment from main stockpile to market stockpile

### InternationalMarket.SetPriceLevel

- Arguments: <EquipmentName>, <Level>

Sets the price level for the given equipment in the Market Stockpile

### ListIncorrectCenterOfRegions

- Not available in release build

List regions center point that is located within another region

### PostEffectVolumes.Default

- Arguments: posteffect_values name

- Not available in release build

Toggles default posteffect values

### PrintSynchStuff

Prints random count and seed

### SetRandomCount

Sets the randomcount to 0 or arg

### acclimatization

- Aliases: acc

- Arguments: <climate_name>, <value 0-100>

Sets the acclimatization on a division(s).

### add_autonomy

### add_cic_bank

- Aliases: stonks, cic, bank

- Arguments: <value>

Add CIC to the CIC bank (negative value subtracts)

### add_core

- Arguments: <Province ID>

Add core

### add_critical_hit

- Arguments: <critical_hit_name>

add critical hit to selected ships

### add_diplo

Adds diplomatic entroute

### add_equipment

- Aliases: ae

- Arguments: equipment amount, equipment name

Gives player amount of equipment that has the specified name

### add_exile_manpower

- Arguments: <TAG>, <value>

Adds legitimacy to specified tag. add_legitimacy TAG amount

### add_fake_armies

Creates fake intel armies for the player

### add_fleet_arrow

- Arguments: color

- Not available in release build

Add an arrow around a strategic region

### add_ideas

- Arguments: all|<idea1> <idea2> ...>

Adds ideas (ministers or national spirits) with <ID> to the country. Use 'all' to add them all

### add_intel

Set the values of a static intel pool against a specific country. E.g. `add_intel GER POL army=10`

### add_latest_equipment

- Aliases: ale

- Arguments: equipment amount

Gives player amount of latest equipment variants

### add_legitimacy

- Arguments: <TAG>, <value>

Adds legitimacy to specified tag. add_legitimacy TAG amount

### add_mines

- Aliases: mines

- Arguments: <Amount of naval mines>

Add naval mines to selected region(s)

### add_opinion

- Arguments: <Country tag>

Add opinion to/from tag

### add_party_popularity

- Arguments: <party>, <amount>

Adds party popularity for specified party to the current country

### add_rain

- Arguments: <rain_amount>

Adds rain to the selected province

### add_snow

- Arguments: <snow_amount>

Adds snow to the selected province

### add_stability

- Aliases: st

- Arguments: unity amount

Gives/removes stability from player

### add_subsidies

### add_subsidies_second

### add_tech

### add_temp_supply_node

- Not available in release build

Add temp supply node

### add_war_support

- Aliases: ws

- Arguments: unity amount

Gives/removes war support from player

### ai

Toggles the AI on or off

### ai_accept

- Aliases: yesman

Toggles AI always accept diplomacy

### ai_dump

- Aliases: aidump

- Not available in release build

Dump AI data to log file

### ai_force_equipment

Force the AI to only spend army XP on equipment design

### ai_force_template

Force the AI to only spend army XP on template design

### ai_front_dump

- Aliases: aifrontdump

- Not available in release build

Dump AI front data to log file, needs to have a unit selected

### ai_front_id

Get the address of selected group's front debug id

### ai_idea_desire_log

Prints AI desire for ideas to log. For Current country only.

### ai_invasion

Toggles AI AI naval invasions

### ai_pp_log

Prints AI use of PP to log

### ai_research_log

- Not available in release build

Toggles ai research logging

### ai_trace

- Not available in release build

Toggles the AI Trace window

### aircombat

- Aliases: airc

- Arguments: <scenario name>, <result name>, <province id>, <state id with airbase>, <state id with airbase>, <equipment type>, <equipment type>, [equipment creator country], [equipment creator country]

- Not available in release build

Spawns an air combat in desired location.

### airealism

Enable realistic AI

### aiview

Enable AI debug info

### allowdiplo

- Aliases: adiplo, nocb

Allows to use all diplomatic actions for no matter the rules.

### allowideas

Allows to learn all ideas.

### allowoperations

Allows to execute all operations.

### allowtraits

Allows to learn all traits.

### analyzetheatres

- Aliases: anth

Analyze theatres for errors.

### annex

- Arguments: <Target Country Tag>

Begin annex/annexes the specified tag

### armageddon

Deliver a thermonuclear strike to every state in the game.

### auto_unpause

- Arguments: [speed 1-5]

- Not available in release build

Auto-unpause at given speed (1-5) when clients catch up. No argument to disable.

### bloom

- Not available in release build

Toggles bloom

### bop_add

- Arguments: <ID>, <value>

Changes the value of the specified power balance.

### bop_addmod

- Arguments: <ID>, <ModID>

Adds static modifier to a power balance.

### bop_remove

- Arguments: <ID>

Deactivates a power balance for the current country.

### bop_rmmod

- Arguments: <ID>, <ModID>

Removes static modifier from a power balance.

### bop_set

- Arguments: <ID>

Activates a power balance for the current country.

### bop_show

Shows current country's active power balances.

### browser

- Arguments: url

- Not available in release build

Show browser window

### build_war_blobs

Prints a list of all your wars

### building_health

- Aliases: bhealth

- Arguments: <building type>, <state or prov id>, <building level>, <health to add>

Changes specified building health

### bypass_invasion_superiority_check

- Aliases: bisc

Ignore superiority in the strategic areas crossed by a naval invasion order

### cameraclamp

Toggles the camera clamping

### capture_commander

- Arguments: <owner_tag>, <leader>

Capture an enemy commander for the player country. <province_id> is required if the commander is not deployed.

### cityreload

Reloads the cities

### civilwar

- Arguments: <ideology>, [target country tag]

Spawns a civil war

### clear_critical_hits

clear all critical hits

### clear_intel_pools

Reset the specified intel pool

### clear_tech

### collaboration

Adds collaborations against selected country. Right click to select a country and use "collaboration 0.3

```pdx
### collision

- Aliases: debug_collision

Toggles debug display of normals/bounding boxes/collision

### combat_analyzer

- Arguments: <TAG1>, <TAG2>, <OOB1>, <OOB2>, <num runs> OPTIONAL, <num days> OPTIONAL

Runs a combat between the 2 OOBs owned by the two TAGs either until done or for the specified number of days.
Using <num runs> the combat will be run multiple times and the averages are printed

### combatsound

How often does the combat view give a random sound? 0-50

### combattest

- Not available in release build

combat simulation process

### compare_to_last_checksum

Compare current checksum with the most recent dump

### compliance

- Arguments: amount

increases decreases compliance in a state

### cp

- Arguments: CP amount

Gives command power to player

### createarmygroup

Create field marshal group from selected groups

### createlean

- Not available in release build

Create LEAN textures

### ct

Puts timer info in clipboard

### damage_units

- Arguments: <org>, <str>, <num>

Damage or heal selected units or units under pointer if there is none selected. Enter 1 argument to apply damage for both types, two for individual both types

### dbg_enable_scripted_gui

- Arguments: <scope>

- Not available in release build

Enables scripted GUIs

### dbg_prov

- Arguments: <int>

- Not available in release build

Sets type of debugging information on provinces.

### dbg_task_force_role_insignia_assignment

- Aliases: tfria

print the role that would be deduced for the selected task force

### dbg_tf_fulfillment

Show the managed fulfillment of a taskforce (exepected number of ships after all ships have been merged in)

### debug

Toggle debug mode on/off.

### debug_achievements

- Not available in release build

Enables popups for achievements to debug them

### debug_achievements_clear

- Not available in release build

Clear all achievements and user stats

### debug_air_vs_land

- Aliases: dbg_cas

- Not available in release build

Toggle debug mode for air vs land combat.

### debug_army_entity

- Aliases: dae

Shows debug entity for all armies

### debug_assert

- Not available in release build

Toggles asserts on/off

### debug_bloom

Toggles Bloom on/off

### debug_borders

Toggles Borders on/off

### debug_checkportraitssanity

Analyse all characters' portraits and write failures in error log

### debug_cities

Toggles Cities painting mode on/off

### debug_crash

- Aliases: crash

- Not available in release build

Crash!

### debug_custom_achievements

For testing custom achievements, clear completion status (delete files on cloud storage) and reload mod achievement files

### debug_diploactions

- Not available in release build

Start Counting diplomatic actions

### debug_dumpdiploactions

- Not available in release build

Dump diplomatic action data to game log

### debug_dumpevents

Dump Event data to game log

### debug_entities

- Not available in release build

Toggles Debug entities

### debug_events

Start Counting events

### debug_force_capitulate

- Aliases: dfc

- Arguments: <tag>

forces capitulation of a country on next daily tick

### debug_front_sections

- Aliases: dbg_fs

- Arguments: <Theatre index>, <Front index>, <Section index>

Visual debug of theatres, fronts and sections.

### debug_fronts

- Not available in release build

Toggles interpolated fronts debug

### debug_info

- Not available in release build

Toggles Debug info

### debug_lines

- Not available in release build

Toggles Debuglines

### debug_lockcamera

Toggles Camera locked on/off

### debug_nogui

Toggles GUI on/off

### debug_nomouse

Toggles mouse scrollwheel on/off

### debug_norender

Toggle rendering of map

### debug_off_front_snap

- Aliases: dbg_fsnap

- Not available in release build

Toggles offensive fronts snapping debug

### debug_orders_tree

- Aliases: dot

- Not available in release build

Print out debug about orders chain.

### debug_particle

- Not available in release build

Toggles Particles Debug info

### debug_postfx

Toggles PostFX on/off

### debug_rivers

Toggles Rivers on/off

### debug_show_event_ID

Shows event ID

### debug_sky

Toggles Sky on/off

### debug_smooth

Toggle framesmoothing

### debug_tactics

Toggle visibility of debug tooltip for tactics

### debug_terrain

Toggles Terrain on/off

### debug_texture

- Not available in release build

draws textures like bloom

### debug_textures

- Not available in release build

Writes Texture info to application debug log

### debug_tooltip

Toggles Tooltips on/off

### debug_trees

Toggles Trees on/off

### debug_types

- Not available in release build

Will print the data type for all dynamic reference objects. Can only be used if using RTTI.

### debug_unit_controller_weights

- Aliases: dbg_ucw

- Arguments: <weight token>

Visual debug of unit controller weights. Enable track_unit_controller_weights first!

### debug_unit_entity

- Aliases: dbg_ue

Print out the entity hierarchy.

### debug_validate_supply

- Aliases: dbg_sply

- Not available in release build

Toggle debug validate supply cache.

### debug_water

Toggles Water on/off

### debug_wireframe

- Not available in release build

Toggles forced wireframe on/off

### debug_zoom

Zooms in the game

### deironman

- Not available in release build

Removes Ironman status from current game.

### deleteallairwings

- Aliases: delallair

Delete all airwings.

### deleteallunits

- Aliases: delall

Delete all armies and fleets of the specified countries.

### deleteallunitsbut

- Aliases: delallbut

Delete all armies and fleets of ALL countries, except specified one.

### deltat

- Arguments: <speed factor>

control animation speeds

### disable_ai

Disables the AI

### disable_weather

Disable weather simulation

### drop_cosmetic_tag

- Arguments: <country tag>

Drops 'cosmetic tag' for a specified country

### dump_cached_random_logs

dumps cached random logs

### dump_checksum

Compute and store the checksum in a file

### dump_equipment_loc

- Arguments: desc: Dump equipment descriptions instead of the names, <country_tag>: Multiple allowed. Only include loc strings for the given countries. Generic loc strings are included if no tags are given, or with argument 'generic'., <type>: Multiple allowed. Only include equipment that are all of the given types, e.g. 'armor anti_tank' will only include tank destroyers., path=<filepath>: File path to write the dump to. Default is 'logs/equipment_loc.csv'.

Dumps equipment loc strings to file. All arguments are optional.

### dump_garrison_templates

Dump garrison templates to game log

### dump_synchronized_members

Dump the synchronized game state (the one that has checksum ID 2)

### easy_decisions

- Aliases: ezd

### effect

- Aliases: e

- Arguments: <tag> scripted_effect_name

Runs a scripted effect on selected scope

### empty_fuel_tanks

- Arguments: Fuel amount

Clear fuel tanks of all armies

### emulate_ai_operative_assignment

Log ai operative assignment if it were to run this tick. Takes as first argument the tag of the country to test, default to the player's.

### enable_ai

Enables the AI

### enable_weather

Enable weather simulation

### endraids

- Arguments: <Success Level: 1-4 OR { failure, limitedsuccess, success, criticalsuccess}>

- Not available in release build

Instantly end all active raids, optionally with a specific success level

### energy_ratio

- Aliases: er

- Arguments: Energy ratio

Set Energy Ratio for the factories without coal consumption

### error

Show errors in log

### eval_effect

Runs the inlined effect on a selected scope

### eval_trigger

Runs the inlined trigger on a selected scope

### event

- Arguments: event id, <Target Country Tag>

Executes an event

### faction_goal_slot

- Aliases: fgs

- Arguments: category, amount

Adds a faction goal slot, categories are short medium long

### faction_influence

- Aliases: finf

- Arguments: amount, countrytag

Adds faction influence (stored) to the country, on default it takes the player country if no tag is provided

### faction_initiative

- Aliases: fi

- Arguments: amount, countrytag

Adds faction initiative to the country, on default it takes the player country if no tag is provided

### faction_unlock

- Aliases: fu

- Arguments: type

Unlocks a part of the faction, can take the argument military (m) or research (r)

### fast_forward

- Arguments: <amount of days>, <observer>

Fast forward a set amount of days

### finish_decision

- Arguments: <decision id> or
```

all

```pdx
Finish timed missions instantly

### flagsoutput

- Arguments: <path>

Creates texture atlas files from memory.

### focus_count

- Arguments: <Target Country Tag>

Counts how many focuses a tag has. For science

### force_operative_detection

- Aliases: snitch

Print intel network related information

### forget_medals_and_ribbons

- Not available in release build

Make the game forget that you have earned medals and ribbons.

### fow

- Aliases: debug_fow

- Arguments: <Province ID> OPTIONAL

Turns off fog of war in a province or in general

### freefocuses

- Aliases: ff

Enable freely activating any focuses

### fronts

Toggle visibility of the foreign fronts

### fuel

- Aliases: army_juice

- Arguments: Fuel amount

Adds/removes fuel to the player

### fuel_gain

- Arguments: Daily Fuel amount

Adds/removes daily fuel gain for player

### fullscreen

Toggles fullscreen

### gain_xp

- Arguments: <trait>

Gain xp for selected leader or for a leader trait

### gamespeed

- Arguments: speed <0-5>

Set the current game speed, pausing the game at speed 0.

### gamestate_timer

- Aliases: gstimer

- Arguments: on / off

Enable / Disable recording of how long an hour / day / week etc takes to process.

### gbpaint

- Arguments: layer, channel

- Not available in release build

Toggles gradient border painting

### gbreload

- Not available in release build

Reloads gradient borders

### get_capital

- Arguments: <Country tag>

Get the capital of a country

### get_country_flag

- Arguments: <flag name>

Gets country flag on specified TAG. Defaults to current country

### get_flag

- Arguments: <flag name>

Get a flag

### get_var

- Arguments: <var name>

Gets a variable

### goto_province

- Arguments: province id

Centers to province

### goto_region

- Arguments: region id

Centers to region

### goto_state

- Arguments: state id

Centers to state

### grow_intel_network

Grow the intel network in the specified tag

### guibounds

- Aliases: gui

Toggles GUI bounds debug

### hdr

- Not available in release build

Toggles hdr

### hdr_debug

- Not available in release build

Toggles hdr debugging

### help

- Arguments: command name

Print out all console commands or a specific command description.

### helphelp

Double Rainbow help.

### helplog

Print out all console commands to game.log file.

### highlight_encirclements

Toggle highlighting of detected encirclements

### history_logger

Toggle history logger

### hsv

- Not available in release build

Converts RGB to HSV

### human_ai

Toggles AI for Human countries

### imgui

Controls ImGui UIs. See the sub commands.

### instant_prepare

Instantly prepares naval invasions

### instant_wargoal

Generation of wargoals are instant

### instantconstruction

- Aliases: ic

Toggles instant construction cheat.

### instantevents

Ignores event mth s

### instantshiprefit

- Aliases: isr

Toggles instant ship refitting cheat.

### instanttraining

- Aliases: it

Toggles instant army training cheat.

### ironman

- Not available in release build

Applies Ironman status to current game.

### launch_nuke

- Aliases: ln

- Arguments: [Nuke Type], <Province ID>, ...

Launch nuke to any specified province(s) without checking any conditions.

### list_flags

- Arguments: <scope>

Lists all flags in a scope or for the selected country/state/unitleader

### list_hidden_focuses

- Aliases: list_hd

- Arguments: country tag

lists all of the hidden focuses from a country

### list_ideas

Dump all ideas to console (ministers or national spirits)

### list_leader_modifiers

Lists the leader and unit modifiers on the leader of each selected army

### list_modifiers

- Arguments: <scope>

Lists all modifiers in a scope or for the selected country/state/unitleader

### list_vars

- Arguments: <scope>

Lists all variables in a scope or for the selected country/state/unitleader

### loc_check

Check for missing localization

### loc_check_characters

Check characters for missing localization

### loc_check_decisions

Check decisions for missing localization

### loc_check_events

Check events for missing localization

### loc_check_focuses

Check national focuses for missing localization

### loc_check_modifiers

Check modifiers for missing localization

### loc_check_national_spirits

Check national spirits for missing localization

### lock_air_det

- Arguments: <CountryTag>, <Detection> (0.0-1.0) OPTIONAL

Locks Air Detection for a country, omit detection value to reset

### lock_air_eff

- Arguments: <CountryTag>, <Efficiency> (0.0-1.0) OPTIONAL

Locks Air Efficiency for a country, omit efficiency value to reset

### log_advisor_trait_errors

Logs all instances of unit leader advisors not having the corresponding unit leader traits.

### manpower

- Arguments: <Amount>

Adds manpower to player

### map_icon_reload_type

- Arguments: <NUM> or <help>

- Not available in release build

Specify a map icon type to reload

### mapmode

- Arguments: Mapmode type (int)

Change mapmode.

### mapnames

Toggle map names

### massconquer

- Aliases: massc

- Not available in release build

Mass conquer tool.

### mastery

- Arguments: mastery amount, [optional] track name

Give doctrine mastery, globally or to a specific track

### metrics

- Arguments: log_units|log_pools|player|air_mission|global|unit_assignments <days>|decision|log|file<=file_name>|tag=<country_tag>|add_tag=<country_tag>

- Not available in release build

Toggles collecting metrics

### morehumans

- Aliases: humans

- Arguments: num

Adds more humans

### morehumanswithcountries

- Arguments: num

Adds more humans and assigns them to the highest scoring countries available

### moveunit

- Arguments: <Unit ID>, <Province ID>

Moves a unit to a province

### navalcombatlog

- Not available in release build

logs naval combat

### night

- Not available in release build

Toggles night

### no_wargoal

No need to have a wargoal for declaring war

### nomapicons

Toggles map icons.

### nopausetext

Toggles the pausebanner for nicer screenshots.

### nudge

Go to the nudge tool

### nukes

- Aliases: nuke

- Arguments: <count>

add nukes

### observe

- Aliases: spectator

Switches to play no country at all, and no longer shows messages or pauses the game

### occupationpaint

- Aliases: op

- Arguments: tag<OPTIONAL>

Toggles occupation painting. If specifying a tag, that country will be occupied.

### oos

- Not available in release build

Out of Synch

### oos_dump

- Aliases: oosdump

- Not available in release build

Generates an oos dump on demand for local client.

### operation_debug

- Arguments: Operation ID, Target Tag

Allows to execute all operations.

### operation_start

- Arguments: Operation ID, Target Tag

Allows to execute all operations.

### operation_test_phase_selection

- Arguments: Operation ID, Target Tag

Test an operation phase.

### pathfind_cache

- Arguments: on / off

- Not available in release build

Enable / Disable the PathFind Cache

### pathfind_stats

- Not available in release build

Print PathFind Cache Stats

### pause_in_hours

Pauses the game after X hours have passed after command is called

### pause_on_trigger

Pauses the game when trigger activates

### pp

- Aliases: political_power

- Arguments: PP amount

Gives political power to player

### prep_for_war

- Arguments: <TAG>

Make AI country with specified TAG to prepare fight for another country

### prepareraids

- Arguments: <[Optional] the degree to which the raid should be prepared (0.0-1.0)>

- Not available in release build

Instantly complete preparation of all active raids, optionally to a specific progress level

### prevent_operative_detection

Prevent a country from detecting and harming foreign operatives

### prices

Price Info

### print_controllers

Prints countries controlled by human players.

### print_intel_network

Print intel network related information

### print_intel_values

Print the intel a country has over another

### print_operation_tokens

Runs a scripted effect on selected scope

### print_radar_intel

Print the intel value breakdown generated by radar

### profile

- Arguments: <on> <off> <print> <clear>

profile options

### province_ids

- Aliases: pid

Show province IDs on the map

### provtooltipdebug

- Aliases: tdebug

Toggles the debug info in province tooltip

### puppet

- Arguments: <Target Country Tag>

Puppets the specified tag

### railroads

Toggle rendering of railroads

### railwaygun

- Aliases: rg

- Not available in release build

create railway gun in supply capital

### railwaygun_damage

- Aliases: rg_damage

- Not available in release build

damage railway guns

### random_seed

reseeds random with specified seed or reseeds random

### randomlog

- Aliases: rlog

- Not available in release build

Toggles the random logs.

### rebuildfronts

- Arguments: <Country tag>

- Not available in release build

Rebuild fronts.

### rebuildlayers

Reload mapmodes.

### reduce_opinion

- Arguments: <Country tag>

Reduce opinion to/from tag

### release

- Aliases: rls

- Arguments: Tag of a country to be released

Released a given country

### reload_textures

- Aliases: rt, reload_texture

- Arguments: <optional file name filters...>

Reloads all textures, with an optional filter to reload only files that include the given text

### reloadfx

- Arguments: Arguments: map/mapname/postfx or *.fx filename

Reloads the shader

### reloadinterface

Reloads the entire interface

### reloadoob

- Arguments: <Target Country Tag>

Reloads OOBs

### reloadtechnologies

Reloads the technology database

### reloadweather

- Arguments: <randomseed>

Reload and regenerate weather

### remove_core

- Arguments: <Province ID>

Remove core

### remove_ideas

- Arguments: all|<idea1> <idea2> ...

Removes ideas (ministers or national spirits) with <ID> to the country. Use 'all' to remove them all

### research

- Arguments: <slot id> or
```

all

```pdx
Researches an technology from research slot or all.

### research_fast

Base cost of every technology is set to 1 RP

### research_on_icon_click

- Aliases: roic

Research a technology when clicking on technology tree icon

### resign

Resign from the game

### resistance

- Arguments: amount

increases decreases resistance in a state

### restart

- Not available in release build

Restart the game as the current country

### retire_country_leader

### run

Runs the specified file with list of commands

### savecheck

Makes a savegame (Test_01), loads the savegame, makes a new savegame (Test_02). Those savegames should look the same.

### savegame

- Aliases: save

Creates a save file.

### select

- Aliases: sel

- Arguments: <object id>, <object type id> (optional)

- Not available in release build

select object by id

### set_cosmetic_tag

- Arguments: <country tag>, <cosmetic tag>

Sets 'cosmetic tag' for a specified country

### set_country_flag

- Arguments: <flag name>

Sets country flag on specified TAG for a duration. Defaults to current country and value 1 with infinite duration.

### set_debug_unit_controller

- Aliases: dbg_unit_controller

- Not available in release build

Sets debug unit controller tag, other countries will not update units

### set_flag

- Arguments: <flag name>

Set a flag

### set_global_flag

- Arguments: <flag name>

Sets the specified global flag to a value. Defaults to 1

### set_mud

Sets mud for the selected province

### set_ruling_party

- Arguments: <ideology>

Sets ruling party for the country

### set_var

- Arguments: <var name>

Set a variable

### set_weather

- Arguments: <weather_type>

Sets the weather for the selected province (and corresponding region)

### setcontroller

- Arguments: country tag, province id

Sets province controller

### setowner

- Arguments: country tag, state id

Sets state owner

### show_all_medals

- Arguments: <bronze|silver|gold>

Show all medals as achieved in the grid without actually earning them.

### show_all_ribbons

Show all ribbons as achieved in the grid without actually earning them.

### show_enemy_ships

Toggle always showing of enemy ships

### show_focuses

shows all the hidden focuses

### show_medal

- Arguments: <medal_token>, <bronze|silver|gold>

Show the popup for earning a medal without actually earning it.

### show_ribbon

- Arguments: <ribbon_token>

Show the popup for earning a ribbon without actually earning it.

### show_ships

Toggle always showing of player ships

### show_xp_gain

- Aliases: xp_gain

Show XP gain information.

### simplified_transport

Toggle simplified naval transports

### sleep

- Aliases: wait

- Arguments: time in sec

- Not available in release build

Sleep

### sp_add_mastermind
```

Add a scientist with max skill in all specializations

```pdx
### sp_add_scientist

- Arguments: <Level> (optional), <Specialization> (optional)
```

Add a scientist. Is specified a specialization and level that will be applied to the scientist. If no specialization is specified the level will be applied to all.
ex:
sp_add_scientist 3 nuclear
sp_add_scientist 2
sp_add_scientist

```pdx
### sp_add_selected_scientist_level

- Arguments: <Level>, <Specialization> (optional)
```

Add level and if specified, specifically to a specialization for a scientist. If no specialization is specified, the level will be added for each specialization. Requires the facility view with an attached scientist to be open.
ex:
sp_add_scientist_level 3 nuclear
sp_add_scientist_level 2

```pdx
### sp_add_selected_scientist_trait

- Arguments: <Trait>
```

Add a trait to the scientist. Requires the facility view with an attached scientist to be open.
ex:
sp_add_scientist_trait my_trait_token

```pdx
### sp_available
```

Trigger available returns true for all Special Projects.
ex:
sp_available

```pdx
### sp_breakthrough

- Aliases: sp_br

- Arguments: <amount> optional <specialization>
```

Create breakthrough points.

```pdx
### sp_fast
```

All phases in Special Projects take now 1 day to complete.
For prototype phase, it's the iterations that will take 1 day. And it will require as many iterations as usual.
ex:
sp_fast

```pdx
### sp_instant
```

All started Special Projects finish on the daily tick. It skips the iterations of the Prototyping phase and their reward.
ex:
sp_instant

```pdx
### sp_prototype_reward

- Aliases: spr
```

Trigger a specified prototype reward during a project.

```pdx
### sp_remove_selected_scientist_trait
```

Remove a trait from the scientist. Requires the facility view with an attached scientist to be open.
ex:
sp_remove_selected_scientist_trait my_trait_token

```pdx
### sp_research_all

- Aliases: sp_ra
```

Research all special projects. If no scientist exist it will create one, otherwise it will pick an arbitrary one. Imagine there is a secret hidden facility
in a controlled province where the projects are researched.

```pdx
### sp_set_selected_scientist_level

- Arguments: <Level>, <Specialization> (optional)
```

Set level and if specified, specifically to a specialization for a scientist. If no specialization is specified, the level will be added for each specialization. Requires the facility view with an attached scientist to be open.
ex:
sp_set_scientist_level 3 nuclear
sp_set_scientist_level 2

```pdx
### sp_unlock_all
```

All Special Projects are always visible and available. Whether or not the triggers returns true, and whether the parents are completed.
ex:
sp_unlock_all

```pdx
### spawn

- Arguments: <SubUnit Type>, <Province ID>, <Amount>

- Not available in release build

Spawns a unit in a province

### spawn_3D_models

### spawnactor

- Arguments: <Actorname>, <Province ID>, <Animation> OPTIONAL

Spawns an actor with an optional animation

### srgb

- Not available in release build

Toggles sRGB

### supply_toggle_flow_penalties

- Not available in release build

Toggle the supply penalties due to bad supply flow

### tag

- Arguments: <Country tag>

Switch tag to another country

### tag_color

Test setting a country's color

### teleport

- Aliases: tp

- Arguments: <province_id>

Teleports selected armies or ships to the specified province

### test

- Not available in release build

This is a placeholder command. Use it for your debug code if you need to quickly test something locally. Or copy and paste it to create a new console command.

### test_log

Enable / Disable tests

### test_naval_move_danger

- Arguments: <from region id>, <to region id>

- Not available in release build

Tests if path between two regions is blocked for surface warships

### test_save_mode

Sets if save game for failed test should be for current or previous day

### testevent

- Arguments: <Event ID>, <Character ID>

Tests an event without triggering it

### testrtti

- Arguments: <test case>

Tests performance for RTTI

### testtool

- Not available in release build

Testing tool.

### theatersrebuild

- Aliases: trebuild

- Not available in release build

Rebuilds all theatres in the world. All orders will be cleaned.

### threat

- Aliases: tension

- Arguments: threat amount

Adds or show threat level of player

### time

What time is it?

### timer

Prints out debug timing info

### timer_dump

Dumps debug timing info

### timer_reset

Resets debug timing

### timer_restart

Restarts (resets and starts) debug timing

### timer_start

Starts debug timing

### timer_stop

Stops debug timing

### toggle_hidden_techs

- Aliases: tht
```

Toggle show/hide all hidden techs."

### toggle_offset_ai_daily_update

- Not available in release build

Whether a country's ai daily update should be spread over a day

### toggle_silhouette_portraits

- Not available in release build

Enables and disables silhouette portraits.

### track_unit_controller_weights

- Aliases: track_ucw

Will start tracking unit controller weights for current country, should be used together with debug_unit_controller_weights to view the data.

### traderoutes

Toggle visibility of trade routes

### trigger

- Aliases: t

- Arguments: <tag> scripted_trigger_name

Runs a scripted trigger on selected scope

### trigger_ability

- Arguments: <ability_name>

triggers an ability

### trigger_docs

- Aliases: effect_docs, scripting_docs, docs

Print docs for triggers, effects and variables

### unit_address

Get the address of the first selected unit, for debugging

### unit_stats

lists stats of selected units

### update_loc

- Arguments: localization tag

Updates the localization tag file

### updateequipments

Updates the equipment database

### updatesubunits

Updates the subunit database

### version

Show current game version

### war_relations

- Arguments: <tag>

Prints war relations info

### weather

Toggle weather simulation

### whitepeace

- Aliases: wp

- Arguments: <country tags>

White peace with the specified countries.

### window

- Aliases: wnd

- Arguments: Arguments: open/close, window gui name

Opens or closes the specified window

### xp

- Arguments: XP amount

Gives Army, navy and air experience to player

### All Tweakable Variables

Tweakable variables have a type which defines how they are used.

Boolean variables are toggled on and off just by entering their name in the
console. They can also be force enabled by entering the name of the variable
followed by a none zero number, or force disabled by using zero.

Examples:

```pdx
> Agency.AutoComplete
[ Agency.AutoComplete ] Enabled
> Agency.AutoComplete
[ Agency.AutoComplete ] Disabled
> Agency.AutoComplete
[ Agency.AutoComplete ] Enabled
> Agency.AutoComplete 1
[ Agency.AutoComplete ] Enabled
> Agency.AutoComplete 0
[ Agency.AutoComplete ] Disabled
```

Integer and Float variables are set to a value by entering the name of the
variable followed by the desired value. Only entering the name of the variable
will print its current value. Note that they can be clamped within a range by
code.

Examples:

```pdx
> Audio.Debug.LevelsSampleRate
[ Audio.Debug.LevelsSampleRate ] Value 20
> Audio.Debug.LevelsSampleRate 40
[ Audio.Debug.LevelsSampleRate ] Value 40
> Audio.Debug.LevelsSampleRate
[ Audio.Debug.LevelsSampleRate ] Value 40
```

### Agency.AutoComplete

- Type: Boolean

### Agency.InstantSlotUnlock

- Type: Boolean

### Agency.KeepExcessOperatives

- Type: Boolean

### Audio.Compressor

- Type: Boolean

- Not available in release build

### Audio.Debug

- Type: Boolean

- Not available in release build

### Audio.Debug.ExtendedRange

- Type: Boolean

- Not available in release build

### BattleSound.Debug

- Type: Boolean

- Not available in release build

### BattleSound.PlayBackground

- Type: Boolean

- Not available in release build

### BorderLOD.Threaded

- Type: Boolean

- Not available in release build

### CounterIntelligence.TestShieldColors

- Type: Boolean

### Debug.DeleteUnitEachTick

- Type: Boolean

- Not available in release build

### Debug.OldCombat

- Type: Boolean

### Decision.FastRemove

- Type: Boolean

### Decision.NoChecks

- Type: Boolean

### Draw.Borders

- Type: Boolean

- Not available in release build

### Draw.Objects

- Type: Boolean

- Not available in release build

### Draw.Postfx

- Type: Boolean

- Not available in release build

### Draw.Refractions

- Type: Boolean

- Not available in release build

### Draw.Rivers

- Type: Boolean

- Not available in release build

### Draw.ShadowBlur

- Type: Boolean

- Not available in release build

### Draw.Shadows

- Type: Boolean

- Not available in release build

### Draw.Terrain

- Type: Boolean

- Not available in release build

### Draw.Transparent

- Type: Boolean

- Not available in release build

### Draw.Tree

- Type: Boolean

- Not available in release build

### Draw.Water

- Type: Boolean

- Not available in release build

### Focus.AutoComplete

- Type: Boolean

### Focus.IgnorePrerequisites

- Type: Boolean

### Focus.NoChecks

- Type: Boolean

### IntelNetwork.Instant

- Type: Boolean

### Operation.Instant

- Type: Boolean

### PostEffectVolumes.Draw

- Type: Boolean

- Not available in release build

### PostEffectVolumes.Enabled

- Type: Boolean

- Not available in release build

### ShowBorderTypes

- Type: Boolean

- Not available in release build

### ShowTechBonus

- Type: Boolean

- Not available in release build

### Terrain.MipLevels

- Type: Boolean

- Not available in release build

### Tree.MipLevels

- Type: Boolean

- Not available in release build

### Update.Animations

- Type: Boolean

- Not available in release build

### Update.Particles

- Type: Boolean

- Not available in release build

### fa

- Type: Boolean

### resistance_system

- Type: Boolean

### supply_debug.show_debug_lines_rail

- Type: Boolean

- Not available in release build

### supply_debug.show_debug_lines_supply

- Type: Boolean

- Not available in release build

### supply_debug.show_debug_lines_train

- Type: Boolean

- Not available in release build

- Type: Boolean

- Not available in release build

---

## Dynamic Variables Documentation

> 源文件: dynamic_variables_documentation.md
Dynamic variables are read only variables that can be used in effects &
triggers that accept variables.

When they are used, the game will compute and return the value of the dynamic
variable.

### Table of Content

- global

- country

- state

- unit_leader

- military_industrial_organization

- special_project

### Dynamic variables for scope country

#### agency_upgrade_number

- description: Checks the number of upgrade done in the intelligence agency.
agency_upgrade_number > 4

- (Auto generated using the trigger with same name)

#### ai_attitude_allied_weight

- description: weight for an ai attitude attitude_alliedagainst country. Example: GER.ai_attitude_allied_weight@ENG

#### ai_attitude_friendly_weight

- description: weight for an ai attitude attitude_friendlyagainst country. Example: GER.ai_attitude_friendly_weight@ENG

#### ai_attitude_hostile_weight

- description: weight for an ai attitude attitude_hostileagainst country. Example: GER.ai_attitude_hostile_weight@ENG

#### ai_attitude_is_threatened

- description: returns 1 if ai is threatened

#### ai_attitude_neutral_weight

- description: weight for an ai attitude attitude_neutralagainst country. Example: GER.ai_attitude_neutral_weight@ENG

#### ai_attitude_outraged_weight

- description: weight for an ai attitude attitude_outragedagainst country. Example: GER.ai_attitude_outraged_weight@ENG

#### ai_attitude_protective_weight

- description: weight for an ai attitude attitude_protectiveagainst country. Example: GER.ai_attitude_protective_weight@ENG

#### ai_attitude_threatened_weight

- description: weight for an ai attitude attitude_threatenedagainst country. Example: GER.ai_attitude_threatened_weight@ENG

#### ai_attitude_wants_ally

- description: returns 1 if ai wants ally

#### ai_attitude_wants_antagonize

- description: returns 1 if ai wants antagonize

#### ai_attitude_wants_ignore

- description: returns 1 if ai wants ignore

#### ai_attitude_wants_protect

- description: returns 1 if ai wants protect

#### ai_attitude_wants_weaken

- description: returns 1 if ai wants weaken

#### ai_irrationality

- description: check the ai irrationality value

- (Auto generated using the trigger with same name)

#### ai_strategy_activate_crypto

- description: ai strategy value activate_crypto against country. Example: GER.ai_strategy_activate_crypto@ENG

#### ai_strategy_alliance

- description: ai strategy value alliance against country. Example: GER.ai_strategy_alliance@ENG

#### ai_strategy_antagonize

- description: ai strategy value antagonize against country. Example: GER.ai_strategy_antagonize@ENG

#### ai_strategy_befriend

- description: ai strategy value befriend against country. Example: GER.ai_strategy_befriend@ENG

#### ai_strategy_conquer

- description: ai strategy value conquer against country. Example: GER.ai_strategy_conquer@ENG

#### ai_strategy_consider_weak

- description: ai strategy value consider_weak against country. Example: GER.ai_strategy_consider_weak@ENG

#### ai_strategy_contain

- description: ai strategy value contain against country. Example: GER.ai_strategy_contain@ENG

#### ai_strategy_declare_war

- description: ai strategy value declare_war against country. Example: GER.ai_strategy_declare_war@ENG

#### ai_strategy_decrypt_target

- description: ai strategy value decrypt_target against country. Example: GER.ai_strategy_decrypt_target@ENG

#### ai_strategy_dont_defend_ally_borders

- description: ai strategy value dont_defend_ally_borders against country. Example: GER.ai_strategy_dont_defend_ally_borders@ENG

#### ai_strategy_force_defend_ally_borders

- description: ai strategy value force_defend_ally_borders against country. Example: GER.ai_strategy_force_defend_ally_borders@ENG

#### ai_strategy_ignore

- description: ai strategy value ignore against country. Example: GER.ai_strategy_ignore@ENG

#### ai_strategy_ignore_claim

- description: ai strategy value ignore_claim against country. Example: GER.ai_strategy_ignore_claim@ENG

#### ai_strategy_influence

- description: ai strategy value influence against country. Example: GER.ai_strategy_influence@ENG

#### ai_strategy_invade

- description: ai strategy value invade against country. Example: GER.ai_strategy_invade@ENG

#### ai_strategy_occupation_policy

- description: ai strategy value occupation_policy against country. Example: GER.ai_strategy_occupation_policy@ENG

#### ai_strategy_prepare_for_war

- description: ai strategy value prepare_for_war against country. Example: GER.ai_strategy_prepare_for_war@ENG

#### ai_strategy_protect

- description: ai strategy value protect against country. Example: GER.ai_strategy_protect@ENG

#### ai_strategy_send_volunteers_desire

- description: ai strategy value send_volunteers_desire against country. Example: GER.ai_strategy_send_volunteers_desire@ENG

#### ai_strategy_support

- description: ai strategy value support against country. Example: GER.ai_strategy_support@ENG

#### ai_wants_divisions

- description: Will compare towards the amount of divisions an ai wants to have.

- (Auto generated using the trigger with same name)

#### air_chief

- description: returns the currently hired air chief of the country

#### air_experience

- description: air experience of a country

#### air_intel

- description: air intel against a target country. example GER.air_intel@ENG

#### alliance_naval_strength_ratio

- description: Compares the estimated naval strength between the scope country, his allies and his enemies.

- (Auto generated using the trigger with same name)

#### alliance_strength_ratio

- description: Compares the estimated army strength between the scope country, his allies and his enemies.

- (Auto generated using the trigger with same name)

#### allies

- description: array of allies (faction members). prefer using faction_members instead

#### amount_manpower_in_deployment_queue

- description: Checks for amount manpower currently in deploymentview. amount_manpower_in_training > 10

- (Auto generated using the trigger with same name)

#### amount_research_slots

- description: check number of research current research slots
amount_research_slots > 2

- (Auto generated using the trigger with same name)

#### any_war_score

- description: compares the warscore of all wars in a country to see if any fullfills the comparison condition 0-100 - Example: any_war_score > 40

- (Auto generated using the trigger with same name)

#### army_chief

- description: returns the currently hired army chief of the country

#### army_experience

- description: army experience of a country

#### army_intel

- description: army intel against a target country. example GER.army_intel@ENG

#### army_leaders

- description: all army leaders of a country

#### autonomy_ratio

- description: autonomy of scope country. -1 if not a subject

#### capital

- description: capital state of the country

#### casualties

- description: Check the amount of casualties a country has suffered in all of it's wars

- (Auto generated using the trigger with same name)

#### casualties_k

- description: Check the amount of casualties in thousands a country has suffered in all of it's wars

- (Auto generated using the trigger with same name)

#### civilian_intel

- description: civilian intel against a target country. example GER.civilian_intel@ENG

#### command_power

- description: total command power of country

#### command_power_daily

- description: Checks if daily command power increase is more or less that specified value
command_power_daily > 1.5

- (Auto generated using the trigger with same name)

#### compare_autonomy_progress_ratio

- description: check if autonomy progress ratio is higher than value, example:
compare_autonomy_progress_ratio > 0.5

- (Auto generated using the trigger with same name)

#### controlled_states

- description: array of controlled states

#### convoy_threat

- description: A trigger to check convoy threat for a country. Controlled by NAVAL_CONVOY_DANGER defines. Returns a value between 0 and 1. Example convoy_threat > 0.5

- (Auto generated using the trigger with same name)

#### convoys_destroyed

- description: total number of convoys destroyed by this country

#### core_compliance

- description: returns core compliance of target country

#### core_resistance

- description: returns core resistance of target country

#### core_states

- description: array of core states

#### country_leader

- description: returns the current country leader of the country

#### cryptology_defense_level

- description: cryptology defense level of a country

#### current_party_ideology_group

- description: returns the token for current party ideology group

#### days_decision_timeout

- description: timeout in days for a specific timed decision, decision type token is defined in target. example: days_decision_timeout@SOV_propaganda_knowledge

#### days_mission_timeout

- description: timeout in days for a specific timed mission, mission type token is defined in target. example: days_mission_timeout@GER_mefo_bills_mission

#### days_since_capitulated

-

description: Checks the number of days since the country last capitulated, even if it is no longer capitulated.
If it has not ever capitulated, the value is extremely large.
It is recommended to combine this with has_capitulated = yes when you specifically want to ignore non-active capitulations.
Examples:
HOL = { has_capitulated = yes days_since_capitulated > 60 } # The Netherlands has been capitulated for more than two months
FRA = { has_capitulated = yes days_since_capitulated < 21 } # France has capitulated sometime within the past three weeks
GER = { OR = { has_capitulated = no days_since_capitulated > 14 } } # Germany is not both actively and recently capitulated

-

(Auto generated using the trigger with same name)

#### days_until_next_election

- description: days until the next election. -1 if never

#### decryption_progress

-

description: checks decryption ratio against a country. Example:
decryption_progress = {
target = GER
value > 0.5
}
#or decryption_progress@GER as variable

-

(Auto generated using the trigger with same name)

#### decryption_speed

- description: total encryption strength of a country that is needed

#### deployed_airforce_manpower_k

- description: total deployed air manpower of country in thousands. Does not include exile manpower

#### deployed_army_manpower_k

- description: total deployed army manpower of country in thousands.

#### deployed_navy_manpower_k

- description: total deployed navy manpower of country in thousands.

#### deployed_total_manpower_k

- description: total deployed manpower of country in thousands.

#### encryption_strength

- description: total encryption strength of a country that is needed

#### enemies

- description: array of enemies at war with

#### enemies_naval_strength_ratio

- description: Compares the estimated navy strength between the scope country and all its enemies

- (Auto generated using the trigger with same name)

#### enemies_of_allies

- description: array of enemies of allies

#### enemies_strength_ratio

- description: Compares the estimated army strength between the scope country and all its enemies

- (Auto generated using the trigger with same name)

#### energy_ratio

- description: energy_ratio > 0.8 - Compare current energy fulfilment to the factories, with 1 being 100% and 0 being 0%

- (Auto generated using the trigger with same name)

#### exiles

- description: exile host of this country

#### faction_influence_rank

- description: ![MD]
Checks influence rank in the faction of the current country

#### Examples

```pdx
TAG = {
	faction_influence_rank < 5
}
```

- (Auto generated using the trigger with same name)

#### faction_influence_ratio

- description: ![MD]
Checks influence ratio of current country in the faction

#### Examples

```pdx
 TAG = {
	faction_influence_ratio > 0.1
}
```

- (Auto generated using the trigger with same name)

#### faction_influence_score

- description: ![MD]
Checks influence value of current country in the faction

#### Examples

```pdx
 TAG = {
	faction_influence_score > 100
}
```

- (Auto generated using the trigger with same name)

#### faction_leader

- description: faction leader of this country's faction

#### faction_manifest_fulfillment

- description: ![MD]
Checks manifest fulfillment value of current country's faction manifest

#### Examples

```pdx
TAG = {
	faction_manifest_fulfillment > VALUE
}
```

- (Auto generated using the trigger with same name)

#### faction_members

- description: array of faction members

#### faction_power_projection

- description: ![MD]
Checks power value of current country's faction projection

#### Examples

```pdx
TAG = {
	faction_power_projection > VALUE
}
```

- (Auto generated using the trigger with same name)

#### faction_resource_extracted

- description: total amount of specific resource extracted by the country's faction, resource type is defined in target faction_resource_extracted@steel

#### faction_resource_extracted_total

- description: total amount of resources extracted by the country's faction

#### foreign_manpower

- description: check the amount of foreign garrison manpower we have

- (Auto generated using the trigger with same name)

#### fuel_k

- description: total fuel of country in thousands

#### fuel_ratio

- description: Compares the fuel ratio to a variable.
Example: fuel_ratio > 0.5

- (Auto generated using the trigger with same name)

#### garrison_manpower_need

- description: check the amount of manpower needed by garrisons

- (Auto generated using the trigger with same name)

#### has_added_tension_amount

- description: Compare if the country has added above or below the specified ammount of tension

- (Auto generated using the trigger with same name)

#### has_bombing_war_support

- description: check value of bombing malus to war support 0-1: Example has_bombing_war_support < 0.1

- (Auto generated using the trigger with same name)

#### has_casualties_war_support

- description: check value of casualties malus to war support 0-1: Example has_casualties_war_support < 0.1

- (Auto generated using the trigger with same name)

#### has_collaboration

-

description: checks the collaboration in a target country with our currently scoped country. Example:
has_collaboration = {
target = GER
value > 0.5
}
#or has_collaboration@GER as variable

-

(Auto generated using the trigger with same name)

#### has_convoys_war_support

- description: check value of convoys sunk malus to war support 0-1: Example has_convoys_war_support < 0.1

- (Auto generated using the trigger with same name)

#### has_legitimacy

- description: Check scope country legitimacy 0-100: Example has_legitimacy < 60

- (Auto generated using the trigger with same name)

#### has_manpower

- description: check amount of manpower

- (Auto generated using the trigger with same name)

#### has_political_power

- description: check amount of political power

- (Auto generated using the trigger with same name)

#### has_stability

- description: check value of stability 0-1: Example has_stability < 0.6

- (Auto generated using the trigger with same name)

#### has_war_support

- description: check value of war_support 0-1: Example has_war_support < 0.6

- (Auto generated using the trigger with same name)

#### high_command

- description: returns an array with the currently hired high command of the country

#### highest_party_ideology

- description: ideology of the most popular party. Can exclude the ruling party by using @exclude_ruling_party. Example: highest_party_ideology OR highest_party_ideology@exclude_ruling_party

#### highest_party_popularity

- description: popularity size of the most popular party [0.00, 1.00]. Can exclude the ruling party by using @exclude_ruling_party. Example: highest_party_popularity OR highest_party_popularity@exclude_ruling_party

#### host

- description: exile host of this country

#### land_doctrine_level

- description: checks researched land doctrine level

- (Auto generated using the trigger with same name)

#### legitimacy

- description: legitimacy of scope country. -1 if not an exile

#### longest_war_length

- description: Check number of months the country has been at war

- (Auto generated using the trigger with same name)

#### manpower

- description: DEPRECATED, MAY OVERFLOW. total manpower of country

#### manpower_k

- description: total manpower of country in thousands

#### manpower_per_military_factory

- description: Number of available manpower per factory the country has. Excluding dockyards.
manpower_per_military_factory < 1000

- (Auto generated using the trigger with same name)

#### max_available_manpower

- description: DEPRECATED, MAY OVERFLOW. total available manpower of country

#### max_available_manpower_k

- description: total available manpower of country in thousands

#### max_fuel_k

- description: max fuel of country in thousands

#### max_manpower

- description: DEPRECATED, MAY OVERFLOW. maximum manpower of country

#### max_manpower_k

- description: maximum manpower of country in thousands

#### mine_threat

- description: A trigger to check how dangerous enemy mines are for a country. Controlled by NAVAL_MINE_DANGER defines. Returns a value between 0 and 1. Example mine_threat > 0.5

- (Auto generated using the trigger with same name)

#### modifier

- description: a modifier stored in country scope

#### navy_chief

- description: returns the currently hired navy chief of the country

#### navy_experience

- description: navy experience of a country

#### navy_intel

- description: navy intel against a target country. example GER.navy_intel@ENG

#### navy_leaders

- description: all navy leaders of a country

#### neighbors

- description: array of neighbors

#### neighbors_owned

- description: array of neighbors to owned states

#### network_national_coverage

-

description: checks network national coverage you have over a country. Example:
network_national_coverage = {
target = GER
value > 0.5
}

-

(Auto generated using the trigger with same name)

#### num_armies

- description: number of armies

#### num_armies_in_state

- description: number of armies in state, state is in target. example num_armies_in_state@123

#### num_armies_with_type

- description: number of armies with dominant type, dominant type is defined in target. example: num_armies_with_type@light_armor

#### num_battalions

- description: number of battalions

#### num_battalions_with_type

- description: number of battalions with sub unit type, sub unit type is defined in target. example: num_battalions_with_type@light_armor

#### num_controlled_states

- description: number of controlled states

#### num_core_states

- description: number of core states

#### num_deployed_planes

- description: number of deployed planes

#### num_deployed_planes_with_type

- description: number of deployed planes with equipment type. example num_deployed_planes_with_type@fighter

#### num_divisions

- description: Will compare towards the amount of divisions a country has control over, if strength matters use has_army_size.

- (Auto generated using the trigger with same name)

#### num_equipment

- description: number of equipment in country. example num_equipment@infantry_equipment

#### num_equipment_in_armies

- description: number of equipment in armies of the country, equipment type token is defined in target. example num_equipment_in_armies@infantry_equipment

#### num_equipment_in_armies_k

- description: number of equipment in armies of the country in thousands, equipment type token is defined in target. example num_equipment_in_armies_k@infantry_equipment

#### num_faction_members

- description: Compares the number of members in the faction for the current country.
Example: num_faction_members > 10

- (Auto generated using the trigger with same name)

#### num_fake_intel_divisions

- description: Will compare towards the amount of fake intel divisions a country has control over. .

- (Auto generated using the trigger with same name)

#### num_free_operative_slots

#### num_nukes_being_dropped

- description: total number of nukes that are currently ready to be dropped

- (Auto generated using the trigger with same name)

#### num_nukes_left_to_drop

- description: number of nukes left to drop during this game tick (only useful in-between nuke drops, like in on_nuke_drop on-action, for example)

- (Auto generated using the trigger with same name)

#### num_occupied_states

- description: check the number of states occupied by nation

- (Auto generated using the trigger with same name)

#### num_of_available_civilian_factories

- description: check amount of available civilian factories

- (Auto generated using the trigger with same name)

#### num_of_available_military_factories

- description: check amount of available military factories

- (Auto generated using the trigger with same name)

#### num_of_available_naval_factories

- description: check amount of available naval factories

- (Auto generated using the trigger with same name)

#### num_of_civilian_factories

- description: check amount of civilian factories

- (Auto generated using the trigger with same name)

#### num_of_civilian_factories_available_for_projects

- description: check amount of civilian factories available for a new project to use

- (Auto generated using the trigger with same name)

#### num_of_civilian_factories_in_cores

- description: calculates the number of civilian factories on core states of current country scope, on those states that are under control of @Tag <Tag | ROOT | my_var> example num_of_civilian_factories_in_cores@GER

#### num_of_controlled_factories

- description: check the number of factories in controlled states excluding any gained or lost through trade, relations, modifiers etc.

- (Auto generated using the trigger with same name)

#### num_of_controlled_states

- description: check amount of controlled stats

- (Auto generated using the trigger with same name)

#### num_of_factories

- description: Check amount of available factories (excluding temporary sources like trade and lend-lease)
Example:
GER = { num_of_factories < 50 }

- (Auto generated using the trigger with same name)

#### num_of_military_factories

- description: check amount of military factories

- (Auto generated using the trigger with same name)

#### num_of_military_factories_in_cores

- description: calculates the number of civilian factories on core states of current country scope, on those states that are under control of @Tag <Tag | ROOT | my_var> example num_of_military_factories_in_cores@GER

#### num_of_naval_factories

- description: check amount of naval factories

- (Auto generated using the trigger with same name)

#### num_of_naval_factories_in_cores

- description: calculates the number of civilian factories on core states of current country scope, on those states that are under control of @Tag <Tag | ROOT | my_var> example num_of_naval_factories_in_cores@my_var

#### num_of_nukes

- description: check amount of nukes

- (Auto generated using the trigger with same name)

#### num_of_operatives

- description: Checks the number of operatives the country controls

- (Auto generated using the trigger with same name)

#### num_of_owned_factories

- description: check the number of factories in owned states excluding any gained or lost through trade, relations, modifiers etc.

- (Auto generated using the trigger with same name)

#### num_of_supply_nodes

- description: check amount of supply nodes

- (Auto generated using the trigger with same name)

#### num_operative_slots

- description: Checks the number of available operative slots a country has.
If this differs from the number of operative, this does not mean the country can recruit an operative, but that it will eventually be able to.

- (Auto generated using the trigger with same name)

#### num_orders_groups

- description: number of orders groups

#### num_owned_controlled_states

- description: number of owned and core states

#### num_owned_states

- description: number of owned states

#### num_researched_technologies

- description: Number of researched technologies

- (Auto generated using the trigger with same name)

#### num_ships

- description: number of ships

#### num_ships_with_type

- description: number of ships controlled in country, ship type is defined in target. example num_ships_with_type@carrier. can be a sub unit def type or one of carrier,capital,screen, submarine

#### num_subjects

- description: check the number of subjects of nation

- (Auto generated using the trigger with same name)

#### num_target_equipment_in_armies

- description: number of equipment required in armies of the country, equipment type token is defined in target. example num_target_equipment_in_armies@infantry_equipment

#### num_target_equipment_in_armies_k

- description: number of equipment required in armies of the country in thousands, equipment type token is defined in target. example num_target_equipment_in_armies_k@infantry_equipment

#### num_tech_sharing_groups

- description: checks how many groups a nation is a member of

- (Auto generated using the trigger with same name)

#### occupied_countries

- description: array of occupied countries

#### operatives

- description: all operatives of a country

#### opinion

- description: opinion of a country targeted on another one. example GER.opinion@ENG

#### original_research_slots

- description: check number of research slots at start of game

- (Auto generated using the trigger with same name)

#### original_tag

- description: returns the original tag of a country

#### overlord

- description: master of this subject

#### owned_controlled_states

- description: array owned and core states

#### owned_states

- description: array of owned states

#### party_popularity

- description: popularity of targeted party [0.00, 1.00]. example party_popularity@democratic. May also target ruling_party. This also supports country variables, so you can party_popularity@my_var_name for variables that store ideologies

#### party_popularity_100

- description: popularity of targeted party [0.00, 100.00]. example party_popularity_100@democratic. May also target ruling_party. This also supports country variables, so you can party_popularity_100@my_var_name for variables that store ideologies

#### pc_current_score

- description: Checks country's total peace conference score. Only usable if the country is on the winning side.
Example:
CZE = { pc_current_score > 400 }

- (Auto generated using the trigger with same name)

#### pc_total_score

- description: Checks country's total peace conference score. Only usable if the country is on the winning side.
Example:
CZE = { pc_total_score > 400 }

- (Auto generated using the trigger with same name)

#### political_advisor

- description: returns an array with the currently hired political advisors of the country

#### political_power

- description: total political power of country

#### political_power_daily

- description: Checks if daily political power increase is more or less that specified value
political_power_daily > 1.5

- (Auto generated using the trigger with same name)

#### political_power_growth

- description: Check the value of political power daily growth.Exacmple: political_power_growth > 0

- (Auto generated using the trigger with same name)

#### potential_and_current_enemies

- description: array of potential and actual enemies

#### power_balance_daily

- description: current total power balance daily change

#### power_balance_value

- description: current power balance value

#### power_balance_weekly

- description: current total power balance weekly change

#### researched_techs

- description: returns the array of researched technologies

#### resource

- description: number of surplus resources in country, resource type is defined in target resource@steel

#### resource_consumed

- description: number of resources consumed by country, resource type is defined in target resource_consumed@steel

#### resource_exported

- description: number of resources exported by country, resource type is defined in target resource_exported@steel

#### resource_imported

- description: number of resources imported by country, resource type is defined in target resource_imported@steel

#### resource_produced

- description: number of resources produced by country, resource type is defined in target. example resource_produced@steel

#### stability

- description: stability of a country

#### subjects

- description: array of subjects

#### surrender_progress

- description: check if a country is close to surrendering

- (Auto generated using the trigger with same name)

#### theorist

- description: returns the currently hired theorist of the country

#### total_constructed_air_base

- description: Total constructions of air_base

#### total_constructed_anti_air

- description: Total constructions of anti_air

#### total_constructed_civilian_factory

- description: Total constructions of civilian_factory

#### total_constructed_dockyard

- description: Total constructions of dockyard

#### total_constructed_fuel_silo

- description: Total constructions of fuel_silo

#### total_constructed_gun_emplacement

- description: Total constructions of gun_emplacement

#### total_constructed_infrastructure

- description: Total constructions of infrastructure

#### total_constructed_land_fort

- description: Total constructions of land_fort

#### total_constructed_military_factory

- description: Total constructions of military_factory

#### total_constructed_naval_fort

- description: Total constructions of naval_fort

#### total_constructed_naval_headquarter

- description: Total constructions of naval_headquarter

#### total_constructed_naval_supply_hub

- description: Total constructions of naval_supply_hub

#### total_constructed_nuclear_reactor

- description: Total constructions of nuclear_reactor

#### total_constructed_other

- description: Total constructions of other

#### total_constructed_port

- description: Total constructions of port

#### total_constructed_radar

- description: Total constructions of radar

#### total_constructed_refinery

- description: Total constructions of refinery

#### total_constructed_rocket_site

- description: Total constructions of rocket_site

#### total_constructed_supply_node

- description: Total constructions of supply_node

#### total_equipment_produced_

- description: Total produced equipment of type

#### total_equipment_produced_air_transport

- description: Total produced equipment of typeair_transport

#### total_equipment_produced_amphibious

- description: Total produced equipment of typeamphibious

#### total_equipment_produced_anti_air

- description: Total produced equipment of typeanti_air

#### total_equipment_produced_anti_tank

- description: Total produced equipment of typeanti_tank

#### total_equipment_produced_armor

- description: Total produced equipment of typearmor

#### total_equipment_produced_artillery

- description: Total produced equipment of typeartillery

#### total_equipment_produced_ballistic_missile

- description: Total produced equipment of typeballistic_missile

#### total_equipment_produced_capital_ship

- description: Total produced equipment of typecapital_ship

#### total_equipment_produced_carrier

- description: Total produced equipment of typecarrier

#### total_equipment_produced_cas

- description: Total produced equipment of typecas

#### total_equipment_produced_convoy

- description: Total produced equipment of typeconvoy

#### total_equipment_produced_emplacement_gun_ammo

- description: Total produced equipment of typeemplacement_gun_ammo

#### total_equipment_produced_fighter

- description: Total produced equipment of typefighter

#### total_equipment_produced_flame

- description: Total produced equipment of typeflame

#### total_equipment_produced_floating_harbor

- description: Total produced equipment of typefloating_harbor

#### total_equipment_produced_heavy_fighter

- description: Total produced equipment of typeheavy_fighter

#### total_equipment_produced_infantry

- description: Total produced equipment of typeinfantry

#### total_equipment_produced_interceptor

- description: Total produced equipment of typeinterceptor

#### total_equipment_produced_land_cruiser

- description: Total produced equipment of typeland_cruiser

#### total_equipment_produced_maritime_patrol_plane

- description: Total produced equipment of typemaritime_patrol_plane

#### total_equipment_produced_mechanized

- description: Total produced equipment of typemechanized

#### total_equipment_produced_missile

- description: Total produced equipment of typemissile

#### total_equipment_produced_missile_launcher

- description: Total produced equipment of typemissile_launcher

#### total_equipment_produced_motorized

- description: Total produced equipment of typemotorized

#### total_equipment_produced_naval_bomber

- description: Total produced equipment of typenaval_bomber

#### total_equipment_produced_nuclear_missile

- description: Total produced equipment of typenuclear_missile

#### total_equipment_produced_railway_gun

- description: Total produced equipment of typerailway_gun

#### total_equipment_produced_rocket

- description: Total produced equipment of typerocket

#### total_equipment_produced_sam_missile

- description: Total produced equipment of typesam_missile

#### total_equipment_produced_scout_plane

- description: Total produced equipment of typescout_plane

#### total_equipment_produced_screen_ship

- description: Total produced equipment of typescreen_ship

#### total_equipment_produced_strategic_bomber

- description: Total produced equipment of typestrategic_bomber

#### total_equipment_produced_submarine

- description: Total produced equipment of typesubmarine

#### total_equipment_produced_suicide

- description: Total produced equipment of typesuicide

#### total_equipment_produced_support

- description: Total produced equipment of typesupport

#### total_equipment_produced_support_ship

- description: Total produced equipment of typesupport_ship

#### total_equipment_produced_tactical_bomber

- description: Total produced equipment of typetactical_bomber

#### total_equipment_produced_train

- description: Total produced equipment of typetrain

### Dynamic variables for scope global

#### countries

- description: get array of all countries (including non existing

#### date

- description: get date value that can be comparable to other date values and localized using GetDateString/GetDateStringShortMonth/GetDateStringNoHour/GetDateStringNoHourLong scripted locs

#### difficulty

- description: check if the difficulty is above or below specified value 0-2 (difficulty enum). Example: difficulty > 0 (above easy)

- (Auto generated using the trigger with same name)

#### global_resource_extracted

- description: total amount of specific resource extracted by the world, resource type is defined in target global_resource_extracted@steel

#### global_resource_extracted_total

- description: total amount of resources extracted by the world

#### ideology_groups

- description: array of objects in ideology_groups database

#### majors

- description: get array of all majors (including non existing

#### num_days

- description: current total days

#### num_of_career_profile_points

- description: check amount of gained career points

- (Auto generated using the trigger with same name)

#### operations

- description: array of objects in operations database

#### pc_turn

- description: Checks turn number in PC.
Example:
pc_turn > 20

- (Auto generated using the trigger with same name)

#### power_balance_daily_change

- description: compares current total daily change of a power balance

Example:
power_balance_daily_change = {
id = power_balance_id
value > 0.5 # supported operators are: >, < and =
}

- (Auto generated using the trigger with same name)

#### power_balance_value

- description: compares current value of a power balance

Example:
power_balance_value = {
id = power_balance_id
value > 0.5 # supported operators are: >, < and =
}

- (Auto generated using the trigger with same name)

#### power_balance_weekly_change

- description: compares current total weekly change of a power balance

Example:
power_balance_weekly_change = {
id = power_balance_id
value > 0.5 # supported operators are: >, < and =
}

- (Auto generated using the trigger with same name)

#### province_controllers

- description: get array of all province controllers. Example: province_controllers^4135

#### states

- description: get array of all states

#### technology

- description: array of objects in technology database

#### threat

- description: check the global threat value (world tension). 0-1 value

- (Auto generated using the trigger with same name)

#### year

- description: current year

### Dynamic variables for scope military_industrial_organization

#### funds

- description: Funds of the military industrial organization

#### max_task_capacity

- description: Maximum task capacity of the military industrial organization.

#### modifier

- description: Value of the modifier stored in the military industrial organization.
ex: modifier@military_industrial_organization_research_bonus

#### number_of_currently_assigned_tasks

- description: Number of tasks the military industrial organization is currently assigned to

#### number_of_unlocked_traits

- description: Number of unlocked traits of the military industrial organization.

#### number_of_unused_trait_points

- description: Number of unused trait points of the military industrial organization

#### research_bonus

- description: Research bonus of the military industrial organization when assigned to a research slot

#### size

- description: Size of the military industrial organization

### Dynamic variables for scope special_project

#### facility_province_id

- description: The province that the project is researched in

#### facility_state

- description: State that the project is researched in

#### scientist

- description: The scientist that researches the project

### Dynamic variables for scope state

#### arms_factory_level

- description: military factory level in the state

#### building_level

- description: building level of a building with type, uses target as building type. example building_level@arms_factory

#### compliance

- description: Compares the current compliance level of a state to a value. Example: compliance > 50

- (Auto generated using the trigger with same name)

#### compliance_speed

- description: Compares the current compliance speed of a state to a value. Example: compliance_speed > 50

- (Auto generated using the trigger with same name)

#### controller

- description: controller of the state

#### core_countries

- description: countries that cores the state

#### damaged_building_level

- description: damaged building level of a building with type, uses target as building type. example damaged_building_level@arms_factory

#### days_since_last_strategic_bombing

-

description: Checks the days since last strategic bombing.
days_since_last_strategic_bombing < 10

-

(Auto generated using the trigger with same name)

#### distance_to

- description: distance to another state, uses target as another state. example: 123.distance_to@124

#### industrial_complex_level

- description: civilian factor level in the state

#### infrastructure_level

- description: infrastructure level in the state

#### modifier

- description: value of modifier stored in this state, uses target as modifier token, example: 123.modifier@local_manpower

#### non_damaged_building_level

- description: non damaged building level of a building with type, uses target as building type. example non_damaged_building_level@arms_factory

#### owner

- description: owner of the state

#### resistance

- description: Compares the current resistance level of a state to a value. Example: resistance > 50

- (Auto generated using the trigger with same name)

#### resistance_speed

- description: Compares the current resistance speed of a state to a value. Example: resistance_speed > 50

- (Auto generated using the trigger with same name)

#### resistance_target

- description: Compares the target resistance level of a state to a value. Example: resistance_target > 50

- (Auto generated using the trigger with same name)

#### resource

- description: resources produced in state. example resource@steel

#### state_and_terrain_strategic_value

- description: Checks for state strategic value

- (Auto generated using the trigger with same name)

#### state_population

- description: check the population in the state

- (Auto generated using the trigger with same name)

#### state_population_k

- description: check the population in the state in thousands (use to avoid variable overflows)

- (Auto generated using the trigger with same name)

#### state_strategic_value

- description: Checks for state strategic value

- (Auto generated using the trigger with same name)

### Dynamic variables for scope unit_leader

#### army_attack_level

- description: attack level of the leader

#### army_defense_level

- description: defense level of the leader

#### attack_level

- description: attack level of the leader

#### attack_skill_level

- description: Compares attack skill level of a unit leader.
Example: attack_skill_level > 5

- (Auto generated using the trigger with same name)

#### average_stats

- description: average stats of unit leader

#### avg_combat_status

- description: average progress of all combats

#### avg_defensive_combat_status

- description: average progress of defensive combats

#### avg_offensive_combat_status

- description: average progress of offensive combats

#### avg_unit_entrenchment_ratio

- description: average entrenchment ratio of all units

#### avg_unit_planning_ratio

- description: average planning ratio of all units

#### avg_units_acclimation

- description: average unit acclimatization for a specific climate, acclimatization type is defined in target. example avg_units_acclimation@cold_climate

#### coordination_level

- description: coordination level of the leader

#### defense_level

- description: defense level of the leader

#### defense_skill_level

- description: Compares defense skill level of a unit leader.
Example: defense_skill_level > 5

- (Auto generated using the trigger with same name)

#### has_orders_group

- description: 1 if leader has orders group, zero otherwise

#### intel_yield_factor_on_capture

- description: Rate at which intel is extracted from this operative by an enemy country.

#### leader_modifier

- description: value of a modifier stored in leader modifier, modifier token is defined in target. example leader_modifier@navy_max_range

#### logistics_level

- description: logistics level of the leader

#### logistics_skill_level

- description: Compares logistics skill level of a unit leader.
Example: logistics_skill_level > 5

- (Auto generated using the trigger with same name)

#### maneuvering_level

- description: maneuvering level of the leader

#### num_armored

- description: number of units with armored dominant type

#### num_artillery

- description: number of units with artillery dominant type

#### num_assigned_traits

- description: number of assigned traits the leader has

#### num_basic_traits

- description: number of basic traits a leader has

#### num_battalions

- description: number of battalions

#### num_battalions_with_type

- description: number of battalions with sub unit type, sub unit type is defined in target. example: num_battalions_with_type@light_armor

#### num_battle_plans

- description: number of battle plans of unit leader

#### num_cavalry

- description: number of units with cavalry dominant type

#### num_equipment

- description: number of equipment in army of a leader, equipment type token is defined in target. example num_equipment@infantry_equipment

#### num_infantry

- description: number of units with infantry dominant type

#### num_max_traits

- description: number of maximum assignable traits a leader can have

#### num_mechanized

- description: number of units with mechanized dominant type

#### num_motorized

- description: number of units with motorized dominant type

#### num_personality_traits

- description: number of personality traits a leader has

#### num_rocket

- description: number of units with rocket dominant type

#### num_ships

- description: number of ships controlled by leader

#### num_ships_with_type

- description: number of ships controlled by leader, ship type is defined in target. example num_ships_with_type@carrier

#### num_special

- description: number of units with special dominant type

#### num_status_traits

- description: number of status traits a leader has

#### num_target_equipment

- description: number of equipment required in army of a leader, equipment type token is defined in target. example num_target_equipment@infantry_equipment

#### num_terrain_traits

- description: number of terrain traits a leader has

#### num_traits

- description: number of traits a leader has

#### num_units

- description: number of units controlled by leader

#### num_units_crossing_river

- description: number of units currently passing through a river

#### num_units_defensive_combats

- description: number of units in defensive combats

#### num_units_defensive_combats_on

- description: number of units that are defensively fighting on a terrain, terrain type is defined as target. example: num_units_defensive_combats_on@plains

#### num_units_in_combat

- description: number of units current fighting

#### num_units_in_state

- description: number of units controlled by leader in state, state is in target. example num_units_in_state@123

#### num_units_offensive_combats

- description: number of units in offensive combats

#### num_units_offensive_combats_against

- description: number of units that are offensively fighting against a terrain, terrain type is defined as target. example: num_units_offensive_combats_against@plains

#### num_units_on_climate

- description: number of units that are on an acclimatization required location, acclimatization type is defined in target. example num_units_on_climate@hot_climate

#### num_units_with_type

- description: number of units with dominant type controlled by leader, dominant type is defined in target. example: num_units_with_type@light_armor

#### operation_country

- description: the country location the operative is assigned. 0 if it is not assigned to a country

#### operation_state

- description: the state location the operative is assigned. 0 if it is not assigned to a state

#### operation_type

- description: returns the operation token the operative is assigned

#### operative_captor

- description: returns the country tag that captured the operative

#### own_capture_chance_factor

- description: The chance this operative has to be captured, taking into account the country it is operating for and the country it is operating against.

#### own_forced_into_hiding_time_factor

- description: The time factor applied to the status "forced into hiding

```pdx
. Takes into account the country it is operating for and the country it is operating against.

#### own_harmed_time_factor

- description: The time factor applied to the status
```

harmed". Takes int accountthe country it is operating for and the country it is operating against.

#### planning_level

- description: planning level of the leader

#### planning_skill_level

- description: Compares planning skill level of a unit leader.
Example: planning_skill_level > 5

- (Auto generated using the trigger with same name)

#### skill

- description: compare leader skill levels

- (Auto generated using the trigger with same name)

#### skill_level

- description: skill level of the leader

#### sum_unit_terrain_modifier

- description: sum of terrain modifiers of each army's location, terrain type is defined in target. example: sum_unit_terrain_modifier@sickness_chance

#### unit_modifier

- description: value of a modifier stored in unit modifier, modifier token is defined in target. example unit_modifier@army_attack_factor

#### unit_ratio_ready_for_plan

- description: ratio of units that are ready for plan

---

## Effects Documentation

> 源文件: effects_documentation.md
### Table of Content

- CHARACTER

- COUNTRY

- INDUSTRIAL_ORG

- OPERATION

- PURCHASE_CONTRACT

- RAID_INSTANCE

- SPECIAL_PROJECT

- STATE

- STRATEGIC_REGION

- any

### Effects for scope CHARACTER

- add_advisor_role

- add_attack

- add_coordination

- add_corps_commander_role

- add_country_leader_role

- add_country_leader_trait

- add_defense

- add_dynamic_modifier

- add_field_marshal_role

- add_logistics

- add_maneuver

- add_max_trait

- add_nationality

- add_naval_commander_role

- add_planning

- add_random_trait

- add_scientist_level

- add_scientist_role

- add_scientist_trait

- add_scientist_xp

- add_skill_level

- add_timed_unit_leader_trait

- add_trait

- add_unit_leader_trait

- boost_planning

- capture_operative

- clr_character_flag

- clr_unit_leader_flag

- demote_leader

- force_operative_leader_into_hiding

- force_update_dynamic_modifier

- free_operative

- gain_xp

- harm_operative_leader

- injure_scientist_for_days

- kill_operative

- modify_character_flag

- modify_unit_leader_flag

- operative_leader_event

- print_variables

- promote_character

- promote_leader

- release_from_captivity

- remove_advisor_role

- remove_country_leader_role

- remove_country_leader_trait

- remove_dynamic_modifier

- remove_exile_tag

- remove_scientist_role

- remove_trait

- remove_unit_leader

- remove_unit_leader_role

- remove_unit_leader_trait

- replace_unit_leader_trait

- retire

- set_can_be_fired_in_advisor_role

- set_character_flag

- set_character_name

- set_leader_description

- set_leader_name

- set_leader_portrait

- set_nationality

- set_portraits

- set_unit_leader_flag

- supply_units

- swap_country_leader_traits

- turn_operative

- unit_leader_event

### Effects for scope COUNTRY

- activate_advisor

- activate_decision

- activate_mission

- activate_mission_tooltip

- activate_shine_on_focus

- activate_targeted_decision

- add_ace

- add_advisor_role

- add_ai_strategy

- add_autonomy_ratio

- add_autonomy_score

- add_breakthrough_points

- add_breakthrough_progress

- add_cic

- add_civil_war_target

- add_collaboration

- add_command_power

- add_contested_owner

- add_corps_commander_role

- add_country_leader_role

- add_country_leader_trait

- add_daily_mastery

- add_days_mission_timeout

- add_days_remove

- add_decryption

- add_design_template_bonus

- add_doctrine_cost_reduction

- add_dynamic_modifier

- add_equipment_bonus

- add_equipment_production

- add_equipment_subsidy

- add_equipment_to_stockpile

- add_faction_goal

- add_faction_goal_slot

- add_faction_influence_ratio

- add_faction_influence_score

- add_faction_initiative

- add_faction_power_projection

- add_field_marshal_role

- add_fuel

- add_ideas

- add_intel

- add_legitimacy

- add_manpower

- add_mastery

- add_mastery_bonus

- add_mines

- add_mio_policy_cooldown

- add_mio_policy_cost

- add_named_threat

- add_naval_commander_role

- add_nuclear_bombs

- add_offsite_building

- add_operation_token

- add_opinion_modifier

- add_political_power

- add_popularity

- add_relation_modifier

- add_relation_rule_override

- add_research_slot

- add_resource

- add_scaled_political_power

- add_scientist_role

- add_stability

- add_state_claim

- add_state_core

- add_tech_bonus

- add_threat

- add_timed_idea

- add_to_faction

- add_to_tech_sharing_group

- add_to_war

- add_trait

- add_unit_bonus

- add_units_to_division_template

- add_war_support

- ai_message

- air_experience

- annex_country

- army_experience

- become_exiled_in

- break_embargo

- capture_operative

- career_profile_step_missiolini

- character_list_tooltip

- clear_division_template_cap

- clear_rule

- clr_country_flag

- complete_national_focus

- country_event

- country_lock_all_division_template

- create_colonial_division_template

- create_corps_commander

- create_country_leader

- create_equipment_variant

- create_faction

- create_faction_from_template

- create_field_marshal

- create_import

- create_intelligence_agency

- create_navy_leader

- create_operative_leader

- create_production_license

- create_ship

- create_wargoal

- damage_building

- deactivate_advisor

- deactivate_shine_on_focus

- declare_war_on

- delete_unit

- delete_unit_template_and_units

- delete_units

- destroy_ships

- diplomatic_relation

- dismantle_faction

- division_template

- drop_cosmetic_tag

- end_exile

- end_puppet

- every_allied_country

- every_army_leader

- every_character

- every_controlled_state

- every_core_state

- every_country_division

- every_country_with_original_tag

- every_enemy_country

- every_faction_member

- every_military_industrial_organization

- every_navy_leader

- every_neighbor_country

- every_occupied_country

- every_operative

- every_other_country

- every_owned_state

- every_subject_country

- every_unit_leader

- force_update_dynamic_modifier

- free_operative

- free_random_operative

- generate_character

- generate_scientist_character

- get_highest_scored_country

- get_highest_scored_country_temp

- get_sorted_scored_countries

- get_sorted_scored_countries_temp

- get_supply_vehicles

- get_supply_vehicles_temp

- give_guarantee

- give_market_access

- give_military_access

- give_resource_rights

- global_every_army_leader

- goto_province

- hold_election

- inherit_technology

- kill_country_leader

- kill_ideology_leader

- kill_operative

- launch_nuke

- leave_faction

- load_focus_tree

- load_oob

- mark_focus_tree_layout_dirty

- mark_technology_tree_layout_dirty

- modify_building_resources

- modify_country_flag

- modify_tech_sharing_bonus

- modify_timed_idea

- navy_experience

- news_event

- party_leader

- print_variables

- promote_character

- puppet

- random_allied_country

- random_army_leader

- random_character

- random_controlled_state

- random_core_state

- random_country_division

- random_enemy_country

- random_military_industrial_organization

- random_navy_leader

- random_neighbor_country

- random_occupied_country

- random_operative

- random_owned_controlled_state

- random_owned_state

- random_purchase_contract

- random_subject_country

- random_unit_leader

- recall_attache

- recall_volunteers_from

- recruit_character

- reduce_focus_completion_cost

- release

- release_autonomy

- release_captured_generals_from

- release_on_controlled

- release_puppet

- release_puppet_on_controlled

- remove_advisor_role

- remove_building

- remove_civil_war_target

- remove_contested_owner

- remove_country_leader_role

- remove_country_leader_trait

- remove_decision

- remove_decision_on_cooldown

- remove_dynamic_modifier

- remove_faction_goal

- remove_from_faction

- remove_from_tech_sharing_group

- remove_ideas

- remove_ideas_with_trait

- remove_mission

- remove_operation_token

- remove_opinion_modifier

- remove_power_balance

- remove_relation_modifier

- remove_relation_rule_override

- remove_resource_rights

- remove_scientist_role

- remove_state_claim

- remove_state_core

- remove_targeted_decision

- remove_trait

- remove_unit_leader

- remove_unit_leader_role

- remove_wargoal

- reserve_dynamic_country

- retire_character

- retire_country_leader

- retire_ideology_leader

- reverse_add_opinion_modifier

- scoped_play_song

- scoped_sound_effect

- select_tech_tree_icon_origin

- send_embargo

- send_equipment

- send_equipment_fraction

- set_air_oob

- set_autonomy

- set_can_be_fired_in_advisor_role

- set_capital

- set_character_name

- set_collaboration

- set_cosmetic_tag

- set_country_flag

- set_country_leader_description

- set_country_leader_ideology

- set_country_leader_name

- set_country_leader_portrait

- set_division_force_allow_recruiting

- set_division_template_cap

- set_division_template_lock

- set_equipment_fraction

- set_equipment_version_number

- set_faction_leader

- set_faction_manifest

- set_faction_member_upgrade_min

- set_faction_name

- set_faction_rule

- set_faction_spymaster

- set_faction_upgrade

- set_fuel

- set_fuel_ratio

- set_grand_doctrine

- set_keyed_oob

- set_legitimacy

- set_major

- set_mio_policy_cooldown

- set_mio_policy_cost

- set_nationality

- set_naval_oob

- set_occupation_law

- set_occupation_law_where_available

- set_oob

- set_party_name

- set_party_rule

- set_political_party

- set_political_power

- set_politics

- set_popularities

- set_portraits

- set_power_balance

- set_province_controller

- set_relation_rule

- set_research_slots

- set_rule

- set_stability

- set_state_controller

- set_state_owner

- set_sub_doctrine

- set_technology

- set_truce

- set_war_support

- show_ideas_tooltip

- show_mio_tooltip

- show_unit_leaders_tooltip

- start_civil_war

- start_peace_conference

- state_event

- steal_random_tech_bonus

- swap_ideas

- swap_ruler_traits

- teleport_railway_guns_to_deploy_province

- transfer_navy

- transfer_ship

- transfer_state

- transfer_units_fraction

- turn_operative

- uncomplete_national_focus

- unlock_decision_category_tooltip

- unlock_decision_tooltip

- unlock_military_industrial_organization_tooltip

- unlock_national_focus

- unlock_subunit

- unlock_tactic

- upgrade_intelligence_agency

- white_peace

### Effects for scope INDUSTRIAL_ORG

- add_mio_design_team_assign_cost

- add_mio_design_team_change_cost

- add_mio_funds

- add_mio_funds_gain_factor

- add_mio_industrial_manufacturer_assign_cost

- add_mio_research_bonus

- add_mio_size

- add_mio_size_up_requirement_factor

- add_mio_task_capacity

- clr_mio_flag

- complete_mio_trait

- modify_mio_flag

- set_mio_design_team_assign_cost

- set_mio_design_team_change_cost

- set_mio_flag

- set_mio_funds

- set_mio_funds_gain_factor

- set_mio_icon

- set_mio_industrial_manufacturer_assign_cost

- set_mio_name_key

- set_mio_research_bonus

- set_mio_size_up_requirement_factor

- set_mio_task_capacity

- unlock_mio_trait_tooltip

### Effects for scope OPERATION

- every_operative

- execute_operation_coordinated_strike

- random_operative

### Effects for scope PURCHASE_CONTRACT

- cancel_purchase_contract

### Effects for scope RAID_INSTANCE

- add_raid_history_entry

- raid_add_unit_experience

- raid_damage_units

### Effects for scope SPECIAL_PROJECT

- add_dynamic_modifier

- add_project_progress_ratio

- clr_project_flag

- complete_prototype_reward_option

- force_update_dynamic_modifier

- modify_project_flag

- remove_dynamic_modifier

- set_project_flag

### Effects for scope STATE

- activate_targeted_decision

- add_building_construction

- add_claim_by

- add_compliance

- add_contested_owner

- add_core_of

- add_dynamic_modifier

- add_extra_state_shared_building_slots

- add_manpower

- add_province_modifier

- add_resistance

- add_resistance_target

- add_resource

- add_state_modifier

- cancel_resistance

- clr_state_flag

- construct_building_in_random_province

- damage_building

- every_neighbor_state

- every_state_division

- force_disable_resistance

- force_enable_resistance

- force_update_dynamic_modifier

- modify_state_flag

- print_variables

- raid_reduce_project_progress_ratio

- random_neighbor_state

- random_state_division

- remove_building

- remove_claim_by

- remove_contested_owner

- remove_core_of

- remove_dynamic_modifier

- remove_province_modifier

- remove_resistance_target

- remove_targeted_decision

- reset_state_name

- set_border_war

- set_building_level

- set_compliance

- set_demilitarized_zone

- set_faction_name

- set_garrison_strength

- set_occupation_law

- set_occupation_law_where_available

- set_resistance

- set_state_category

- set_state_controller_to

- set_state_flag

- set_state_name

- set_state_owner_to

- set_state_province_controller

- start_resistance

- state_event

- strategic_province_location

- strategic_state_location

- teleport_armies

- transfer_state_to

### Effects for scope STRATEGIC_REGION

- add_region_efficiency

### Effects for scope any

- add_power_balance_modifier

- add_power_balance_value

- add_state_resistance_compliance_modifier

- add_to_array

- add_to_temp_array

- add_to_temp_variable

- add_to_variable

- add_victory_points

- build_railway

- cancel_border_war

- capture_by

- change_tag_from

- clamp_temp_variable

- clamp_variable

- clear_array

- clear_global_event_target

- clear_global_event_targets

- clear_temp_array

- clear_variable

- clr_global_flag

- create_dynamic_country

- create_entity

- create_purchase_contract

- create_railway_gun

- create_unit

- custom_effect_tooltip

- custom_override_tooltip

- damage_units

- destroy_entity

- divide_temp_variable

- divide_variable

- effect_tooltip

- event_option_tooltip

- every_active_scientist

- every_collection_element

- every_country

- every_possible_country

- every_purchase_contract

- every_scientist

- every_state

- finalize_border_war

- find_highest_in_array

- find_lowest_in_array

- for_each_loop

- for_each_scope_loop

- for_loop_effect

- force_update_map_mode

- goto_state

- hidden_effect

- if

- log

- meta_effect

- modify_global_flag

- modulo_temp_variable

- modulo_variable

- multiply_temp_variable

- multiply_variable

- play_song

- random

- random_active_scientist

- random_country

- random_country_with_original_tag

- random_list

- random_other_country

- random_scientist

- random_scope_in_array

- random_state

- randomize_temp_variable

- randomize_variable

- randomize_weather

- remove_all_power_balance_modifiers

- remove_from_array

- remove_from_temp_array

- remove_power_balance_modifier

- remove_state_resistance_compliance_modifier

- reset_province_name

- resize_array

- resize_temp_array

- round_temp_variable

- round_variable

- save_event_target_as

- save_global_event_target_as

- set_border_war_data

- set_entity_animation

- set_entity_movement

- set_entity_position

- set_entity_rotation

- set_entity_scale

- set_faction_military_unlocked

- set_faction_research_unlocked

- set_global_flag

- set_power_balance_gfx

- set_province_name

- set_temp_variable

- set_temp_variable_to_random

- set_variable

- set_variable_to_random

- set_victory_points

- sound_effect

- start_border_war

- subtract_from_temp_variable

- subtract_from_variable

- unlock_mio_policy_tooltip

- while_loop_effect

### activate_advisor

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Place an advisor in their respective role slot

Example:
activate_advisor = GER_character_token_air_chief
```

### activate_decision

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Activates specified decision for scope country
```

### activate_mission

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Activates mission, ignoring its normal trigger conditions. Cannot activate a mission that is already active.
Example: activate_mission = some_mission_here
```

### activate_mission_tooltip

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
shows mission will activate and name. Activation needs to be handled manually, effect is just an easier way to display name of mission.
Example: unlock_mission_tooltip = some_mission_here
```

### activate_shine_on_focus

- Supported Scopes: COUNTRY

- Supported Targets: any

Activates the shine effect on the focus with the given id. Focuses that are completed cannot have an activated shine effect.

Note that tooltips are only shown in debug mode.

#### Example:

```pdx
activate_shine_on_focus = GER_prioritize_economic_growth
```

### activate_targeted_decision

- Supported Scopes: STATE, COUNTRY

- Supported Targets: none

```pdx
Activates targeted decisions or mission, ignoring its normal trigger conditions, cooldown and fire only once. Cannot activate if active in interface.
Example: activate_targeted_decision = { target = TAG/STATE decision = decision_id_here
```

### add_ace

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
adds an air ace
```

### add_advisor_role

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
add advisor role to character
May directly activate (aka hire) using activate = yes

Example:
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

### add_ai_strategy

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Adds strategy entry to country AI
```

### add_attack

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Adds attack skill to a character
Example: add_attack = 1
```

### add_autonomy_ratio

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Adds % freedom score to the autonomy.
Example:
add_autonomy_ratio={
value=0.005
localization="LOC_KEY"
}
```

### add_autonomy_score

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Adds exact freedom score to the autonomy.
Example:
add_autonomy_score={
value=50
localization="LOC_KEY"
}
```

### add_breakthrough_points

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Add breakthrough points to one specialization or all for a country scope.
	ex:
    add_breakthrough_points = {
	  specialization = <sp_specialization_id>
      value = 3
	}
    add_breakthrough_points = {
	  specialization = all
      value = -1
	}
```

### add_breakthrough_progress

- Supported Scopes: COUNTRY

- Supported Targets: none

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

### add_building_construction

- Supported Scopes: STATE

- Supported Targets: none

```pdx
Starts building construction for amount of levels in specified state or province
```

### add_cic

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Add founds to the CIC bank of the country in scope.
Value can be negative to substract funds.
If the new total funds is negative, it will be set to 0.
ex:
var:my_country_var = {
  add_cic = 200
  add_cic = -100
}
```

### add_civil_war_target

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Adds a country as a civil war target (added to both sides)

Example:
add_civil_war_target = TAG
```

### add_claim_by

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Add state claim by country.
```

### add_collaboration

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Adds the collaboration in a target country with our currently scoped country
GER = {
  add_collaboration = {
    target = POL
    value = 0.3
  }
}
```

### add_command_power

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
add command power to country
```

### add_compliance

- Supported Scopes: STATE

- Supported Targets: any

```pdx
add compliance to a state. Example: add_compliance = 30
```

### add_contested_owner

- Supported Scopes: STATE, COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Adds a contested owner to a state.
The effect can be used either from a country or a state scope and accepts the other as parameter.
The effect is localized with a localization environment containing `Country` and `State`.

#### Example

The following example has the same end result and localization.

```pdx
42 = {
	add_contested_owner = GER
}
GER = {
	add_contested_owner = 42
}
```

Standard scope accessors can also be used:

```pdx
#### Assuming current scope is a state and FROM is a country scope
add_contested_owner = FROM
```

### add_coordination

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Adds maneuver skill to a unit leader
Example: add_coordination = 1
```

### add_core_of

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Add state as core of country
```

### add_corps_commander_role

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
add corps commander role to character

Example:
add_corps_commander_role = {
	character = GER_Character_token # optional if inside character scope
	traits = {  }
	skill = 4
	attack_skill = 2
	defense_skill = 3
	planning_skill = 3
	logistics_skill = 5
	}
}
```

### add_country_leader_role

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
add country leader role to character

Example:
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

### add_country_leader_trait

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
Add country leader trait to the scoped character or scoped country's leader.
In scoped character, will need to give the ideology if the character has several country leader roles.
Example 1: SOV_joseph_stalin = { add_country_leader_trait = underage_monarch }
Example 2: HUN_miklos_horthy = { add_country_leader_trait = { ideology = oligarchism trait = anti_communist } }
Example 3: SOV = { add_country_leader_trait = underage_monarch }
```

### add_daily_mastery

- Supported Scopes: COUNTRY

- Supported Targets: none

Adds doctrine mastery daily for a certain duration.

You can use flexible filters to have this effect apply to all tracks that match the specified
folder, grand doctrine, subdoctrine or specific track. If a certain filter is not present, it will be counted as a pass.
For example, you can add mastery to all active tracks in all folders by not specifying any filters at all.

#### Examples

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

### add_days_mission_timeout

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
add days to 'mission_timeout' value of a mission
Example:
add_days_mission_timeout  = {
    mission = <some_mission>
    days = 30
}
```

### add_days_remove

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
adds/removes days to 'days_remove' value of a decision
Example:
add_days_remove  = {
    decision = <some_decision>
    days = 30
}
```

### add_decryption

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
add decryption against a target country. Example:
add_decryption = {
 target = GER
 # pick one amount = 1000 # a flat amount to be added
 ratio = 0.3 # a ratio of crypto defense of target to be added
```

### add_defense

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Adds defense skill to a unit leader
Example: add_defense = 1
```

### add_design_template_bonus

- Supported Scopes: COUNTRY

- Supported Targets: none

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

### add_divisional_commander_xp

- Supported Scopes:

- Supported Targets: none

```pdx
add divisional commander xp to unit: add_divisional_commander_xp = 10
```

### add_doctrine_cost_reduction

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
adds a limited use cost reduction for doctrines
```

### add_dynamic_modifier

- Supported Scopes: STATE, COUNTRY, CHARACTER, SPECIAL_PROJECT

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
adds a dynamic modifier to the containing scope (country / state / unit-leader / special-project).
Updates the cooldown if exists.
Optionaly you can give a scope that will restrict the dynamic modifier to it.
example :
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

### add_equipment_bonus

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
 Adds the specified equipment bonuses to the country. As description the given loc key or the name of given special project will be used. Same usage as in Ideas/National spirits.
Example:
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

### add_equipment_production

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Creates a new production line for the input equipment.
ex:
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
}
```

### add_equipment_subsidy

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Adds an equipment subsidy to the country in scope.
Example:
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

### add_equipment_to_stockpile

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Add or remove equipment from country stockpiles.
Example:
add_equipment_to_stockpile = {
	type = strat_bomber_equipment_2
	amount = 100 # May be a variable. Equipment will be removed if the value is negative.
	producer = USA # Optional. If not specified the effect will be applied to all creators.
}
```

### add_extra_state_shared_building_slots

- Supported Scopes: STATE

- Supported Targets: none

```pdx
add extra shared building slot to state
```

### add_faction_goal

- Supported Scopes: COUNTRY

- Supported Targets: none

Adds a goal to the current's country faction.

#### Examples

```pdx
TAG = {
	add_faction_goal = faction_goal_id
}
```

### add_faction_goal_slot

- Supported Scopes: COUNTRY

- Supported Targets: none

Adds extra goal slots to the faction for a specific category

#### Examples

```pdx
add_faction_goal_slot = {
	category = medium_term # options: short_term, medium_term, long_term
	value = 1
}
```

### add_faction_influence_ratio

- Supported Scopes: COUNTRY

- Supported Targets: none

Adds influence to the country based on the given ratio of the faction's total influence

#### Examples

```pdx
TAG = {
	add_faction_influence_ratio = 0.1
}
```

### add_faction_influence_score

- Supported Scopes: COUNTRY

- Supported Targets: none

Adds influence to the country in the faction

#### Examples

```pdx
TAG = {
	add_faction_influence_score = 100
}
```

### add_faction_initiative

- Supported Scopes: COUNTRY

- Supported Targets: none

Adds Faction Initiative points to the current country's faction.

#### Examples

```pdx
TAG = {
	add_faction_initiative = VALUE
}
```

### add_faction_power_projection

- Supported Scopes: COUNTRY

- Supported Targets: none

Adds power projection to the faction

#### Examples

```pdx
TAG = {
	add_faction_power_projection = 100
}
```

### add_field_marshal_role

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
add field marshall role to character

Example:
add_field_marshal_role = {
	character = GER_Character_token # optional if inside character scope
	traits = {  }
	skill = 4
	attack_skill = 2
	defense_skill = 3
	planning_skill = 3
	logistics_skill = 5
	}
}
```

### add_fuel

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
add fuel to the country
```

### add_history_entry

- Supported Scopes:

- Supported Targets: none

```pdx
add_history_entry = {
key = custom_localized_key
subject = "Custom String (not localized)"
allow = yes/no (allow medal award)
}
```

### add_ideas

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
add idea(s) to country
```

### add_intel

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Add the specified amount of intel over a specified country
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

### add_legitimacy

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
add_legitimacy = 10. Adds legitimacy to Scope country. Value has to be 0-100.
```

### add_logistics

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Adds logistics skill to a unit leader
Example: add_logistics = 1
```

### add_maneuver

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Adds maneuver skill to a unit leader
Example: add_maneuver = 1
```

### add_manpower

- Supported Scopes: STATE, COUNTRY

- Supported Targets: none

```pdx
Adds manpower to the country in scope or locally on a state if in state scope
```

### add_mastery

- Supported Scopes: COUNTRY

- Supported Targets: none

Adds doctrine mastery.

You can use flexible filters to have this effect apply to all tracks that match the specified
folder, grand doctrine, subdoctrine or specific track. If a certain filter is not present, it will be counted as a pass.
For example, you can add mastery to all active tracks in all folders by not specifying any filters at all.

#### Examples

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

### add_mastery_bonus

- Supported Scopes: COUNTRY

- Supported Targets: none

Get a bonus to doctrine mastery gain for a certain duration.

You can use flexible filters to have this effect apply to all tracks that match the specified
folder, grand doctrine, subdoctrine or specific track. If a certain filter is not present, it will be counted as a pass.
For example, you can add mastery to all active tracks in all folders by not specifying any filters at all.

#### Examples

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

### add_max_trait

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Adds a max assignable trait slot for a general
Example: add_max_trait = 1
```

### add_mines

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Add mines to a strategic region for scoped country.
 add_mines = { region = 42 amount = 100 }
```

### add_mio_design_team_assign_cost

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Add percentage to the daily PP cost to assign to research in the military industrial organization in scope.
This changes the base value. Modifiers will still apply over it.
Value can be negative to reduce assign cost but final value cannot be negative (capped at 0, no error raised)
ex:
mio:my_mio = {
  add_mio_design_team_assign_cost = 0.2 # increase by 20%
  add_mio_design_team_assign_cost = -0.1 # reduce by 10%
  add_mio_design_team_assign_cost = var:my_number_var
}
```

### add_mio_design_team_change_cost

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Add percentage to the XP cost to change MIO in equipment designer for the military industrial organization in scope.
This changes the base value. Modifiers will still apply over it.
Value can be negative to reduce assign cost but final value cannot be negative (capped at 0, no error raised).
!!! NOTE that the result is rounded down so that i.e. 5 + 10% is still 5 = 5.5 rounded down !!!
ex:
mio:my_mio = {
  add_mio_design_team_change_cost = 0.2 # increase by 20%
  add_mio_design_team_change_cost = -0.1 # reduce by 10%
  add_mio_design_team_change_cost = var:my_number_var
}
```

### add_mio_funds

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Add funds to the military industrial organization in scope.
Value can be negative to substract funds.
If the new total funds go over the Size Up limit, the MIO will gain size(s).
If the new total funds is negative, it will be capped at 0 without retracting size.
ex:
var:my_mio_var = {
  add_mio_funds = 200
  add_mio_funds = -100
}
```

### add_mio_funds_gain_factor

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Add to the factor applied when gaining funds in the military industrial organization in scope.
This changes the base value. Modifiers will still apply over it.
Value can be negative to reduce assign cost but final value cannot be negative (capped at 0, no error raised)
ex:
mio:my_mio = {
  add_mio_funds_gain_factor = 0.2
  add_mio_funds_gain_factor = -0.1
  add_mio_funds_gain_factor = var:my_number_var
}
```

### add_mio_industrial_manufacturer_assign_cost

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Add percentage to the daily PP cost to assign to production line in the military industrial organization in scope.
This changes the base value. Modifiers will still apply over it.
Value can be negative to reduce assign cost but final value cannot be negative (capped at 0, no error raised)
ex:
mio:my_mio = {
  add_mio_industrial_manufacturer_assign_cost = 0.2 # increase by 20%
  add_mio_industrial_manufacturer_assign_cost = -0.1 # reduce by 10%
  add_mio_industrial_manufacturer_assign_cost = var:my_number_var
}
```

### add_mio_policy_cooldown

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Add to the base cooldown (in days) after attaching a policy in the MIO policy, found in country in scope with input policy token.
This changes the base value. Modifiers will still apply over it.
Value can be negative to reduce cost, but final cooldown cannot be negative (capped at 0, no error raised)
ex:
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

### add_mio_policy_cost

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Add to the base cost (in PP) for attaching a policy in the MIO policy, found in country in scope with input policy token.
This changes the base value. Modifiers will still apply over it.
Value can be negative to reduce cost, but final cost cannot be negative (capped at 0, no error raised)
ex:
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

### add_mio_research_bonus

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Add to the research bonus in the military industrial organization in scope.
This changes the base value. Modifiers will still apply over it.
Value can be negative to reduce research bonus but final research bonus cannot be negative (capped at 0, no error raised)
ex:
mio:my_mio = {
  add_mio_research_bonus = 0.2
  add_mio_research_bonus = -0.1
  add_mio_research_bonus = var:my_number_var
}
```

### add_mio_size

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Add size levels to the military industrial organization in scope.
Input value cannot be negative.
The MIO will keep the same amount of funds it had before the effect.
ex:
var:my_mio_var = {
  add_mio_size = 2
  add_mio_size = var:my_number_var
}
```

### add_mio_size_up_requirement_factor

```pdx
Add to the factor applied to funds required to size up in the military industrial organization in scope.
This changes the base value. Modifiers will still apply over it.
Value can be negative to reduce assign cost but final value cannot be negative (capped at 0, no error raised)
ex:
mio:my_mio = {
  add_mio_size_up_requirement_factor = 0.2
  add_mio_size_up_requirement_factor = -0.1
  add_mio_size_up_requirement_factor = var:my_number_var
}
```

### add_mio_task_capacity

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Add to the maximum task capacity in the military industrial organization in scope.
This changes the base value. Modifiers will still apply over it.
Value can be negative to reduce capacity, but final capacity cannot be negative (capped at 0, no error raised)
If the capacity is reduced and the MIO becomes over-assigned, the current tasks will be allowed.
It's only later that the player will feel the new restrictions.
ex:
mio:my_mio = {
  add_mio_task_capacity = 1
  add_mio_task_capacity = -1
  add_mio_task_capacity = var:my_number_var
}
```

### add_named_threat

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Adds country threat
```

### add_nationality

- Supported Scopes: CHARACTER

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Add the specified nationalty to the scoped-in operative. Examples:
add_nationality = ROOT
add_nationality = FRA
```

### add_naval_commander_role

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
Add naval commander to character

Example:
add_naval_commander_role = {
	character = GER_Character_token # optional if inside character scope
	traits = { spotter }
	skill = 4
	attack_skill = 3
	defense_skill = 3
	maneuvering_skill = 3
	coordination_skill = 4
	}
}
```

### add_nuclear_bombs

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
add nukes to country
```

### add_offsite_building

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Add an offsite building to a country
```

### add_operation_token

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Adds a specific token against against another country
add_operation_token = {
	tag = GER
	token = some_token_id
}
```

### add_opinion_modifier

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Add opinion modifier(s) to target(s)
```

### add_planning

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Adds planning skill to a unit leader
Example: add_planning = 1
```

### add_political_power

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
add political power to country
```

### add_popularity

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
add popularity to an ideology in a country

Example:
add_popularity = {
	ideology = neutrality
	popularity = 0.05
}
```

### add_power_balance_modifier

- Supported Scopes: any

- Supported Targets: none

```pdx
adds static modifier to power balance

Example:
add_power_balance_modifier = {
	id = power_balance_id
	modifier = static_modifier_id # this must be defined in the static modifier database
}
```

### add_power_balance_value

- Supported Scopes: any

- Supported Targets: none

```pdx
adds current value of a power balance

Example:
add_power_balance_value = {
	id = power_balance_id
	value = 0.42 # this value is added to the current value of the power balance
	tooltip_side = side_id # optional - add this to tell the game to show the name of the specific side in the tooltip
}
```

### add_project_progress_ratio

- Supported Scopes: SPECIAL_PROJECT

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Add progress to the project's prototype phase.
The input value is a ratio of the total needed progress to complete the special project, i.e. a decimal number between -1 and 1.
ex:
sp:my_project = {
  add_project_progress_ratio = 0.1
  add_project_progress_ratio = var:my_var
}
```

### add_province_modifier

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Adds static modifiers to specified province.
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

### add_raid_history_entry

- Supported Scopes: RAID_INSTANCE

- Supported Targets: none

```pdx
Add history entry to a raid.
Example:
add_raid_history_entry = yes/no
```

### add_random_trait

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
add random trait from specified list to unit leader. add_random_trait = { old_guard brilliant_strategist inflexible_strategist }
```

### add_random_valid_trait_from_unit

- Supported Scopes:

- Supported Targets: none

```pdx
for use ONLY with root scope unit, target scope: character add_random_valid_trait_from_unit = FROM
```

### add_region_efficiency

- Supported Scopes: STRATEGIC_REGION

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
add efficiency factor to strategic region for from country
```

### add_relation_modifier

- Supported Scopes: COUNTRY

- Supported Targets: THIS

```pdx
Adds a static modifier between current scope and target
Example: add_relation_modifier = {
	target = TAG # target of the relation
	modifier = static_modifier_name_here #Name of the modifier added
	}
}
```

### add_relation_rule_override

- Supported Scopes: COUNTRY

- Supported Targets: THIS

```pdx
Adds an override rule to the country's relation to other countries. If there are multiple applicable overrides for a rule, then they are combined using AND logic for positive rules (e.g. can_access_market) and OR logic for negative rules (e.g. can_not_declare_war).
The description of the effect is based on the trigger or the target country.The description when using the rule override is based: on the target country; the trigger at the time of effect evaluation; or the provided usage_desc.
The following rules are currently supported: can_send_volunteer, can_access_market
Alternative 1:
add_relation_rule_override = {
 target = GER # [Required] Target country usage_desc = REASON_DESCRIPTION # [Optional] usage description can_not_declare_war = yes # [Required]
}
Alternative 2:
add_relation_rule_override = {
 trigger = is_democratic_country # [Required] Named trigger usage_desc = DEMOCRATIC_COUNTRY # [Optional] usage description can_not_declare_war = yes # [Required]
}
```

### add_research_slot

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Adds a research slot (negative values subtracts)
```

### add_resistance

- Supported Scopes: STATE

- Supported Targets: any

```pdx
add resistance to a state. Example: add_resistance = 30
```

### add_resistance_target

- Supported Scopes: STATE

- Supported Targets: any

```pdx
adds resistance target to the scoped state :
add_resistance_target = 10
add_resistance_target = {
  id = 123 #if set, id can be used for removing an added resistance target using remove_resistance_target effect  amount = 10 #original tag of new country
  occupied = GER #if set, the resistance target will only apply if the occupied country is GER
  occupier = ENG #if set, the resistance target will only apply if the occupier country is ENG
  days = 42 #if set the newly added resistance target will be only active for this many days
  tooltip = "BLABLA" #tooltip loc key to display in resistance target tooltips
}
```

### add_resource

- Supported Scopes: STATE, COUNTRY

- Supported Targets: none

```pdx
Adds/removes resource production to state

Example:
add_resource = {
  type = steel #resource type to add/destroy  amount = 5 #amount to add
  state = 42 #can be also read from scope
  days = 60 #a resource can be added/removed temporarily
  show_state_in_tooltip = no #Should we show in which state we add the resource(default = yes)?
}
```

### add_scaled_political_power

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
add political power to country scaled by the difference in IC between the receiver and another country
```

### add_scientist_level

- Supported Scopes: CHARACTER

- Supported Targets: none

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

### add_scientist_role

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
Add scientist role to a character. The character can come from the scope or from an input parameter.
The scientist role format is the same as in the character DB.
Except the visible trigger - a scientist role created via effect cannot have triggers.
Examples:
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

# From country scope
SOV = {
	add_scientist_role = {
		character = my_character / var:my_char_var / PREV # accepts variables and keywords
		scientist = { ... }
	}
}
```

### add_scientist_trait

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Add a trait to a scientist character in scope.
	ex: my_character = {
	  add_scientist_trait = my_trait_token
	}
```

### add_scientist_xp

- Supported Scopes: CHARACTER

- Supported Targets: none

Add experience to a special project specialization for a scientist character in scope.
The `experience` parameter is a scoped variable.

#### Example

```pdx
ex: my_character = {
	add_scientist_xp = {
		experience = 2 # accepts variables
		specialization = specialization_nuclear
	}
}
```

### add_skill_level

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Adds a skill level to a unit leader
Example: add_skill_level = 1
```

### add_stability

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Adds the stability to the country in scope. Example: add_stability = 5
```

### add_state_claim

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
add claim on state
```

### add_state_core

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
add core on state
```

### add_state_modifier

- Supported Scopes: STATE

- Supported Targets: none

```pdx
Adds a modifier to the state
Example: add_state_modifier = { modifier = { local_non_core_manpower = 0.2 } }
```

### add_state_resistance_compliance_modifier

- Supported Scopes: any

- Supported Targets: none

Adds either a resistance or compliance modifier to a state.
Can only use modifiers from the resistance_modifiers.txt/compliance_modifiers.txt that are marked as is_dynamic = yes

#### Example

```pdx
add_state_resistance_compliance_modifier  = {
       modifier = dynamic_modifier_name
	   state = 738
}
```

### add_tech_bonus

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
adds a limited use tech bonus
```

### add_threat

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Adds country threat
```

### add_timed_idea

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Add a time-limited idea to country in scope
ex:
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

### add_timed_unit_leader_trait

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
add a timed trait to unit leader
```

### add_to_array

- Supported Scopes: any

- Supported Targets: none

```pdx
Adds an element to an array
Example: add_to_array = {
	array = array_name
	value = 42 #optional, if not defined adds scope
	index = 3 #optional, default is end. otherwise elements are shifted
}
#shorter usage: add_to_array = { array_name = 42 }
```

### add_to_faction

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
adds specified country to faction
```

### add_to_tech_sharing_group

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Adds country to technology sharing group of specified name.
Example: add_to_tech_sharing_group = commonwealth_research
```

### add_to_temp_array

- Supported Scopes: any

- Supported Targets: none

```pdx
Adds an element to a temporary array
Example: add_to_temp_array = {
	array = array_name
	value = 42 #optional, if not defined adds scope
	index = 3 #optional, default is end. otherwise elements are shifted
}
#shorter usage: add_to_temp_array = { array_name = 42 }
```

### add_to_temp_variable

- Supported Scopes: any

- Supported Targets: none

Adds a value, a variable, or a math expression to a temp variable.

#### Examples

```pdx
add_to_temp_variable = { num_dogs = 42 }
add_to_temp_variable = {
	num_dogs = { value = num_cats  multiply = 2 }
}
```

### add_to_variable

- Supported Scopes: any

- Supported Targets: none

Adds a value, a variable, or a math expression to a variable.

#### Examples

```pdx
add_to_variable = { num_dogs = 42 }
add_to_variable = {
	num_dogs = { value = num_cats  multiply = 2 }
}
```

### add_to_war

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
adds country to the specified war:
ENG = {
	add_to_war = {
	  targeted_alliance = SOV # Country to which side we want to join
	  enemy = PER # Which country we want to declare war on
	  hostility_reason = asked_to_join # The reason for joining the war
	  single_target_only = yes # yes if we want to target only the given country and not all enemies of targeted_alliance
  }
}
```

### add_trait

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
add trait from specified list to character.
add_trait = {
	character = GER_character_token # optional if inside character scope
	trait = brilliant_strategist
	slot = political_advisor #Only required for updating advisor
	ideology = fascism_ideology #Only required for updating country leader
}
```

### add_unit_bonus

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Adds permanent subunit and subunit category bonuses for country.

Example:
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

### add_unit_leader_trait

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Add trait to unit leader.
Example: SOV_konstantin_rokossovsky = { add_unit_leader_trait = media_personality }
```

### add_unit_medal_to_latest_entry

- Supported Scopes:

- Supported Targets: none

```pdx
add_unit_medal_to_latest_entry = { unit_medals = key }
```

### add_units_to_division_template

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Add units to division template for a country. Example:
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

### add_victory_points

- Supported Scopes: any

- Supported Targets: any

```pdx
adds victory point to province
add_victory_points = {
  province = 42
  value = 5
}
```

### add_war_support

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Adds the war support to the country in scope. Example: add_war_support = 5
```

### ai_message

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
ai message... ?
```

### air_experience

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
add air experience for country
```

### annex_country

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

### army_experience

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
add army experience for country
```

### become_exiled_in

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Become exile in target nation. become_exiled_in = { target = TAG legitimacy = 0-100 (optional) }
```

### boost_planning

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Boost planning of units that are belongs to the army group/navy of this unit leader
```

### break_embargo

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
breaks an existing embargo from ROOT to the specified tag. Note this will only work if used on the sending country
```

### build_railway

- Supported Scopes: any

- Supported Targets: any

```pdx

```

### cancel_border_war

- Supported Scopes: any

- Supported Targets: none

```pdx
cancel border war between two states
```

### cancel_purchase_contract

- Supported Scopes: PURCHASE_CONTRACT

- Supported Targets: none

```pdx
Cancels the scoped purchase contract.
Example:
contract =  {cancel_purchase_contract = yes}
```

### cancel_resistance

- Supported Scopes: STATE

- Supported Targets: any

```pdx
cancels resistance activity for a core country.
use along with force_disable_resistance to disable resistance forever
Example : cancel_resistance = yes
```

### capture_by

- Supported Scopes: any

- Supported Targets: ROOT

Make the Unit Leader in scope be captured by the specified country (needs to be a general).
Optionally specify the province where the leader is held captive.

#### Example

```pdx
capture_by = GER

capture_by = FROM

capture_by = {
  country = GER
  province = 1234
}
```

### capture_operative

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: THIS, ROOT, PREV, FROM

```pdx
Capture an operative
Can be used from a scope and a target that is either a country or a unit leader.
Examples:
GER = {
    capture_operative = PREV  # where PREV is an operative (unit leader)
    # or    capture_operative = {
        operative = PREV
        ignore_death_chance = yes  # optional: whether the death chance on capture should be ignored
    }
}

capture_operative = { captured_by = GER } # where the scope is an unit leader
```

### career_profile_step_missiolini

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Step completed Mussolini missions by one for the career profile
```

### change_division_template

- Supported Scopes:

- Supported Targets: none

```pdx
change_division_template = "My Template Name"
```

### change_tag_from

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Changes player to other country
```

### character_list_tooltip

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Display in tooltip every character  (or "random_select_amount" of random characters if specified) that fulfills the "limit" trigger.
```

### clamp_temp_variable

- Supported Scopes: any

- Supported Targets: none

```pdx
Clamps a temp variable a variable bet ween two a values or another variables
Example: clamp_temp_variable = {
var = num_dogs
min = 0
max = num_cats
}
```

### clamp_variable

- Supported Scopes: any

- Supported Targets: none

```pdx
Clamps a variable between two values or variables.
Note that either min or max can be omitted.
The order in which the operations are applied is Max( Min( var, max ), min ).
An error will be logged if max < min as the result will be more often than not undesired (requires the game to run in debug mode).
Example: clamp_variable = {
    var = num_dogs
    min = 0
    max = num_cats
}
```

### clear_array

- Supported Scopes: any

- Supported Targets: none

```pdx
Clears the contents of array
Example: clear_array = array_name
```

### clear_division_template_cap

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Clears division cap for a division template
Example: clear_division_template_cap = { division_template = <name>  }
```

### clear_global_event_target

- Supported Scopes: any

- Supported Targets: none

```pdx
clear a global event target
```

### clear_global_event_targets

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
clear all global event targets
```

### clear_rule

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Cleares rule added by set_rule. In the example it will clear can_not_declare_war = yes set by set_rule :
clear_rule = {
 can_not_declare_war = yes
}
```

### clear_temp_array

- Supported Scopes: any

- Supported Targets: none

```pdx
Clears the contents of a temporary array
Example: clear_temp_array = array_name
```

### clear_variable

- Supported Scopes: any

- Supported Targets: none

```pdx
Clears a variable
Example: clear_variable = num_dogs
```

### clr_character_flag

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
clear character flag
```

### clr_country_flag

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
clear country flag
```

### clr_global_flag

- Supported Scopes: any

- Supported Targets: none

```pdx
clear global flag
```

### clr_mio_flag

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Clear the matching flag in the military industrial organization in scope.
ex:
var:my_mio_var = {
  clr_mio_flag = my_flag
}
```

### clr_project_flag

- Supported Scopes: SPECIAL_PROJECT

- Supported Targets: none

```pdx
clear project flag
```

### clr_state_flag

- Supported Scopes: STATE

- Supported Targets: none

```pdx
clear state flag
```

### clr_unit_leader_flag

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
clear unit leader flag
This effect is deprecated in favor of clr_character_flag.
```

### complete_mio_trait

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Complete a trait in the military industrial organization in scope.
This effect will not take into account the current state of the trait tree and will allow you to unlock a trait even if the one before is not unlocked.
Will also add 1 size to the MIO so that size and numbers of unlocked traits are always aligned.
ex:
var:my_mio_var = {
  complete_mio_trait = my_trait_token
  complete_mio_trait = {
	trait = my_trait_token
	show_modifiers = no # Optional, default = yes
  }
}
```

### complete_national_focus

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
completes a focus for a country
```

### complete_prototype_reward_option

- Supported Scopes: SPECIAL_PROJECT

- Supported Targets: none

```pdx
Complete a prototype reward option for the project in scope
The effect will respect the fire only once and allowed property of prototype rewards.
ex:
complete_prototype_reward_option =
{
	prototype_reward = my_reward
	prototyp_reward_option = my_option # Optional, if multiple choice use default one if not set
	show_modifiers = yes # Yes if the effects of the prototype reward should be shown (default no)
}
```

### complete_special_project

- Supported Scopes: COUNTRY

- Supported Targets: none

### construct_building_in_random_province

- Supported Scopes: STATE

- Supported Targets: none

```pdx
Set facility level in a random province of state and country scope.
	ex:
    GER = {
        65 = {
			construct_building_in_random_province = {
				land_facility = 1
			}
		}
	}
```

### country_event

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx

```

### country_lock_all_division_template

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Lock all the division template at the country level. Note that you need to unlock them in the same way Can also supply the reason it is locked with localization key(You can't use 'set_division_template_lock' individually, because the lock at the country level will not be removed)Ex:country_lock_all_division_template = yescountry_lock_all_division_template = {  is_locked = yes  desc = LOC_KEY}
```

### create_colonial_division_template

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Create a colonial division template for overlord/owner. Available parameters are subject and division_template, where the subject parameter is the country tag for an overlords subject. And the division_template is the regular effect to create a division template.
Example.
In country scope of overlord, E.g. ROOT = ENG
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
}
```

### create_corps_commander

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
create corps commander for country
```

### create_country_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
creates a leader and adds it to proper party in country
if a character with the same token, or the same name already exists, then just add the country leader role.

Example:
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

### create_dynamic_country

- Supported Scopes: any

- Supported Targets: any

```pdx
creates a dynamic country and runs child effects on it. example :
create_dynamic_country = {
  original_tag = ITA #original tag of new country
  copy_tag = ITA # if set, it will copy stuff from copy tag instead of original_tag
 #...effects to run on new country}
```

### create_entity

- Supported Scopes: any

- Supported Targets: any

```pdx
creates an entity on map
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

### create_equipment_variant

- Supported Scopes: COUNTRY

- Supported Targets: none

### create_faction

- Supported Scopes: COUNTRY

- Supported Targets: none

Create a faction This effect is deprecated, prefer create_faction_from_template instead.
It will use the FACTION_DEFAULT_EFFECT_TEMPLATE if the Deeper Factions DLC is enabled.

#### Examples

```pdx
TAG = { # Creator's tag
	create_faction = FACTION_NAME_LOC_ID
}
```

### create_faction_from_template

- Supported Scopes: COUNTRY

- Supported Targets: none

Create a faction from a template allows for optional customization of name, icon and color.

#### Examples

```pdx
TAG = { # Creator's tag
	create_faction_from_template = faction_template_id
}

with custom name, icon and color

Tag = { # Creator's tag

 create_faction_from_template = {
   template = faction_template_id
   name = FACTION_NAME_LOC_ID
   icon = GFX_faction_icon
   color = { 0.5 0.5 0.5 }
	}
}
```

### create_field_marshal

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
create field marshal for country
```

### create_import

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Creates trade between two countries
```

### create_intelligence_agency

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
create an Intelligence Agency for the country, if it is not already done. Example:
create_intelligence_agency = yes # creates with historical ones, if exists.
create_intelligence_agency = {
  name = "M.I.B."
  icon = "GFX_intelligence_agency_logo_ita"
}
```

### create_navy_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
create navy leader for country
```

### create_operative_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
create operative for country
create_operative_leader = {
	bypass_recruitment = no # whether the operative is directly added to the list of available operatives
	available_to_spy_master = yes # whether the operative can be recruited by the spy master. Only makes sense if bypass_recruitment is 'no'.
	portrait_tag_override = TAG # when selectiong the portrait for the operative, consider that tag instead of the country the operative will operate for gfx = GFX_portrait_alexander_rado # specify the GFX entry that the portrait will be based on, otherwise a random one will be generated.
	# Additionally supports the common token to other create_x_leader effects
 gender = male # or female. If not defined in script a random gender will be applied.}
```

### create_production_license

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Creates an equipment production license. If the selection criteria fails to match a variant no license will be created.
Example:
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

### create_purchase_contract

- Supported Scopes: any

- Supported Targets: none

```pdx
Creates a purchase contract between the countries.
Example:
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

### create_railway_gun

- Supported Scopes: any

- Supported Targets: none

```pdx
Create railway gun effect, just like in OOB, example:
create_railway_gun = {
	equipment = railway_gun_equipment_1
	name = "Created Railway Gun" #optional
	location = 12406 #optional, created in capital otherwise
}
```

### create_ship

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
create a ship from another country and assign it to the reserve fleet.
'creator' is optional. If not set, it will be the scoped country.
'name' is optional.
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

### create_unit

- Supported Scopes: any

- Supported Targets: none

```pdx
Create unit effect, just like in OOB, example:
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

### create_wargoal

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
creates wargoal for country in scope
```

### custom_effect_tooltip

- Supported Scopes: any

- Supported Targets: none

Append an extra tooltip to the effect. The tooltip is a bindable localization .

#### Examples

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

### custom_override_tooltip

- Supported Scopes: any

- Supported Targets: none

Executes the provided effects but with a custom tooltip surpressing all tooltips from all other effects inside this block.
The custom tooltip is a bindable localization .

#### Examples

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

### damage_building

- Supported Scopes: STATE, COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx

```

### damage_units

- Supported Scopes: any

- Supported Targets: any

```pdx
damages units for given conditions. no tooltip generated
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

### deactivate_advisor

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Dismiss an advisor from their currently occupied role slot

Example:
deactivate_advisor = GER_character_token_air_chief
```

### deactivate_shine_on_focus

- Supported Scopes: COUNTRY

- Supported Targets: any

Deactivate the shine effect on the focus with the given id. The current focus cannot have it's shine effect removed.

Note that tooltips are only shown in debug mode.

#### Example:

```pdx
deactivate_shine_on_focus = GER_prioritize_economic_growth
```

### declare_war_on

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
declares war on specified country
```

### delete_unit

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
delete units of a country. no tooltip is generated. example:

Example:
delete_unit = {
	division_template = template_name # can be filtered a specific template
	id = 42 # can be filtered to a given id in create unit effect
	state = 64 # can be filtered by a given state
	disband = yes # default is no. if set to yes the game will refund equipment/manpower
}
```

### delete_unit_template_and_units

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Delete a template and its units
Example: delete_unit_template_and_units = {
division_template = <name>
disband = no #if yes, will refund equipment/manpower. default is no
}
```

### delete_units

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
deletes units that uses a specific template :
delete_units = {
  division_template = "Template Name"
  disband = no # if yes, equipment will be returned to country equipment. default is no
}
```

### demote_leader

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Demotes field marshal to general
```

### destroy_entity

- Supported Scopes: any

- Supported Targets: any

```pdx
destroys an existing entity
destroy_entity = 123 #id
```

### destroy_ships

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Destroys ships of specified country and amount
Example:
ENG={
	destroy_ships = {
		type=light_cruiser
		count=all #or number
	}
}
```

### destroy_unit

- Supported Scopes:

- Supported Targets: none

```pdx
destroy currently scoped unit
```

### diplomatic_relation

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Set up a diplomatic relation between two nations. Example:
diplomatic_relation = {
	country = POR #target country
	relation = military_access #type of relation
	active = yes #yes to add relation, no to cancel existing one
}
```

### dismantle_faction

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
dismantle faction led by the current country
```

### divide_temp_variable

- Supported Scopes: any

- Supported Targets: none

Divides a temp variable by a value, another variable, or a math expression .
`if_zero` specifies the value to assign if the divisor is zero (default is zero).

#### Examples

```pdx
divide_temp_variable = { num_dogs = 2 }
divide_temp_variable = {
	var = num_dogs
	value = 2
	if_zero = 0
}
divide_temp_variable = {
	num_dogs = { value = num_cats  add = 1 }
}
```

### divide_variable

- Supported Scopes: any

- Supported Targets: none

Divides a variable by a value, another variable, or a math expression .

#### Examples

```pdx
divide_variable = { num_dogs = 2 }
divide_variable = {
	num_dogs = { value = num_cats  add = 1 }
}
```

### division_template

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
add a division template to country
```

### drop_cosmetic_tag

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Drops country cosmetic tag.
Example: INS = { drop_cosmetic_tag }
```

### effect_tooltip

- Supported Scopes: any

- Supported Targets: any

```pdx
Shows just tooltip of effects
```

### end_exile

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Ends the exile of of the current scope's country
```

### end_puppet

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Stops specefied country being a puppet of current country
```

### event_option_tooltip

- Supported Scopes: any

- Supported Targets: none

```pdx
Shows the tooltip text of an event option in other tooltips(root and from scopes are swapped).
Example:
event_option_tooltip = mtg_usa_civil_war_fascists.1.a
```

### every_active_scientist

- Supported Scopes: any

- Supported Targets: none

```pdx
Executes children effects on every active scientist (or \"random_select_amount\" of random character if specified) of the country in scope, that fulfills the \"limit\" trigger.
	tooltip=key can be added to override tooltip title.
	By default the effects are only displayed once, you may display them for each matching character with display_individual_scopes.
	ex: GER = {
	  every_active_scientist = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		include_invisible = yes # Optional - default = no
		display_individual_scopes = yes # Optional - default = no
		... character scope effects ...
	  }
	}
```

### every_allied_country

- Supported Scopes: COUNTRY

- Supported Targets: none

Executes children effects on every Allied Country different from the one in scope (or `random_select_amount` of random country if specified) that fulfills the `limit` trigger.
`tooltip` can be added to override tooltip title (supports bindable localization ).
By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.

#### Example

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

### every_army_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on every Army Leader (or \"random_select_amount\" of random leader if specified) of the country in scope, that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
ex: GER = {
  every_army_leader = {
	tooltip = my_loc_key # Optional
	random_select_amount = 3 # Optional
	include_invisible = yes # Optional - default = no
    ... character scope effects ...
  }
}
```

### every_character

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on every Character (or \"random_select_amount\" of random character if specified) of the country in scope, that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching character with display_individual_scopes.
ex: GER = {
  every_unit_leader = {
	tooltip = my_loc_key # Optional
	random_select_amount = 3 # Optional
	include_invisible = yes # Optional - default = no
    display_individual_scopes = yes # Optional - default = no
    ... character scope effects ...
  }
}
```

### every_collection_element

- Supported Scopes: any

- Supported Targets: none

Applies arbitrary effects to all elements of a collection. To learn more about collections,
see the documentation in "common/collections"

#### General example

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

#### Scoped example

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

### every_controlled_state

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on every State controlled by the country in scope (or \"random_select_amount\" of random state if specified) that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching state with display_individual_scopes.
ex:
SOV = {
	every_controlled_state = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... state scope effects ...
	}
}
```

### every_core_state

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on every core State of the country in scope (or \"random_select_amount\" of random state if specified) that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching state with display_individual_scopes.
ex:
SOV = {
	every_core_state = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... state scope effects ...
	}
}
```

### every_country

- Supported Scopes: any

- Supported Targets: none

```pdx
Executes children effects on every Country (or \"random_select_amount\" of random country if specified) that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.
ex:
every_country = {
	tooltip = my_loc_key # Optional
	random_select_amount = 3 # Optional
	display_individual_scopes = yes # Optional - default = no
	... country scope effects ...
}
```

### every_country_division

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on every Division of the country in scope (or \"random_select_amount\" of random divisions if specified) that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching division with display_individual_scopes.
ex:
SOV = {
	every_country_division = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... division scope effects ...
	}
}
```

### every_country_with_original_tag

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on a all countries with original tag (or \"random_select_amount\" of random country if specified) that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.
ex:
every_country_with_original_tag = {
	original_tag_to_check = ENG # the effect will only run on countries that has this original tag
	tooltip = my_loc_key # Optional
	random_select_amount = 3 # Optional
	display_individual_scopes = yes # Optional - default = no
	... country scope effects ...
}
```

### every_enemy_country

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on every enemy Country of the country in scope (or \"random_select_amount\" of random country if specified) that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.
ex:
SOV = {
	every_enemy_country = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... country scope effects ...
	}
}
```

### every_faction_member

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on every faction member of the country's faction in scope (if country does not have a faction it will only work on itself) (or \"random_select_amount\" of random country if specified) that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.
ex:
SOV = {
	every_faction_member = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... country scope effects ...
	}
}
```

### every_military_industrial_organization

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on every Military Industrial Organisation (or \"random_select_amount\" of random MIOs if specified) of the country in scope, that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching MIO with display_individual_scopes.
ex: GER = {
  every_military_industrial_organization = {
	tooltip = my_loc_key # Optional
	random_select_amount = 3 # Optional
	include_invisible = yes # Optional - default = no
	display_individual_scopes = yes # Optional - default = no
    ... MIO scope effects ...
  }
}
```

### every_navy_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on every Navy Leader (or \"random_select_amount\" of random leader if specified) of the country in scope, that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching unit leader with display_individual_scopes.
ex: GER = {
  every_navy_leader = {
	tooltip = my_loc_key # Optional
	random_select_amount = 3 # Optional
	include_invisible = yes # Optional - default = no
	display_individual_scopes = yes # Optional - default = no
    ... character scope effects ...
  }
}
```

### every_neighbor_country

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on every neighbor Country of the country in scope (or \"random_select_amount\" of random country if specified) that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.
ex:
SOV = {
	every_neighbor_country = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... country scope effects ...
	}
}
```

### every_neighbor_state

- Supported Scopes: STATE

- Supported Targets: none

```pdx
Executes children effects on every State neighboring the state in scope (or \"random_select_amount\" of random state if specified) that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching state with display_individual_scopes.
ex:
42 = {
	every_neighbor_state = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... state scope effects ...
	}
}
```

### every_occupied_country

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on every occupied Country by the country in scope (or \"random_select_amount\" of random country if specified) that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.
ex:
SOV = {
	every_occupied_country = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... country scope effects ...
	}
}
```

### every_operative

- Supported Scopes: COUNTRY, OPERATION

- Supported Targets: none

```pdx
Executes children effects on every operative (or \"random_select_amount\" of random operatives if specified) that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching operative with display_individual_scopes.
ex: GER = {
  every_operative = {
	tooltip = my_loc_key # Optional
	random_select_amount = 3 # Optional
    display_individual_scopes = yes # Optional - default = no
    ... character scope effects ...
  }
}
```

### every_other_country

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on every Country different from the one in scope (or \"random_select_amount\" of random country if specified) that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.
ex:
SOV = {
	every_other_country = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... country scope effects ...
	}
}
```

### every_owned_state

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on every State owned by the country in scope (or \"random_select_amount\" of random state if specified) that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching state with display_individual_scopes.
ex:
SOV = {
	every_owned_state = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... state scope effects ...
	}
}
```

### every_possible_country

- Supported Scopes: any

- Supported Targets: none

```pdx
Executes children effects on every Country (or \"random_select_amount\" of random country if specified) that fulfills the \"limit\" trigger.
Difference with every_country is that it includes countries not yet present on the map.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.
ex:
every_possible_country = {
	tooltip = my_loc_key # Optional
	random_select_amount = 3 # Optional
	display_individual_scopes = yes # Optional - default = no
	... country scope effects ...
}
```

### every_purchase_contract

- Supported Scopes: any

- Supported Targets: none

### every_scientist

- Supported Scopes: any

- Supported Targets: none

```pdx
Executes children effects on every scientist (or \"random_select_amount\" of random character if specified) of the country in scope, that fulfills the \"limit\" trigger.
	tooltip=key can be added to override tooltip title.
	By default the effects are only displayed once, you may display them for each matching character with display_individual_scopes.
	ex: GER = {
	  every_scientist = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		include_invisible = yes # Optional - default = no
		display_individual_scopes = yes # Optional - default = no
		... character scope effects ...
	  }
	}
```

### every_state

- Supported Scopes: any

- Supported Targets: none

```pdx
Executes children effects on every State (or \"random_select_amount\" of random state if specified) that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching state with display_individual_scopes.
ex:
every_state = {
	tooltip = my_loc_key # Optional
	random_select_amount = 3 # Optional
	display_individual_scopes = yes # Optional - default = no
	... state scope effects ...
}
```

### every_state_division

- Supported Scopes: STATE

- Supported Targets: CAPITAL

```pdx
Executes children effects on every Division currently in the state in scope (or \"random_select_amount\" of random divisions if specified) that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching division with display_individual_scopes.
ex:
SOV = {
	every_state_division = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... division scope effects ...
	}
}
```

### every_subject_country

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on every subject Country of the country in scope (or \"random_select_amount\" of random country if specified) that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching country with display_individual_scopes.
ex:
SOV = {
	every_subject_country = {
		tooltip = my_loc_key # Optional
		random_select_amount = 3 # Optional
		display_individual_scopes = yes # Optional - default = no
		... country scope effects ...
	}
}
```

### every_unit_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on every Unit Leader (or \"random_select_amount\" of random leader if specified) of the country in scope, that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching unit leader with display_individual_scopes.
ex: GER = {
  every_unit_leader = {
	tooltip = my_loc_key # Optional
	random_select_amount = 3 # Optional
	include_invisible = yes # Optional - default = no
	display_individual_scopes = yes # Optional - default = no
    ... character scope effects ...
  }
}
```

### execute_operation_coordinated_strike

- Supported Scopes: OPERATION

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Special effect for executing the Coordinated Strike Operation. amount determines how often the simulation is run
```

### finalize_border_war

- Supported Scopes: any

- Supported Targets: none

```pdx
finalizes border war between two states, wins or cancels it
```

### find_highest_in_array

- Supported Scopes: any

- Supported Targets: any

```pdx
Runs a loop on for each element of an array, finds the highest value and stores result in temp variables
Example: find_highest_in_array = {
	array = array_name
	value = value_name #optional (default 'v') highest value in array will be stored in this temp variable
	index = index_name #optional (default 'i') index of highest value in array will be stored in this temp variable
}
```

### find_lowest_in_array

- Supported Scopes: any

- Supported Targets: any

```pdx
Runs a loop on for each element of an array, finds the lowest value and stores result in temp variables
Example: find_lowest_in_array = {
	array = array_name
	value = value_name #optional (default 'v') lowest value in array will be stored in this temp variable
	index = index_name #optional (default 'i') index of lowest value in array will be stored in this temp variable
}
```

### for_each_loop

- Supported Scopes: any

- Supported Targets: any

```pdx
Runs a loop on for each element of an array
Example: for_each_loop = {
	array = array_name
	value = value_name #optional (default 'v') current value in array will be stored in this temp variable
	index = index_name #optional (default 'i') current index in array will be stored in this temp variable
	break = break_name #optional (default 'break') set this temp variable to non zero to break the loop
 #effect 1
 #effect 2 ...
}
```

### for_each_scope_loop

- Supported Scopes: any

- Supported Targets: any

```pdx
Runs a loop on for each element of an array and changes scope to current element in each iteration
Example: for_each_scope_loop = {
	array = array_name
	break = break_name #optional (default 'break') set this temp variable to non zero to break the loop
	tooltip = loc #if defined, the effect will output a tooltip for sub effects using this localization as title
 #effect 1
 #effect 2 ...
}
```

### for_loop_effect

- Supported Scopes: any

- Supported Targets: any

```pdx
Runs a same effects through a loop. example will run the effects for value_name = -3, 0, 3, 6, 9 and then terminate
Example: for_loop_effect = {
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

### force_disable_resistance

- Supported Scopes: STATE

- Supported Targets: any

```pdx
force disables resistance for scoped state.  :
force_disable_resistance = GER # same as occupier = GER
force_disable_resistance = {
  clear = no #if yes, will clear previously disabled resistance
  occupier = GER #if set, the resistance will be disabled when the occupier is GER
  occupied = ENG #if set, the resistance will be disabled if the occupier country is target
}
```

### force_enable_resistance

- Supported Scopes: STATE

- Supported Targets: any

```pdx
force enables resistance for scoped state. the resistance will be active even if other conditions doesn't satisfy (even if it is core or resistance check trigger is false)  :
force_enable_resistance = GER # same as occupier = GER
force_enable_resistance = {
  clear = no #if yes, will clear previously set resistance
  occupier = GER #if set, the resistance will be enabled when the occupier is GER
  occupied = ENG #if set, the resistance will be enabled if the occupier country is target
}
```

### force_operative_leader_into_hiding

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Force an operative into hiding, preventing him from performing mission. The specified values is subject to modifiers
force_operative_leader_into_hiding = 12
```

### force_update_dynamic_modifier

- Supported Scopes: STATE, COUNTRY, CHARACTER, SPECIAL_PROJECT

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
updates the modifiers in current scope (use if you don't want to wait for daily update to update them):
force_update_dynamic_modifier = yes
```

### force_update_map_mode

- Supported Scopes: any

- Supported Targets: any

```pdx
force rebuilds map mode. no tooltip generated.
force_update_map_mode = {
  limit = { always = yes } # limit to check against player
  mapmode = scripted_map_mode_name
```

### free_operative

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: THIS, ROOT, PREV, FROM

```pdx
Free an operative
Can be used from a scope and a target that is either a country or a unit leader.
GER = { free_operative = PREV } # where PREV is an operative (unit leader)
free_operative = { captured_by = GER } # where the scope is an unit leader
```

### free_random_operative

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Free a random captured operative of a certain tag by a certain tag
Can be used from a country scope of the operative in question.
`all` is optional, default value is no - if set to yes it will free all operatives captured by the target country
GER = { free_random_operative = { all = yes captured_by = ENG } }
```

### gain_xp

- Supported Scopes: CHARACTER

- Supported Targets: any

```pdx
Grant experience to the scoped in unit leader. Cannot be used to remove experience.
The unit leader is promoted to the next skill level if applicable.
Example:
gain_xp = 5
```

### generate_character

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Generates a character. Use in every_country in order to generates one copy of the character per country satisfying the limit conditions.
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

### generate_scientist_character

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Generate a new character with a scientist role and recruit it in the country in scope.
Examples:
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

### get_highest_scored_country

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
calculates the highest scored country that is defined in a country scorer and sets it to a temp variable. Example:
get_highest_scored_country = {
  scorer = scorer_id
  var = var_name # temp variable name that the result will be stored. default is highest_scored_country
}
```

### get_highest_scored_country_temp

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
calculates the highest scored country that is defined in a country scorer and sets it to a variable. Example:
get_highest_scored_country_temp = {
  scorer = scorer_id
  var = var_name # variable name that the result will be stored. default is highest_scored_country
}
```

### get_sorted_scored_countries

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
calculates & sorts all countries in a country scorer and stores them and their scores in arrays. Example:
get_sorted_scored_countries = {
  scorer = scorer_id # id that is used in country scorer  array = array_name # a name to store sorted countries as an array (default to sorted_country_list)
  scores = array_name # corresponding score array for countries stored in array (default to country_list_scores)
}
```

### get_sorted_scored_countries_temp

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
calculates & sorts all countries in a country scorer and stores them and their scores in temp arrays. Example:
get_sorted_scored_countries_temp = {
  scorer = scorer_id # id that is used in country scorer  array = array_name # a name to store sorted countries as a temp array (default to sorted_country_list)
  scores = array_name # corresponding score temp array for countries stored in array (default to country_list_scores)
}
```

### get_supply_vehicles

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
sets a variable to the number of supply vehicles in stockpile or that are needed. example
get_supply_vehicles = {
	var = num_vehicles #variable to set
	type = truck #can be truck or train
	need = yes #default no. If yes, gets the number of needed vehicles
}
```

### get_supply_vehicles_temp

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
sets a temp variable to the number of supply vehicles in stockpile or that are needed. example
get_supply_vehicles_temp = {
	var = num_vehicles #variable to set
	type = truck #can be truck or train
	need = yes #default no. If yes, gets the number of needed vehicles
}
```

### give_guarantee

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
guarantees specified country
```

### give_market_access

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Gives market access to the specified country.
Example:
FRA =  {
  give_market_access = BRA  # France and Brazil will now have market access to each other
}
```

### give_military_access

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
gives military access to the specified country
```

### give_resource_rights

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Gives rights to take resources from specified state.
	give_resource_rights = {
		receiver = <TAG> # accepts keyword or variable
		state = <id> # accepts keyword or variable
		resources = {<Resource Name>} # [optional] If provided, only gives rights to the prodived resources.
													If not provided gives rights to all resources in the states.
	}
```

### global_every_army_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on every Army Leader (or \"random_select_amount\" of random leader if specified) for EVERY COUNTRY, that fulfills the \"limit\" trigger.
Better to use every_army_leader if you know the country to search in.
tooltip=key can be added to override tooltip title.
By default the effects are only displayed once, you may display them for each matching unit leader with display_individual_scopes.
global_every_army_leader = {
	tooltip = my_loc_key # Optional
	random_select_amount = 3 # Optional
	include_invisible = yes # Optional - default = no
	display_individual_scopes = yes # Optional - default = no
	... character scope effects ...
}
```

### goto_province

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Goes to stated province.
```

### goto_state

- Supported Scopes: any

- Supported Targets: none

```pdx
Goes to stated state.
```

### harm_operative_leader

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Harm an operative. The specified value is subject to modifiers.
harm_operative_leader = 12
```

### hidden_effect

- Supported Scopes: any

- Supported Targets: none

```pdx
Effect not shown in tooltips
```

### hold_election

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Immediately holds an election in the target country
```

### if

- Supported Scopes: any

- Supported Targets: none

```pdx
a conditional effect
```

### inherit_technology

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Copies over technology state from target
```

### injure_scientist_for_days

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Injure a scientist for x amount of days to a scientist character in scope.
	ex: my_character = {
	  injure_scientist_for_days = 12
	}
```

### kill_country_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
kills a country leader and removes him completely, making the next in line the new party and country leader
```

### kill_ideology_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
removes a ideology leader as leader of his party, making the next in line the new party leader
```

### kill_operative

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: THIS, ROOT, PREV, FROM

```pdx
Kills an operative. This will temporarily lock the slot they occupy
Examples:
GER = {
    kill_operative = PREV  # where PREV is an operative (unit leader)
    # or
    kill_operative = {
        operative = PREV
    }
}

kill_operative = { killed_by = GER } # where the scope is an unit leader
```

### launch_nuke

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
launch nuke at a state. usage :
launch_nuke = {
   provinve = 42 #will nuke this province if specified
   state = 42 #use either province or state. if state is used it will prefer enemies first while picking a province to nuke. otherwise it will pick one of the neutrals
   controller = GER #if state and controller is specified, the effect will pick a province that is controlled by this tag
   use_nuke = yes #will consume nuke if specified
   nuke_type = nuclear_bomb # type of nuke to use (e.g. nuclear_bomb, thermonuclear_bomb etc.)
}
```

### leave_faction

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Country leaves the faction
```

### load_focus_tree

- Supported Scopes: COUNTRY

- Supported Targets: none

Sets what focus tree a country uses, retains finished shared focuses. Parameters:

- `keep_completed`: if set to yes (default no), then all completed focuses in the previous focus tree that exists in
the new focus tree will be kept as completed.

- `copy_completed_from` if is set to a valid country, then all completed focuses from that country will be marked as completed
in the new focus tree.

#### Examples

```pdx
load_focus_tree = {
tree = persian_focus_tree
copy_completed_from = PER
}
```

### load_oob

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Immediately loads an Order of Battle (OOB) file.

Example:
load_oob = "ENG_1936"
```

### log

- Supported Scopes: any

- Supported Targets: none

```pdx
Print message to game.log, console (if visible) and history logger (if running. you can use category|log to specify a category), Can be localized
```

### mark_focus_tree_layout_dirty

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Forces the refresh of the tree layout for the scoped country
mark_focus_tree_layout_dirty = yes
```

### mark_technology_tree_layout_dirty

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Forces the refresh of the hidden technologies for the scoped country
mark_technology_tree_layout_dirty = yes
```

### meta_effect

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
meta effects can be used for building effects from strings and running them. following example will give Germany 42 pp:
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

### modify_building_resources

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Modifies resource output of specific building for this country only
Example: modify_building_resources = {
	building = radar_station
	resource = oil
	amount = 2
}
```

### modify_character_flag

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
modify character flag. Only modifies if flag already exists.
Example: _modify_character_flag_ = { flag = <name> value = <number> }
```

### modify_country_flag

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
modify country flag. Only modifies if flag already exists.
Example: modify_country_flag = { flag = <name> value = <number> }
```

### modify_global_flag

- Supported Scopes: any

- Supported Targets: none

```pdx
modify global flag. Only modifies if flag already exists.
Example: modify_global_flag = { flag = <name> value = <number> }
```

### modify_mio_flag

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Modify the matching flag in the military industrial organization in scope. Happens only if the flag already exists.
ex:
var:my_mio_var = {
  modify_mio_flag = {
    flag = my_flag
    value = 5 (optional, default = 0. Will be added to the current value)
    days = 13 (optional, default = 0. if > 0, the flag will be deleted after this number of days)
  }
}
```

### modify_project_flag

- Supported Scopes: SPECIAL_PROJECT

- Supported Targets: none

```pdx
modify project flag. Only modifies if flag already exists.
Example: modify_facility_flag = { flag = <name> value = <number> }
```

### modify_state_flag

- Supported Scopes: STATE

- Supported Targets: none

```pdx
modify state flag. Only modifies if flag already exists.
Example: modify_state_flag = { flag = <name> value = <number> }
```

### modify_tech_sharing_bonus

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Modify country bonus for specified technology sharing group.
Example: modify_tech_sharing_bonus  = { id = commonwealth_research bonus = 0.2 }
```

### modify_timed_idea

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Modify amount of days of a timed idea for the country in scope
ex:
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

### modify_unit_leader_flag

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
modify unit leader flag. Only modifies if flag already exists.
Example: _modify_unit_leader_flag_ = { flag = <name> value = <number> }
This effect is deprecated in favor of modify_character_flag.
```

### modulo_temp_variable

- Supported Scopes: any

- Supported Targets: none

```pdx
modulos a temp variable with another. Example:
modulo_temp_variable = {
  var = variable_to_modulo
  value = divisior
}
```

### modulo_variable

- Supported Scopes: any

- Supported Targets: none

```pdx
modulos a variable with another. Example:
modulo_variable = {
  var = variable_to_modulo
  value = divisior
}
```

### multiply_temp_variable

- Supported Scopes: any

- Supported Targets: none

Multiplies a temp variable by a value, another variable, or a math expression .

#### Examples

```pdx
multiply_temp_variable = { num_dogs = 2 }
multiply_temp_variable = {
	num_dogs = { value = num_cats  add = 1 }
}
```

### multiply_variable

- Supported Scopes: any

- Supported Targets: none

Multiplies a variable by a value, another variable, or a math expression .

#### Examples

```pdx
multiply_variable = { num_dogs = 2 }
multiply_variable = {
	num_dogs = { value = num_cats  add = 1 }
}
```

### navy_experience

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
add naval experience for country
```

### news_event

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx

```

### operative_leader_event

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx

```

### party_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on random characters that fulfills the "limit" trigger.
Has to use has_ideology in limit to determine the party (with ideology group)
tooltip=key can be added to override tooltip title

party_leader = {
	limit = { has_ideology = communism }
	set_character_flag = whatever_flag
}
```

### play_song

- Supported Scopes: any

- Supported Targets: none

```pdx
Plays song from database
```

### print_variables

- Supported Scopes: STATE, COUNTRY, CHARACTER

- Supported Targets: none

```pdx
prints all variables in scope and temp variables to a file
Example: print_variables = {
file = log_file
text = header_text
append = yes
print_global = yes
var_list = { a b c } #optional
}
```

### promote_character

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
promotes character to the head of their political party.If this is the ruling party, the character becomes country leader.if the character has several country leader role (i.e. several ideologies), then it is mandatory to provide the ideology to promote.

Example in country scope or scripted effects:
promote_character = GER_erwin_rommel
promote_character = {
  character = GER_erwin_rommel
  ideology = nazism
}

Example in character scope:
promote_character = yes
promote_character = nazism
promote_character = {
  ideology = nazism
}
```

### promote_leader

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
promotes general to field marshal
```

### promote_officer_to_general

- Supported Scopes:

- Supported Targets: none

```pdx
Promote the officer of the division to a general.
Example:
promote_officer_to_general = yes # yes/no is ignored
```

### puppet

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Puppets specified country. By default, cancels the puppets existing war relations.
Example 1:
ENG = {
  puppet = ITA
}
Example 2:
ENG = {
  puppet = {
    target = ITA
    end_wars = yes  # Optional, default yes. Will not cancel non-civil wars if set to no.
    end_civil_wars = yes  # Optional, default yes. Will not cancel civil wars if set to no.
  }
}
```

### raid_add_unit_experience

- Supported Scopes: RAID_INSTANCE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Give experience to the units performing the raid (raid instance scope).

Will give experience to any type of unit assigned to the raid, e.g. divisions or air wings.
The value defines the progress towards the max level, e.g. 0.2 = gain 20% of the experience needed to reach max level.

Can use either an explicit value or a variable

ex.
raid_add_unit_experience = 0.2
```

### raid_damage_units

- Supported Scopes: RAID_INSTANCE

- Supported Targets: none

```pdx
Damage the units performing the raid in scope (the attackers inflict losses).

Damage is applied to ground units while damage to plane is defined as the amount of planes lost.
If 'ratio = yes', then all damage / losses are applied as a fraction of the current amount.
For units, damage can be defined through one value 'damage' or separately through 'org_damage' and 'str_damage'

ex:

# Apply 50% damage to units
raid_damage_units = {
	damage = 0.5
	ratio = yes
}

# Apply 10 strength loss and 20 organization loss to units
raid_damage_units = {
	org_damage = 20
	str_damage = 10
}

# Lose 40% of all planes
raid_damage_units = {
	plane_loss = 0.4
	ratio = yes
}

# Lose 5 planes
raid_damage_units = {
	plane_loss = 5
}
```

### raid_reduce_project_progress_ratio

```pdx
Reduce progress to the special project in state. Root scope is raid instance scope.
The input value is a ratio of the total needed progress to complete the special project, i.e. a decimal number between 0 and 1.
ex:
# Root scope is raid
state = {
  raid_reduce_project_progress_ratio = 0.1 # Reduces the project progress by 10%
}
```

### random

- Supported Scopes: any

- Supported Targets: none

```pdx
a random effect
```

### random_active_scientist

- Supported Scopes: any

- Supported Targets: none

```pdx
Executes children effects on random scientists that fulfills the "limit" trigger. tooltip=key can be added to override tooltip title
```

### random_allied_country

- Supported Scopes: COUNTRY

- Supported Targets: none

Executes children effects on a random Allied Country different from the one in scope that fulfills the `limit` trigger.
`tooltip` can be used to override tooltip title (supports bindable localization ).

#### Example

```pdx
ENG = {
	random_allied_country = {
		tooltip = my_loc_key # Optional bindable localization
		limit = my_limit_trigger # Optional
		... country scope effects ...
	}
}
```

### random_army_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on a random Army Leader of the country in scope, that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
ex: GER = {
  random_army_leader = {
	tooltip = my_loc_key # Optional
	include_invisible = yes # Optional - default = no
    ... character scope effects ...
  }
}
```

### random_character

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on random characters that fulfills the "limit" trigger. tooltip=key can be added to override tooltip title
```

### random_controlled_state

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on random controlled state that fulfills the "limit" trigger.
prioritize = { <stateID> <stateID> } to pick those states first if they fulfull the limit
```

### random_core_state

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on random core state that fulfills the "limit" trigger.
prioritize = { <stateID> <stateID> } to pick those states first if they fulfull the limit
```

### random_country

- Supported Scopes: any

- Supported Targets: none

```pdx
Executes children effects on random country that fulfills the "limit" trigger.
```

### random_country_division

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on a random division that fulfill the "limit" trigger. tooltip=key can be added to override tooltip title
```

### random_country_with_original_tag

- Supported Scopes: any

- Supported Targets: none

```pdx
Executes children effects on a random country with original tag. Example:
random_country_with_original_tag = {
  original_tag_to_check = ENG # the effect will only run on countries that has this original tag
  limit = { always = yes } # a limit can be defined to limit scopes
  # ... effects to execute
}
```

### random_enemy_country

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on random enemy country that fulfills the "limit" trigger.
```

### random_list

- Supported Scopes: any

- Supported Targets: none

```pdx
Picks a random effect from the list based on the weight associated.
The weight can be a variable valid in the current scope.
Example:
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

### random_military_industrial_organization

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on a random Military Industrial Organisation of the country in scope, that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
ex: GER = {
  random_military_industrial_organization = {
	tooltip = my_loc_key # Optional
	include_invisible = yes # Optional - default = no
    ... MIO scope effects ...
  }
}
```

### random_navy_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on a random Navy Leader of the country in scope, that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
ex: GER = {
  random_navy_leader = {
	tooltip = my_loc_key # Optional
	include_invisible = yes # Optional - default = no
    ... character scope effects ...
  }
}
```

### random_neighbor_country

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on random neighbor country that fulfills the "limit" trigger.
```

### random_neighbor_state

- Supported Scopes: STATE

- Supported Targets: none

```pdx
Executes children effects on random neighbor state that fulfills the "limit" trigger.
```

### random_occupied_country

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on random occupied country that fulfills the "limit" trigger.
```

### random_operative

- Supported Scopes: COUNTRY, OPERATION

- Supported Targets: none

```pdx
Executes children effects on a random operatives that fulfills the "limit" trigger.
```

### random_other_country

- Supported Scopes: any

- Supported Targets: none

```pdx
Executes children effects on random country that fulfills the "limit" trigger. Excludes current country
```

### random_owned_controlled_state

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on random owned and controlled state that fulfills the "limit" trigger.
prioritize = { <stateID> <stateID> } to pick those states first if they fulfull the limit
```

### random_owned_state

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on random owned state that fulfills the "limit" trigger.
prioritize = { <stateID> <stateID> } to pick those states first if they fulfull the limit
```

### random_purchase_contract

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on a random purchase contract of the country in scope, that fulfills the \"limit\" trigger.
tooltip = key need to be added to override the tooltip title.
ex: GER = {
  random_purchase_contract = {
	limit = { ... contract scope triggers ... }
	tooltip = my_loc_key # Optional
    ... Purchase Contract scope effects ...
  }
}
```

### random_scientist

- Supported Scopes: any

- Supported Targets: none

```pdx
Executes children effects on random scientists that fulfills the "limit" trigger. tooltip=key can be added to override tooltip title
```

### random_scope_in_array

- Supported Scopes: any

- Supported Targets: any

```pdx
Runs the effect for a random element in array
Example: random_scope_in_array = {
	array = array_name
	limit = { ... trigger ... } a trigger to limit scopes
	break = break_name #optional (default 'break') set this temp variable to non zero to break the loop
 #effect 1
 #effect 2 ...
}
```

### random_state

- Supported Scopes: any

- Supported Targets: none

```pdx
Executes children effects on a random state that fulfills the "limit" trigger.
State ids can be specified with the "prioritize" attribute and they will be
picked first if they fulfill the trigger.
```

### random_state_division

- Supported Scopes: STATE

- Supported Targets: CAPITAL

```pdx
Executes children effects on a random division that fulfill the "limit" trigger on a state. tooltip=key can be added to override tooltip title
```

### random_subject_country

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes child effects on random subject country that fulfills the limit.
```

### random_unit_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Executes children effects on a random Unit Leader of the country in scope, that fulfills the \"limit\" trigger.
tooltip=key can be added to override tooltip title.
ex: GER = {
  random_unit_leader = {
	tooltip = my_loc_key # Optional
	include_invisible = yes # Optional - default = no
    ... character scope effects ...
  }
}
```

### randomize_temp_variable

- Supported Scopes: any

- Supported Targets: none

```pdx
Randomize a temporary variable
randomize_temp_variable = num_dogs
# which is equivalient to
randomize_temp_variable = {
  var = num_dogs
  distribution = uniform
}
# which is equivalent to
randomize_temp_variable = {
  var = num_dogs
  distribution = uniform
  min = 0
  max = 1
}
# also allow for binomial distribution (with N=2)randomize_temp_variable = {
  var = num_dogs
  distribution = binomial
  min = 0               # optional
  max = 10              # required if min is specified
}
# also allow for the poisson distributionrandomize_temp_variable = {
  var = num_dogs
  distribution = poisson
  lambda = 10           # required
  min = 10              # optional
}
```

### randomize_variable

- Supported Scopes: any

- Supported Targets: none

```pdx
refer to randomize_temp_variable
```

### randomize_weather

- Supported Scopes: any

- Supported Targets: any

```pdx
Randomize weather effect
```

### recall_attache

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Scope country recalls attache from target country. Example: GER = { recall_attache = CHI } means Germany recalls attache from China.
```

### recall_volunteers_from

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
The scoped in country recall the volunteers sent to the target country.
Example:
# FRA recalls the volunteers it sent to SPR
FRA = { recall_volunteers_from = SPR }
```

### recruit_character

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Attach a character to a country. Must be in country scope.

Example:
GER = { recruit_character = GER_Character_token }
```

### reduce_focus_completion_cost

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Reduce the cost needed to complete a specific focus. The cost accepts [script constants](script_concept_documentation.md#script-constants). The focus can be a uniform list or a single token.

Example:
reduce_focus_completion_cost = {
  focus = focus_to_be_reduced
  cost = 15
}
```

### release

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
releases specified country as a puppet using your owned states
```

### release_autonomy

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
releases specified country with specified level of autonomy.
Example:
ENG = {
 release_autonomy = {
  target = RAJ
  autonomy_state = autonomy_puppet
  freedom_level = 0.5
  release_non_owned_controlled = yes # default no. if yes you will release states you only control as well  force_change_controller_for_non_ally_controlled = yes # default = no. if yes it will change the controller of the states you or your allies don't control (ie if an enemy occupying it, the ownership will change but not controller) }
}
```

### release_captured_generals_from

- Supported Scopes: COUNTRY

- Supported Targets: none

Makes the scoped country release all captured generals from the specified country kept in the specified province.
If no province is specified, all generals are released.

#### Example

```pdx
release_captured_generals_from = {
  target = GER
  province = <province> (optional)
}

release_captured_generals_from = FROM
```

### release_from_captivity

- Supported Scopes: CHARACTER

- Supported Targets: none

Releases the scoped army leader from captivity. Has no effect if the leader is not captured.

#### Example

```pdx
var:target_leader = { release_from_captivity = yes }
```

### release_on_controlled

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
releases specified country as a puppet using your owned or controlled states
```

### release_puppet

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
releases specified country as puppet using states you own
```

### release_puppet_on_controlled

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
releases specified country as puppet using states you own or control
```

### remove_advisor_role

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
remove advisor role to character

Example:
remove_advisor_role = {
	character = "GER_Character_Token" # optional if inside character scope
	slot = air_chief}
```

### remove_all_power_balance_modifiers

- Supported Scopes: any

- Supported Targets: none

```pdx
removes all static modifiers from power balance

Example:
remove_all_power_balance_modifiers = {
	id = power_balance_id
}
```

### remove_building

- Supported Scopes: STATE, COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Removes a building in a targeted state or province.
Example:

remove_building = {
	type = air_base
	level = 1 # how many levels to remove
	state = 32 # or a variable like var:target_state
}

The building can also be specified through tags.
Example:
remove_building = {
	tags = facility # can be a single tag or a { }-wrapped list of tags
	level = 1 # how many levels to remove
	province = 500 # or a variable like var:target_province
}

You can manually specify either a state or province as per the examples above. Both values and variables are supported.
The effect can also be called without specifying province or state if used within a state scope:

remove_building = {
	type = air_base
	level = 1 # how many levels to remove
}

In this case, the building type must be a state building.

Note that this effect will NOT recursively find province buildings from a state when no province has been specified.
```

### remove_civil_war_target

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Removes a country as a civil war target (removed from both sides)

Example:
remove_civil_war_target = TAG
```

### remove_claim_by

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Removes state claim by country.
```

### remove_contested_owner

- Supported Scopes: STATE, COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Removes a contested owner to a state.
The effect can be used either from a country or a state scope and accepts the other as parameter.
The effect is localized with a localization environment containing `Country` and `State`.

#### Example

The following example has the same end result and localization.

```pdx
42 = {
	remove_contested_owner = GER
}
GER = {
	remove_contested_owner = 42
}
```

Standard scope accessors can also be used:

```pdx
#### Assuming current scope is a state and FROM is a country scope
remove_contested_owner = FROM
```

### remove_core_of

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Removes state as core of country
```

### remove_country_leader_role

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
Remove country leader role from character.
Example:
remove_country_leader_role = {
	character = "GER_Character_Token" # optional if inside character scope
	ideology = socialism
}
```

### remove_country_leader_trait

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
Remove country leader trait from the scoped character or scoped country's leader.
In scoped character, will need to give the ideology if the character has several country leader roles.
Example 1: SOV_joseph_stalin = { remove_country_leader_trait = underage_monarch }
Example 2: HUN_miklos_horthy = { remove_country_leader_trait = { ideology = oligarchism trait = anti_communist } }
Example 3: SOV = { remove_country_leader_trait = underage_monarch }
```

### remove_decision

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Remove specified active decision for scope country - Does not run the remove_effect or put the decision on cooldown. Ignores fire_only_once
```

### remove_decision_on_cooldown

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Removes decision on cooldown to reactivate or remove.
Example: remove_decision_on_cooldown = some_decision_here
```

### remove_dynamic_modifier

- Supported Scopes: STATE, COUNTRY, CHARACTER, SPECIAL_PROJECT

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
removes a dynamic modifier from the containing scope (country / state / unit-leader / special-project).
example :
remove_dynamic_modifier = {
  modifier = dynamic_modifier_name
  scope = GER # optional, must match the scope input used in add_dynamic_modifier (if any)
}
```

### remove_exile_tag

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
remove exile tag from scope unit leader. remove_exile_tag = yes
```

### remove_faction_goal

- Supported Scopes: COUNTRY

- Supported Targets: none

Remove a goal from the current's country faction.

#### Examples

```pdx
TAG = {
	remove_faction_goal = faction_goal_id
}
```

### remove_from_array

- Supported Scopes: any

- Supported Targets: none

```pdx
Removes an element from an array using value or index
Example: remove_from_array = {
	array = array_name
	value = 42 #optional, use index or this. if neither it removes last element
	index = 3 #optional, use value or this. if neither it removes last element
}
#shorter usage: remove_from_array = { array_name = 42 }
```

### remove_from_faction

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
removes specified country from faction
```

### remove_from_tech_sharing_group

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Removes country from technology sharing group of specified name.
Example: remove_from_tech_sharing_group = commonwealth_research
```

### remove_from_temp_array

- Supported Scopes: any

- Supported Targets: none

```pdx
Removes an element from a temporary array using value or index
Example: remove_from_temp_array = {
	array = array_name
	value = 42 #optional, use index or this. if neither it removes last element
	index = 3 #optional, use value or this. if neither it removes last element
}
#shorter usage: remove_from_temp_array = { array_name = 42 }
```

### remove_ideas

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
remove idea(s) from country
```

### remove_ideas_with_trait

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Remove all ideas with specified trait from country
```

### remove_mission

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Removes mission without running complete or timeout effects.
Example: remove_mission = some_mission_here
```

### remove_operation_token

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Remove a specific token against against another country
remove_operation_token = {
	tag = GER
	token = some_token_id
}
```

### remove_opinion_modifier

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Remove opinion modifier from target
```

### remove_power_balance

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
removes power balance from country

Example:
remove_power_balance = {
	id = power_balance_id
}
```

### remove_power_balance_modifier

- Supported Scopes: any

- Supported Targets: none

```pdx
removes static modifier from power balance

Example:
remove_power_balance_modifier = {
	id = power_balance_id
	modifier = static_modifier_id # this must be defined in the static modifier database
}
```

### remove_province_modifier

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Removes a static modifiers to specified province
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

### remove_relation_modifier

- Supported Scopes: COUNTRY

- Supported Targets: THIS

```pdx
Removes a static modifier between current scope and target
Example: add_relation_modifier = {
	target = TAG # target of the relation
	modifier = static_modifier_name_here #Name of the modifier added
	}
}
```

### remove_relation_rule_override

- Supported Scopes: COUNTRY

- Supported Targets: THIS

```pdx
Removes an override rule to the country's relation to other countries.The desc key can be used to supply a custom description for the effect when a named trigger is used as key
Alternative 1:
remove_relation_rule_override = {
 target = GER # [Required] Target country can_not_declare_war = yes
}
Alternative 2:
remove_relation_rule_override = {
 trigger = is_democratic_country # [Required] Named trigger can_not_declare_war = yes
}
```

### remove_resistance_target

- Supported Scopes: STATE

- Supported Targets: any

```pdx
removes a previously added resistance target using its id. No tooltips are generated.:
remove_resistance_target = 42
```

### remove_resource_rights

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Remove resource right to state for scope country. remove_resource_rights = ID
```

### remove_scientist_role

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
Remove the scientist role from a character.The character can come from the scope or from an input parameter.
The scientist role format is the same as in the character DB.
Except the visible trigger - a scientist role created via effect cannot have triggers.
Examples:
# From character scope
my_character = {
	remove_scientist_role = yes
}

# From country scope
SOV = {
	remove_scientist_role = {
		character = my_character / var:my_char_var / PREV # accepts variables and keywords
	}
}
```

### remove_state_claim

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
remove claim on state
```

### remove_state_core

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
remove core on state
```

### remove_state_resistance_compliance_modifier

- Supported Scopes: any

- Supported Targets: none

removes either a resistance or compliance modifier from a state.
Can only use modifiers from the resistance_modifiers.txt/compliance_modifiers.txt that are marked as is_dynamic = yes

#### Example

```pdx
remove_state_resistance_compliance_modifier  = {
       modifier = dynamic_modifier_name
	   state = 738
}
```

### remove_targeted_decision

- Supported Scopes: STATE, COUNTRY

- Supported Targets: none

```pdx
Removes targeted decisions or mission.
Example: remove_targeted_decision = { target = TAG decision = decision_id_here
```

### remove_trait

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
remove trait from specified list to character.
remove_trait = {
	character = GER_character_token # optional if inside character scope
	trait = brilliant_strategist
	slot = political_advisor #Only required for updating advisor
	ideology = fascism_ideology #Only required for updating country leader
}
```

### remove_unit_leader

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
remove a unit leader ( remove_unit_leader=ID )
```

### remove_unit_leader_role

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
Remove unit leader role to character

Example:
remove_corps_commander_role = {
	character = GER_Character_token
}
remove_corps_commander_role = yes # inside a character scope
```

### remove_unit_leader_trait

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Remove trait from unit leader
Example: SOV_konstantin_rokossovsky = { remove_unit_leader_trait = media_personality }
```

### remove_wargoal

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
removes war goal type targetting nation targetExample:
remove_wargoal = {
	type = take_state
	target = FRA
}
```

### replace_unit_leader_trait

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
add trait to unit leader
```

### reseed_division_commander

- Supported Scopes:

- Supported Targets: none

```pdx
reseed_division_commander = 9999 [Debug & Testing Effect]
```

### reserve_dynamic_country

```pdx
reserves a dynamic country so it won't be recycled for civil wars. A dynamic country with no owned states must be reserved after it is created and unreserved once it is no longer going to be used. example :
reserve_dynamic_country = yes
reserve_dynamic_country = no
```

### reset_province_name

- Supported Scopes: any

- Supported Targets: none

```pdx
reset name of a province back to localization one.
```

### reset_state_name

- Supported Scopes: STATE

- Supported Targets: none

```pdx
reset_state_name = yes - Resets the current states name to the original one
```

### resize_array

- Supported Scopes: any

- Supported Targets: none

```pdx
Resizes array
Example: resize_array = {
	array = array_name
	value = 42 #optional, if not specified and array grows the new elements are set to this (default 0)
	size = 3 #if higher than old size, new elements are added to end. otherwise last elements are removed to match to new size
}
#shorter usage: resize_array = { array_name = 3 }
```

### resize_temp_array

- Supported Scopes: any

- Supported Targets: none

```pdx
Resizes a temp array
Example: resize_temp_array = {
	array = array_name
	value = 42 #optional, if not specified and array grows the new elements are set to this (default 0)
	size = 3 #if higher than old size, new elements are added to end. otherwise last elements are removed to match to new size
}
#shorter usage: resize_temp_array = { array_name = 3 }
```

### retire

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Retires character, use in character scope
```

### retire_character

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Un-assigns a character from a nation and all its corresponding jobs, advisor, unit leader, country leader

Example:
retire_character = GER_Character_Token
```

### retire_country_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
retires a country leader and removes him as leader of his party, making the next in line the new party and country leader
```

### retire_ideology_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
kills a ideology leader and removes him completely, making the next in line the new party leader
```

### reverse_add_opinion_modifier

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Add opinion modifier(s) to target(s)
```

### round_temp_variable

- Supported Scopes: any

- Supported Targets: none

```pdx
Rounds a temporary variable
Example: round_temp_variable = num_dogs
```

### round_variable

- Supported Scopes: any

- Supported Targets: none

```pdx
Rounds a variable
Example: round_variable = num_dogs
```

### save_event_target_as

- Supported Scopes: any

- Supported Targets: none

```pdx
save an event target
```

### save_global_event_target_as

- Supported Scopes: any

- Supported Targets: none

```pdx
save a global event target
```

### scoped_play_song

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Plays song from database only on in current scope's player
```

### scoped_sound_effect

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Plays sound effect only on in current scope's player
```

### select_tech_tree_icon_origin

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Override tech tree to use other countries icons
```

### send_embargo

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
embargos specified tag
```

### send_equipment

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Sends to target scope specified amount of equipment.
```

### send_equipment_fraction

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Sends to target scope specified fraction of equipment.
Example:
send_equipment_fraction = {
	target = FROM
	value = 0.3 # Clamped in code to the range [0,1].
}
```

### set_air_oob

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Registers an Order of Battle (OOB) file to be loaded for a country at game start, replacing any previously registered OOB (with key "air") on that country.
Only intended to be used within history files.

Example:
set_air_oob = "ENG_1936_Air"
```

### set_autonomy

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
makes autonomy of specified level and country.
Example:
set_autonomy = {
  target=ENG
  autonomy_state = autonomy_puppet
  freedom_level=0.5
  end_wars  = yes # default yes. will not cancel non-civil wars if set to no
  end_civil_wars = yes # default yes. will not cancel civil wars if set to no
}
```

### set_border_war

- Supported Scopes: STATE

- Supported Targets: none

```pdx
starts a border war in a state with neighbouring state that also has border war
```

### set_border_war_data

- Supported Scopes: any

- Supported Targets: none

```pdx
update border war properties
```

### set_building_level

- Supported Scopes: STATE

- Supported Targets: none

```pdx
Sets specific level of a building construction for amount of levels in specified state or province
```

### set_can_be_fired_in_advisor_role

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
Set the value (yes/no) to the "can be fired" flag in Advisor Role. When set to No, the advisor cannot be fired once hired.

Example:
some_country_scope = {
  set_can_be_fired_in_advisor_role = {
    character = my_character_token # or keyword, variable...
    slot = political_advisor # mandatory if the character has several advisor role
    value = no
  }
}

some_character_scope = {
  set_can_be_fired_in_advisor_role = {
    slot = political_advisor # mandatory if the character has several advisor role
    value = no
  }
}
```

### set_capital

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
move capital to state
Example:
set_capital = {
	state = 1234
	remember_old_capital = no #default = yes
}
```

### set_character_flag

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
set character flag
```

### set_character_name

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
"set name for the target character. Either localization key or direct name.
example:
set_character_name = {
	character = my_character # optional, use if not in a character scope
	name = my_name # either loc key or direct name
}
my_character = {
	set_character_name = my_name # only possible in character scope
}
```

### set_collaboration

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Sets the collaboration in a target country with our currently scoped country
GER = {
  set_collaboration = {
    target = POL
    value = 0.3
  }
}
```

### set_compliance

- Supported Scopes: STATE

- Supported Targets: any

```pdx
set compliance of a state. Example: set_compliance = 30
```

### set_cosmetic_tag

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Sets country cosmetic tag.
Example: INS = { set_cosmetic_tag = IN1 }
```

### set_country_flag

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
set country flag
```

### set_country_leader_description

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
changes the description of country leader. no tooltip is generated
set_country_leader_name = {
  ideology = neutrality # can be ommitted. if so it will change the portrait of current ruler
  desc = "DESC_KEY"
}
```

### set_country_leader_ideology

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
change the ideology of active leader
```

### set_country_leader_name

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
changes the name of country leader. no tooltip is generated
set_country_leader_name = {
  ideology = neutrality # can be ommitted. if so it will change the name of current ruler
  name = "James Boned"
}
```

### set_country_leader_portrait

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
changes the portrait of country leader. no tooltip is generated
set_country_leader_name = {
  ideology = neutrality # can be ommitted. if so it will change the portrait of current ruler
  portrait = "GFX_portrait_italy_emperor_mussolini"
}
```

### set_demilitarized_zone

- Supported Scopes: STATE

- Supported Targets: none

```pdx
sets the demilitarized status for currently scoped state
```

### set_division_force_allow_recruiting

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Force allows division recruiting for a division template
Example: set_division_force_allow_recruiting = { division_template = <name> force_allow_recruiting = <bool (default:yes)> }
```

### set_division_template_cap

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Set division cap for a division template
Example: set_division_template_cap = { division_template = <name> division_cap = <int (default:1)> }
```

### set_division_template_lock

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Set lock status for a division template
Example: set_division_template_lock = { division_template = <name> is_locked = <bool (default:true)> }
```

### set_entity_animation

- Supported Scopes: any

- Supported Targets: any

```pdx
sets the rotation of existing entity
set_entity_animation = {
  id = 123 # id of entity
  animation = "shoot_lasers"
}
```

### set_entity_movement

- Supported Scopes: any

- Supported Targets: any

```pdx
sets the position & rotation of an existing entity using two coordinates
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

### set_entity_position

- Supported Scopes: any

- Supported Targets: any

```pdx
sets the position of existing entity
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

### set_entity_rotation

- Supported Scopes: any

- Supported Targets: any

```pdx
sets the rotation of existing entity
set_entity_rotation = {
  id = 123 # id of entity
  rotation = 0.23 # angle in radians
}
```

### set_entity_scale

- Supported Scopes: any

- Supported Targets: any

```pdx
sets the scale of existing entity
set_entity_scale = {
  id = 123 # id of entity
  scale = 5.0
}
```

### set_equipment_fraction

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Modify all equipments by factor
```

### set_equipment_version_number

- Supported Scopes: COUNTRY

- Supported Targets: none

Changes current version number for a given equipment type to N.
The next equipment variant created from that type will have version number N+1.

#### Example

```pdx
set_equipment_version_number = {
	type = small_plane_airframe_1
	version = 4
}
```

### set_faction_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
set current country as leader of its faction
```

### set_faction_manifest

- Supported Scopes: COUNTRY

- Supported Targets: none

Changes current country's faction manifest, the previous manifest is removed.

#### Examples

```pdx
TAG = {
	set_faction_manifest = faction_goal_id
}
```

### set_faction_member_upgrade_min

- Supported Scopes: COUNTRY

- Supported Targets: none

Set a faction's minimal requirements for an faction member upgrade group

#### Examples

```pdx
TAG = {
	set_faction_upgrade_min = {
	upgrade = TOKEN_TO_FACTION_MEMBER_UPGRADE
}
}
```

### set_faction_military_unlocked

- Supported Scopes: any

- Supported Targets: none

Sets wheter the current countries faction can make changes to the faction research section

#### Examples

```pdx
TAG = {
	_set_faction_military_unlocked = yes
}
```

### set_faction_name

- Supported Scopes: STATE, COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
set_faction_name = NEW_LOC_KEY. Sets the faction name to whatever the new key localises to.
```

### set_faction_research_unlocked

- Supported Scopes: any

- Supported Targets: none

Sets wheter the current countries faction can make changes to the faction research section

#### Examples

```pdx
TAG = {
	set_faction_research_unlocked = yes
}
```

### set_faction_rule

- Supported Scopes: COUNTRY

- Supported Targets: none

Set a rule on the country's faction

#### Examples

```pdx
TAG = {
	set_faction_rule = rule_id
}
```

### set_faction_spymaster

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
set current country as spy master of its faction
```

### set_faction_upgrade

- Supported Scopes: COUNTRY

- Supported Targets: none

Set either a member upgrade for the specified tag

#### Examples

```pdx
TAG = {
	set_faction_upgrade = token
}
```

### set_fuel

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
set fuel for country
```

### set_fuel_ratio

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Set country's current fuel ratio relative to its capacity
```

### set_garrison_strength

- Supported Scopes: STATE

- Supported Targets: any

```pdx
set initial garrison strength. Example: set_garrison_strength = 0.5
```

### set_global_flag

- Supported Scopes: any

- Supported Targets: none

```pdx
set global flag
```

### set_grand_doctrine

- Supported Scopes: COUNTRY

- Supported Targets: none

Activate (unlock and assign) the specified grand doctrine

#### Examples

```pdx
GER = {
	set_grand_doctrine = mobile_warfare
}
```

### set_keyed_oob

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Registers an Order of Battle (OOB) file to be loaded for a country at game start, replacing any previously registered OOB (with the given key) on that country.
Only intended to be used within history files.

Example:
set_keyed_oob = {
	key = naval
	name = "ENG_1936_Naval"
}
```

### set_leader_description

- Supported Scopes: CHARACTER

- Supported Targets: any

```pdx
changes the description of unit leader. no tooltip is generated
set_leader_description = "DESC_KEY"
```

### set_leader_name

- Supported Scopes: CHARACTER

- Supported Targets: any

```pdx
changes the name of unit leader. no tooltip is generated
set_leader_name = "James Boned"
```

### set_leader_portrait

- Supported Scopes: CHARACTER

- Supported Targets: any

```pdx
changes the portrait of unit leader. no tooltip is generated
set_leader_portrait = "GFX_portrait_italy_emperor_mussolini"
```

### set_legitimacy

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
set_legitimacy = 10. Sets legitimacy on scope country to specified value. Value has to be 0-100.
```

### set_major

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Sets mandatory major country flag. A country can still become a major if their industry is strong enough and they are not a subject.
Example:
DEN = { set_major = yes }
```

### set_mio_design_team_assign_cost

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Set the daily PP cost to assign to research in the military industrial organization in scope.
This changes the base value. Modifiers will still apply over it.
Input value cannot be negative.
ex:
mio:my_mio = {
  set_mio_design_team_assign_cost = 0.3
  set_mio_design_team_assign_cost = var:my_number_var
}
```

### set_mio_design_team_change_cost

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Set the XP cost to change MIO in equipment designer for the military industrial organization in scope.
This changes the base value. Modifiers will still apply over it.
Input value cannot be negative.
ex:
mio:my_mio = {
  set_mio_design_team_change_cost = 3
  set_mio_design_team_change_cost = var:my_number_var
}
```

### set_mio_flag

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Set flag in the military industrial organization in scope.
ex:
var:my_mio_var = {
  set_mio_flag = my_flag
  set_mio_flag = {
    flag = my_flag (mandatory)
	value = 3 (optional, default = 1)
    days = 12 (optional, default = 0. if > 0, the flag will be deleted after this number of days)
  }
}
```

### set_mio_funds

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Set the amount of funds for the military industrial organization in scope.
Input value cannot be negative.
If the new total funds go over the Size Up limit, the MIO will gain size(s).
ex:
var:my_mio_var = {
  set_mio_funds = 100
  set_mio_funds = var:my_number_var
}
```

### set_mio_funds_gain_factor

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Set the factor applied when gaining funds in the military industrial organization in scope.
This changes the base value. Modifiers will still apply over it.
Input value cannot be negative.
ex:
mio:my_mio = {
  set_mio_funds_gain_factor = 0.9
  set_mio_funds_gain_factor = var:my_number_var
}
```

### set_mio_icon

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Set the icon GFX for the military industrial organization in scope.
ex:
mio:my_mio = {
  set_mio_icon = MY_NEW_MIO_ICON_GFX
}
```

### set_mio_industrial_manufacturer_assign_cost

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Set the daily PP cost to assign to production line in the military industrial organization in scope.
This changes the base value. Modifiers will still apply over it.
Input value cannot be negative.
ex:
mio:my_mio = {
  set_mio_industrial_manufacturer_assign_cost = 0.3
  set_mio_industrial_manufacturer_assign_cost = var:my_number_var
}
```

### set_mio_name_key

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Set the localisation key used to generate the name of the military industrial organization in scope.
The localisation key may be a scripted localisation (triggers evaluated in MIO scope).
ex:
mio:my_mio = {
  set_mio_name_key = MY_NEW_MIO_NAME_KEY
}
```

### set_mio_policy_cooldown

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Set the base cooldown (in days) after attaching a policy in the MIO policy, found in country in scope with input policy
token. This changes the base value. Modifiers will still apply over it.
Input value cannot be negative.
ex:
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

### set_mio_policy_cost

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Set the base cost (in PP) for attaching a policy in the MIO policy, found in country in scope with input policy
token. This changes the base value. Modifiers will still apply over it.
Input value cannot be negative.
ex:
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

### set_mio_research_bonus

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Set the research bonus in the military industrial organization in scope.
This changes the base value. Modifiers will still apply over it.
Input value cannot be negative.
ex:
mio:my_mio = {
  set_mio_research_bonus = 0.3
  set_research_bonus = var:my_number_var
}
```

### set_mio_size_up_requirement_factor

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Set to the factor applied to funds required to size up in the military industrial organization in scope.
This changes the base value. Modifiers will still apply over it.
Input value cannot be negative.
ex:
mio:my_mio = {
  set_mio_size_up_requirement_factor = 0.9
  set_mio_size_up_requirement_factor = var:my_number_var
}
```

### set_mio_task_capacity

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Set the maximum task capacity in the military industrial organization in scope.
This changes the base value. Modifiers will still apply over it.
Input value cannot be negative.
If the capacity is reduced and the MIO becomes over-assigned, the current tasks will be allowed.
It's only later that the player will feel the new restrictions.
ex:
mio:my_mio = {
  set_mio_task_capacity = 3
  set_mio_task_capacity = var:my_number_var
}
```

### set_nationality

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
Transfer from one country to another for the character in scope.
Note that this is not related to operative nationalities added via add_nationality.
Note that for operative, this will temporarily lock their slot on the country of origin.

Examples:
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

### set_naval_oob

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Registers an Order of Battle (OOB) file to be loaded for a country at game start, replacing any previously registered OOB (with key "naval") on that country.
Only intended to be used within history files.

Example:
set_naval_oob = "ENG_1936_Naval"
```

### set_occupation_law

- Supported Scopes: STATE, COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Sets the occupation law for an occupied country, occupied state, or the default occupation law of an occupying country.

- If THIS is a country and it's the same as the PREV country, then THIS's default law is set.
- If THIS is a country and it's different from the PREV country, then PREV's country law override for THIS is set.
- If THIS is a state, then PREV's state law override for THIS is set.

The token default_law is used to remove a country or state override, or to set a country's default law to the law defined with starting_law=yes.

Example:
GER = { set_occupation_law = foreign_civilian_oversight }
GER = { POL = { set_occupation_law = default_law } }
GER = { 123 = { set_occupation_law = military_governor_occupation } }
```

### set_occupation_law_where_available

- Supported Scopes: STATE, COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
See set_occupation_law for basic functionality. What differentiates this effect is that if the law is not available on the given level it will attempt to set it on a level below. I.e. if the law can't be set as the default law it will try to set it on each country, and if that fails it will try to set it on each state. Any existing law overrides below a level at which a law is successfully set will be cleared.

Example:
ITA = { set_occupation_law_where_available = colonial_police } # Set law in all countries/states where it's available.
ITA = { every_occupied_country = { set_occupation_law_where_available = default_law } } # Remove all country and state overrides.
```

### set_oob

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Registers an Order of Battle (OOB) file to be loaded for a country at game start, replacing any previously registered OOB (with no key) on that country.
Only intended to be used within history files.

Example:
set_oob = "ENG_1936"
```

### set_party_name

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
change partyname for an ideology in a country
```

### set_party_rule

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Adds rule to the country's party.
set_party_rule = {
 ideologly = communism # [Required] selection criteria for the party desc = desc_key # a description can be given to rule (you can get original tooltip using DESC key)
 can_not_declare_war = yes
}
```

### set_political_party

- Supported Scopes: COUNTRY

- Supported Targets: none

### set_political_power

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
set political power for country
```

### set_politics

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
set_politics:
ruling_party = key of new ruling ideology
elections_allowed = yes/no
optional (renames the ruling party and displays correct loc):
long_name = loc_key
name = loc_key
```

### set_popularities

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
set popularities for all ideologies in a country. If an ideology is not specified its popularity will be set to zero. The popularities specified must add up to exactly 100

Example:
set_popularities = {
	neutrality = 54.5
	fascism = 45.5
}
```

### set_portraits

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
set portraits for the target character. Syntax is similar to character files.

example:
set_portraits = {
		character = my_character # optional, use if not in a character scope		army = { small ="MySmallCharacterGFX"}
		civilian = { large ="MyLargeCharacterGFX" }
}
```

### set_power_balance

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
sets active power balance for country or sets parameters of the already active power balance

Example:
set_power_balance = {
	id = power_balance_id
	left_side = left_side_id
	right_side = right_side_id
	set_default = yes/no # default = no
	set_value = 0.5 # if used, will set the new value of the power balance
}
```

### set_power_balance_gfx

- Supported Scopes: any

- Supported Targets: none

```pdx
sets gfx for power balance side

Example:
set_power_balance_gfx = {
	id = power_balance_id
	side = power_balance_side_id
	gfx = gfx_name
}
```

### set_project_flag

- Supported Scopes: SPECIAL_PROJECT

- Supported Targets: none

```pdx
set project flag
```

### set_province_controller

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
set controller for province
```

### set_province_name

- Supported Scopes: any

- Supported Targets: none

```pdx
set_province_name = { id = <province id> name = <string> } - Set name for a province
```

### set_relation_rule

- Supported Scopes: COUNTRY

- Supported Targets: THIS

```pdx
DEPRECATED: See add_relation_rule_override
```

### set_research_slots

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Sets the number of research slots
```

### set_resistance

- Supported Scopes: STATE

- Supported Targets: any

```pdx
set resistance of a state. Example: set_resistance = 30
```

### set_rule

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Adds rule to country. This one overrides all other rules on country
set_rule = {
 desc = desc_key # A description of why the rule is set (you can get original tooltip using DESC key)
 can_not_declare_war = yes
}
```

### set_stability

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Sets the stability to the country in scope. Example: set_stability = 80
```

### set_state_category

- Supported Scopes: STATE

- Supported Targets: none

```pdx
Sets the category of a state
Example: set_state_category = large_town
```

### set_state_controller

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
set controller for state
```

### set_state_controller_to

- Supported Scopes: STATE

- Supported Targets: THIS

```pdx
Set controller of a state to a given country
Example:\n"
USA {
	random_core_state = {
		set_state_controller_to = JAM
	}
}
```

### set_state_flag

- Supported Scopes: STATE

- Supported Targets: none

```pdx
set state flag
```

### set_state_name

- Supported Scopes: STATE

- Supported Targets: none

```pdx
set_state_name = <string> - Set the current states name
```

### set_state_owner

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
set owner for state
```

### set_state_owner_to

- Supported Scopes: STATE

- Supported Targets: THIS

```pdx
Set owner of a state to a given country
Example:\n"
USA {
	random_core_state = {
		set_state_owner_to = JAM
	}
}
```

### set_state_province_controller

- Supported Scopes: STATE

- Supported Targets: any

```pdx
sets the controller of provinces belong to a state and fullfils a condition. no tooltip is built
set_state_province_controller = {
 controller = ITA
  limit = {
     # will be checked old controller of each province. will only update controller if true
  }
}
```

### set_sub_doctrine

- Supported Scopes: COUNTRY

- Supported Targets: none

Activate (unlock and assign) the specified subdoctrine.
By default, the subdoctrine is assigned to the first matching track that the system can find.
However, you can also specify a specific folder and track index to assign the subdoctrine to, in case
the same track appears in multiple folders, or multiple times in the same folder

#### Examples - SIMPLE VERSION

```pdx
GER = {
	set_sub_doctrine = mobile_infantry
}
```

#### Examples - EXTENDED VERSION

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

### set_technology

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
sets technology level(s) on country. example : set_technology = {
	infantry_weapons = 1
	infantry_weapons1 = 1
	infantry_weapons2 = 1
	improved_infantry_weapons = 1
	popup = no # default is yes. if set to no, no pop up will display for player
}
```

### set_temp_variable

- Supported Scopes: any

- Supported Targets: none

Sets a temp variable to a value, another variable, or a math expression .
`tooltip` can be used to override tooltip title with LEFT and RIGHT tokens.

#### Examples

```pdx
set_temp_variable = { num_dogs = 42 }
set_temp_variable = {
	var = num_dogs
	value = 42
	tooltip = loc_str_id_with_LEFT_and_RIGHT
}
set_temp_variable = {
	num_dogs = { value = num_cats  multiply = 2  add = 1 }
}
```

### set_temp_variable_to_random

- Supported Scopes: any

- Supported Targets: none

```pdx
sets a temp variable to a random value. example
set_temp_variable_to_random = num_dogs #sets num_dogs a random value between [0, 1)
set_temp_variable_to_random = {
	var = num_dogs #variable to set
	min = 5 #default 0. value will be set in between [min, max)
	max = 10 #default 1. value will be set in between [min, max)
	integer = yes #default no. if yes the number value will be an integer
}
```

### set_truce

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Sets a truce between scope country and target for days duration.
Example set_truce = { target = GER days = 90 }
```

### set_unit_leader_flag

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
set unit leader flag
This effect is deprecated in favor of set_character_flag.
```

### set_unit_organization

- Supported Scopes:

- Supported Targets: none

```pdx
set unit organization to current * value: set_unit_organization = 0.5, values between 0 and 1
```

### set_variable

- Supported Scopes: any

- Supported Targets: none

Sets a variable to a value, another variable, or a math expression .
`tooltip` can be used to override tooltip title with LEFT and RIGHT tokens.

#### Examples

```pdx
set_variable = { num_dogs = 42 }
set_variable = {
	var = num_dogs
	value = 42
	tooltip = loc_str_id_with_LEFT_and_RIGHT
}
set_variable = {
	num_dogs = { value = num_cats  multiply = 2  add = 1 }
}
```

### set_variable_to_random

- Supported Scopes: any

- Supported Targets: none

```pdx
sets a variable to a random value. example
set_variable_to_random = num_dogs #sets num_dogs a random value between [0, 1)
set_variable_to_random = {
	var = num_dogs #variable to set
	min = 5 #default 0. value will be set in between [min, max)
	max = 10 #default 1. value will be set in between [min, max)
	integer = yes #default no. if yes the number value will be an integer
}
```

### set_victory_points

- Supported Scopes: any

- Supported Targets: any

```pdx
sets victory points for a province
set_victory_points = {
  province = 42
  value = 5
}
```

### set_war_support

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Sets the war support to the country in scope. Example: set_war_support = 80
```

### show_ideas_tooltip

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
show what idea does
```

### show_mio_tooltip

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Show the name of the input MIO with the name of the initial trait (if any)
ex:
SOV = {
	show_mio_tooltip = my_mio_token
	show_mio_tooltip = var:my_mio_var
}
```

### show_unit_leaders_tooltip

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
show unit leader's name
```

### sound_effect

- Supported Scopes: any

- Supported Targets: none

```pdx
Plays sound effect
```

### start_border_war

- Supported Scopes: any

- Supported Targets: none

```pdx

```

### start_civil_war

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Given ideology starts a civil war in the country.

For 'keep triggers', the scope is :
THIS = Character
FROM = Target country

Example :

### start_peace_conference

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Starts a limited peace conference between the two countries if at war. Only the specified loser country and their potential subjects are included as losers in the conference. ROOT is the winner while the target tag is the loser.
Example:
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

### start_resistance

- Supported Scopes: STATE

- Supported Targets: any

```pdx
starts resistance activity for a core country.
Use along with force_enable_resistance if you are enabling resistance
in a state that is not possible (ie core).
Example : start_resistance = POL or start_resistance = yes
```

### state_event

- Supported Scopes: STATE, COUNTRY

- Supported Targets: none

```pdx

```

### steal_random_tech_bonus

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
adds a random limited use tech bonus from country of categories that is it ahead in compared to you.
it must have atleast one category or folder. But it can contain any number of them in any combination
Note: if a country does not have a tech to be stolen a random tech bonus will be applied based on base_bonus
Example: steal_random_tech_bonus = {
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

### strategic_province_location

- Supported Scopes: STATE

- Supported Targets: none

```pdx
Add a strategic location to a province using state scope
The available strategic locations is defined in strategic_locations and is specified with a province id.
Can contain multiple strategic locations
Ex:
strategic_location = {
  my_strategic_area = 3258 # Province ID
  my_other_area = 1234
}
}
```

### strategic_state_location

- Supported Scopes: STATE

- Supported Targets: none

```pdx
Add strategic locations to a state in scope
The available strategic locations is defined in strategic_locations.
Ex:
10 = {
  strategic_state_location = {
    my_strategic_area = [province_id]
    my_other_area = [province_id]
  }
}
```

### subtract_from_temp_variable

- Supported Scopes: any

- Supported Targets: none

Subtracts a value, a variable, or a math expression from a temp variable.

#### Examples

```pdx
subtract_from_temp_variable = { num_dogs = 5 }
subtract_from_temp_variable = {
	num_dogs = { value = num_cats  multiply = 2 }
}
```

### subtract_from_variable

- Supported Scopes: any

- Supported Targets: none

Subtracts a value, a variable, or a math expression from a variable.

#### Examples

```pdx
subtract_from_variable = { num_dogs = 5 }
subtract_from_variable = {
	num_dogs = { value = num_cats  multiply = 2 }
}
```

### supply_units

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Give [hours] of supply to units being controlled by this leader.
Example supply_units = 24
```

### swap_country_leader_traits

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
swap 2 traits on a country leader.
 Syntax: swap_country_leader_traits = { remove = <trait> add = <trait> [ideology = <ideology>] }
```

### swap_ideas

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
swap 2 ideas.
 Syntax: swap_idea = {
  remove_idea = <idea>
  add_idea = <idea>
  add_days = 10 #optional, will add/subtract duration for new idea that replaces the old one with duration
  days = 25 #optional, will set the duration for the new idea
}
```

### swap_ruler_traits

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
swap 2 traits on current ruler.
 Syntax: swap_ruler_traits = { remove = <trait> add = <trait> }
```

### teleport_armies

- Supported Scopes: STATE

- Supported Targets: any

```pdx
teleport armies in state to another state or province. example :
teleport_armies = {
  #only define one. if neither is defined will teleport to unit to their capital  to_state = 123 #id of the state to teleport
  to_state_array = array_name #an array of states to teleport (will be randomly picked)
  to_province = 123 #id of the province to teleport

  limit = {
     # trigger will be checked for owner of armies and will only teleport if true. scope if the owner of the army and prev is the scope that calls teleport_armies
  }
}
```

### teleport_railway_guns_to_deploy_province

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Teleport the target country's railway guns to the province to which railway guns are deployed.
```

### transfer_navy

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Transfers the entire navy from scope country to target country. Does not support carriers!
Example:
ENG={
	target = NZL
	is_government_in_exile = yes #optional, default is no; the navy will be tagged as exile if this is yes so that it will return to owner if they return from exile.
}
```

### transfer_ship

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Transfers ship from scope country to target country.
Example:
ENG={
  transfer_ship={
    prefer_name = "HMS Achilles"
    type = light_cruiser
    target = NZL
    exclude_refitting = yes #optional, default is no; Exclude ships currently being refitted from the search.
  }
}
```

### transfer_state

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
set owner and controller for state
```

### transfer_state_to

- Supported Scopes: STATE

- Supported Targets: THIS

```pdx
Set owner and controller of a state to a given country
Example:\n"
USA {
	every_core_state = {
		transfer_state_to = JAM
	}
}
```

### transfer_units_fraction

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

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

### turn_operative

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: THIS, ROOT, PREV, FROM

```pdx
An operative is turned by the specified country.
This transfers the operative to the target country and make it appear as killed to the country of origin (increases the death counter and lock the slot).
This fires the on_action on_operative_death with as killer the target country.
If the target country is the owner of the operative, this has no effect and an error is logged.

WARN: the on_action might execute immediatly, before any effect listed after the occurence of turn_operative.

Examples:
GER = {
    turn_operative = PREV  # where PREV is an operative (unit leader)
    # or
    turn_operative = {
        operative = PREV
    }
}

turn_operative = { turned_by = GER } # where the scope is an unit leader
```

### uncomplete_national_focus

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
uncompletes a focus for a country. If specified, the 'on_uncomplete' effect will be executed on each uncompleted focus.
Example: uncomplete_national_focus = {
	focus = GER_oppose_hitler
	uncomplete_children = yes # Optional. Default is no. If yes, all proceeding focuses will also be uncompleted if their prerequisite aren't met after the preceeding focuses are uncompleted.
	refund_political_power = no # Optional. Default is no. If yes, the country is refunded the political power invested in the current focus if it's canceled as a result of its prerequisites being uncompleted.
}
```

### unit_leader_event

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx

```

### unlock_decision_category_tooltip

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
localizes name of category and displays tooltip that shows it will be unlocked
```

### unlock_decision_tooltip

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
show what decision does
Example: unlock_decision_tooltip = some_decision_here
Example:
unlock_decision_tooltip = {
    decision = <some_decision>
    show_effect_tooltip = yes # default is no
    show_modifiers = yes # default is no
}
```

### unlock_military_industrial_organization_tooltip

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Display a tooltip saying the MIO is made available (aka unlocked).
Accepts MIO token, variables or keywords
ex:
FIN = {
	unlock_military_industrial_organization_tooltip = mio:my_mio_token
	unlock_military_industrial_organization_tooltip = var:my_mio_var
}
```

### unlock_mio_policy_tooltip

- Supported Scopes: any

- Supported Targets: none

```pdx
Display a tooltip saying the MIO policy is made available (aka unlocked).
ex:
unlock_mio_policy_tooltip = my_policy_token
unlock_mio_policy_tooltip = {
	policy = my_policy_token
	show_modifiers = no # show bonuses in tooltip - optional, default = yes
}
```

### unlock_mio_trait_tooltip

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Display a tooltip saying the trait is made available (aka unlocked).
ex:
mio:my_mio = {
  unlock_mio_trait_tooltip = trait
  unlock_mio_trait_tooltip = {
	trait = my_trait_token
	show_modifiers = no # Optional, default = yes
  }
}
```

### unlock_national_focus

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
unlocks a focus for a country
```

### unlock_subunit

- Supported Scopes: COUNTRY

- Supported Targets: none

Unlocks the specified subunit for the country.

#### Examples

```pdx
GER = {
	unlock_subunit = rangers_support
}
```

### unlock_tactic

- Supported Scopes: COUNTRY

- Supported Targets: none

Unlocks the specified combat tactic for the country.

#### Examples

```pdx
GER = {
	unlock_tactic = tactic_masterful_blitz
}
```

### upgrade_intelligence_agency

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
add an upgrade to the Intelligence Agency (must be created):
upgrade_intelligence_agency = upgrade_army_department
```

### while_loop_effect

- Supported Scopes: any

- Supported Targets: any

```pdx
Runs the effect as long as a trigger is true
Example: while_loop_effect = {
	limit = { ... trigger ... } a trigger to test before each iteration
	break = break_name #optional (default 'break') set this temp variable to non zero to break the loop
 #effect 1
 #effect 2 ...
}
```

### white_peace

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Makes a white peace between the two countries if at war. ROOT is considered the winner while the target tag is considered the loser (which affects things like name of the PC as well as PC related on-actions).
Example:
SOV = {
  white_peace = {
    tag = FIN
    message = FIN_agree_peace
  }
}
```

---

## Localization Formatters Documentation

> 源文件: loc_formatter_documentation.md
### Table of Content

- advisor_desc

- building_state_modifier

- character_name

- country_culture

- country_leader_desc

- idea_desc

- idea_name

- tech_effect

### advisor_desc

The advisor_desc formatter gets the description for the advisor.

#### Localization Scope Object

The formatter requires the following Localization Scope Objects to be defined:

- `Country` - The country that the idea is associated with.

#### Example

```pdx
custom_effect_tooltip = advisor_desc|hjalmar_schacht
```

### building_state_modifier

The building_state_modifier gets the state modifiers for the provided building template and the provided scope.

The formatter takes special care of the following parameters:

- INDENT: The indent to be added to all lines of the state modifier description (including header line).

#### Example:

```pdx
custom_effect_tooltip = building_state_modifier|dam
```

### character_name

The character_name formatter gets the name of the character.

#### Example:

```pdx
custom_effect_tooltip = character_name|hjalmar_schacht
```

### country_culture

The country_culture formatter formats the string using the country's cultural override (`TAG_token`) if it exists,
otherwise the generic version (`token`).

#### Localization Scope Object

The formatter requires the following Localization Scope Objets to be defined:

- `Country` - The country that the idea is associated with.

#### Example

```pdx
custom_effect_tooltip = country_culture|generic_tank_organisation
```

### country_leader_desc

The country_leader_desc formatter gets the description for a possible country leader.

#### Localization Scope Object

No scope needed - This formatter searches in the database for the character with given ideology.

#### Parameters

The formatter supports two additional parameters, INDENT and IDEOLOGY

- IDEOLOGY: (Mandatory) Select the characters ideology leader role to use, use the ideology group token prefixed with 'token:'.

- INDENT: (Optional) The indent to be added to all lines of the country leader trait description (including header line).

#### Example

```pdx
custom_effect_tooltip = country_leader_desc|hjalmar_schacht

custom_effect_tooltip = {
	localization_key = country_leader_desc|hjalmar_schacht
	IDEOLOGY = token:fascism
	INDENT = 2_SPACES
```

### idea_desc

The idea_desc formatter gets the description for the idea.

#### Localization Scope Object

The formatter requires the following Localization Scope Objects to be defined:

- `Country` - The country that the idea is associated with.

#### Example

```pdx
custom_effect_tooltip = idea_desc|canadian_pacific_railway
```

### idea_name

The idea_name formatter formats gets the name for the idea.

#### Localization Scope Object

The formatter requires the following Localization Scope Objects to be defined:

- `Country` - The country that the idea is associated with.

#### Example

```pdx
custom_effect_tooltip = idea_name|canadian_pacific_railway
```

### tech_effect

The tech_effect formatter gets the effect of finishing a technology.

#### Localization Scope Object

The formatter requires the following Localization Scope Objects to be defined:

- `Country` - The country that the tech is associated with.

#### Example

```pdx
custom_effect_tooltip = tech_effect|early_transport_plane
```

---

## Localization Objects Documentation

> 源文件: loc_objects_documentation.md
### Table of Content

- Ace

- Building

- Character

- Country

- Faction

- IndustrialOrg

- LocalizationEnvironment

- Operation

- Province

- PurchaseContract

- Scope

- SpecialProject

- State

- Terrain

- UnitLeader

### Ace

#### Promotions

Owner

Gets the owner country of the ace.

#### Properties

GetCallsign

Gets the callsign of the ace.

GetSheHeCap

Gets She if the ace is a female, otherwise He.

GetHerHimCap

Gets Her if the ace is a female, otherwise Him.

GetHerselfHimselfCap

Gets Herself if the ace is a female, otherwise Himself.

GetHerHis

Gets her if the ace is a female, otherwise his.

GetWing

Gets the name of the wing the ace is in.

GetWingShort

Gets the short name of the wing the ace is in.

GetHersHis

Gets hers if the ace is a female, otherwise his.

GetSurname

Gets the surname of the ace.

GetAceType

Gets the type of the ace.

GetHersHisCap

Gets Hers if the ace is a female, otherwise His.

GetName

Gets the name of the ace.

GetSheHe

Gets she if the ace is a female, otherwise he.

GetHerHim

Gets her if the ace is a female, otherwise him.

GetHerselfHimself

Gets herself if the ace is a female, otherwise himself.

GetFullName

Gets the full name of the ace.

GetHerHisCap

Gets Her if the ace is a female, otherwise His.

GetMissionRegion

Gets the name of the region of the mission the ace is on.

### Building

#### Promotions

#### Properties

GetName

Gets the name of the building.

### Character

#### Promotions

Owner

Gets the owner country of the character.

#### Properties

GetSheHeCap

Gets the pronoun for the character with an initial capital letter.

GetHerHimCap

Gets the pronoun for the character with an initial capital letter.

GetHerselfHimselfCap

Gets the pronoun for the character with an initial capital letter.

GetHerHis

Gets the pronoun for the character.

GetHersHis

Gets the pronoun for the character.

GetIdeology

Gets the ideology of the character.

GetHersHisCap

Gets the pronoun for the character with an initial capital letter.

GetName

Gets the name of the character.

GetSheHe

Gets the pronoun for the character.

GetHerHim

Gets the pronoun for the character.

GetHerselfHimself

Gets the pronoun for the character.

GetIdeologyGroup

Gets the ideology group of the character.

GetHerHisCap

Gets the pronoun for the character with an initial capital letter.

### Country

#### Promotions

OriginalCapital

Gets the original capital state of the current country.

Capital

Gets the capital state of the current country.

Overlord

Gets the overlord country of the current country.

FactionLeader

Gets the faction leader country of the current country.

#### Properties

GetLeader

Gets the name of the current country's leader.

GetHerHimCap

Gets Her if the current country's leader is female, otherwise Him.

GetChangeRateDesc

Gets the change rate description of the current country's power balance.

GetHerHis

Gets her if the current country's leader is female, otherwise his.

GetActiveRangeModDesc

Gets the modifier description of the active range of the current country's power balance.

GetNonIdeologyNameDef

Gets the definite name of the current country without considering ideology.

GetPowerBalanceModDesc

Gets the modifier description of the current country's power balance.

GetNeutralParty

Gets the neutral party of the current country.

GetHersHisCap

Gets Hers if the current country's leader is female, otherwise His.

GetName

Gets the name of the current country.

GetNameWithFlag

Gets the name of the current country with its flag.

GetPowerBalanceName

Gets the name of the current country's power balance.

GetRulingIdeologyNoun

Gets the ideology of the current country's ruling party as a noun.

GetOldNameDef

Gets the definite old name of the current country.

GetCommunistParty

Gets the communist party of the current country.

GetDemocraticParty

Gets the democratic party of the current country.

GetTag

Gets the tag of the current country.

GetNonIdeologyAdjective

Gets the adjective of the current country without considering ideology.

GetHerHisCap

Gets Her if the current country's leader is female, otherwise His.

GetActiveRangeRuleDesc

Gets the rule description of the active range of the current country's power balance.

GetActiveRangeActivationEffect

Gets the activation effect description of the active range of the current country's power balance.

GetHerselfHimselfCap

Gets Herself if the current country's leader is female, otherwise Himself.

GetSheHeCap

Gets She if the current country's leader is female, otherwise He.

GetRulingParty

Gets the name of the current country's ruling party.

GetDemocraticLeader

Gets the name of the leader of the democratic party of the current country.

GetOldAdjectiveCap

Gets the capitalized old adjective of the current country.

GetCommunistLeader

Gets the name of the leader of the communistic party of the current country.

GetActiveRangeDeactivationEffect

Gets the deactivation effect description of the active range of the current country's power balance.

GetTrendingSideName

Gets the name of the trending side of the current country's power balance.

GetOldAdjective

Gets the old adjective of the current country.

GetRulingIdeology

Gets the ideology of the current country's ruling party.

GetPartySupport

Gets the support of the current country's ruling party.

GetNonIdeologyName

Gets the name of the current country without considering ideology.

GetManpower

Gets the manpower of the current country.

GetNameDef

Gets the definite name of the current country.

GetHersHis

Gets hers if the current country's leader is female, otherwise his.

GetNameDefCap

Gets the capitalized definite name of the current country.

GetSheHe

Gets she if the current country's leader is female, otherwise he.

GetHerselfHimself

Gets herself if the current country's leader is female, otherwise himself.

GetActiveRangeName

Gets the name of the active range of the current country's power balance.

GetOldNameDefCap

Gets the capitalized definite old name of the current country.

GetNeutralLeader

Gets the name of the leader of the neutral party of the current country.

GetAdjective

Gets the adjective of the current country.

GetAgency

Gets the name of the current country's intelligence agency.

GetBopTrendTextIcon

Gets the icon of the current country's balance of power trend.

GetNonIdeologyAdjectiveCap

Gets the capitalized adjective of the current country without considering ideology.

GetAdjectiveCap

Gets the capitalized adjective of the current country.

GetActiveSideName

Gets the name of the active side of the current country's power balance.

GetFlag

Gets the flag of the current country.

GetFactionName

Gets the name of the current country's faction.

GetRightSideName

Gets the name of the right side of the current country's power balance.

GetFascistParty

Gets the fascist party of the current country.

GetLeftSideName

Gets the name of the left side of the current country's power balance.

GetRulingPartyLong

Gets the long name of the current country's ruling party.

GetHerHim

Gets her if the current country's leader is female, otherwise him.

GetLastElection

Gets the date of the last election in the current country.

GetNonIdeologyNameDefCap

Gets the capitalized definite name of the current country without considering ideology.

GetFascistLeader

Gets the name of the leader of the facist party of the current country.

GetOldName

Gets the old name of the current country.

### Faction

#### Promotions

Leader

Gets the leader of the faction

#### Properties

GetName

Gets the name of the faction.

### IndustrialOrg

#### Promotions

Owner

Gets the owner country of the industrial organisation

#### Properties

GetName

Gets the name of the industrial organisation

### LocalizationEnvironment

#### Promotions

Faction

Gets the faction in the localization environment.

Building

Gets the building in the localization environment.

Province

Gets the province in the localization environment.

Terrain

Gets the terrain in the localization environment.

#### Properties

### Operation

#### Promotions

Target

Gets the target country of the operation.

Initiator

Gets the initiator country of the operation.

Operative0

Gets the first operative of the operation.

Operative2

Gets the third operative of the operation.

Operative1

Gets the second operative of the operation.

Operative3

Gets the fourth operative of the operation.

#### Properties

GetName

Gets the name of the operation.

### Province

#### Promotions

Controller

Gets the controlling country of the province

Terrain

Gets the terrain of the province.

#### Properties

GetName

Gets the name of the province.

### PurchaseContract

#### Promotions

Buyer

Gets the buyer country of the purchase contract.

Seller

Gets the seller country of the purchase contract.

#### Properties

GetDeliveredPayment

Gets the delivered payment of the purchase contract.

### Scope

#### Promotions

Player

Gets the player country.

This

Does nothing.

THIS

Does nothing.

Root

Gets the root scope.

Operation

Gets the operation of the current scope.

Unit

Gets the unit of the current scope.

Ace

Gets the ace of the current scope.

IndustrialOrganisation

Gets the industrial organisation of the current scope.

Prev

Gets the previous scope.

Character

Gets the character of the current scope.

PurchaseContract

Gets the purchase contract of the current scope.

Country

Gets the country of the current scope.

From

Gets the from scope.

SpecialProject

Gets the special project of the current scope.

State

Gets the state of the current scope.

Combatant

Gets the combatant of the current scope.

#### Properties

GetYear

Gets the current game year.

GetDate

Gets the current game date.

GetMonth

Gets the current game month.

GetDateText

Gets the current game date as a long string.

### SpecialProject

#### Promotions

Owner

Gets the owner country of the special project.

#### Properties

GetName

Gets the name of the special project

### State

#### Promotions

Controller

Gets the controller country of the state.

Occupied

Gets the occupied country of the state.

Owner

Gets the owner country of the state.

#### Properties

GetID

Gets the ID of the state.

GetCapitalVictoryPointName

Gets the name of the capital victory point of the state.

GetName

Gets the name of the state.

GetContinent

Gets the name of the continent this state is in.

### Terrain

#### Promotions

#### Properties

GetName

Gets the name of the terrain.

### UnitLeader

#### Promotions

Owner

Gets the owner country of the unit leader.

#### Properties

GetLeaderSkill

Gets the skill level of the unit leader.

GetSheHeCap

Gets She if the unit leader is a female, otherwise He.

GetHerHimCap

Gets Her if the unit leader is a female, otherwise Him.

GetHerselfHimselfCap

Gets Herself if the unit leader is a female, otherwise Himself.

GetHerHis

Gets her if the unit leader is a female, otherwise his.

GetName

Gets the name of the unit leader.

GetSheHe

Gets she if the unit leader is a female, otherwise he.

GetHerHim

Gets her if the unit leader is a female, otherwise him.

GetHerselfHimself

Gets herself if the unit leader is a female, otherwise himself.

GetRank

Gets the rank of the unit leader.

GetCodeName

Gets the codename of the operative leader.

GetHerHisCap

Gets Her if the unit leader is a female, otherwise His.

---

## Modifiers Documentation

> 源文件: modifiers_documentation.md
Modifiers listed here are recognied by the game, but not necessarily used
in any context.

The listed decimal places is for display only. All numbers support up to
3 decimal places.

### Table of Content

- aggressive

- ai

- air

- army

- autonomy

- character

- country

- defensive

- faction

- government_in_exile

- intelligence_agency

- military_advancements

- naval

- peace

- politics

- scientist

- state

- unit_leader

- war_production

### Modifiers for scope aggressive

- annex_cost_factor

- army_armor_attack_factor

- army_armor_speed_factor

- army_artillery_attack_factor

- army_attack_against_major_factor

- army_attack_against_minor_factor

- army_attack_factor

- army_claim_attack_factor

- army_core_attack_factor

- army_infantry_attack_factor

- army_morale

- army_morale_factor

- army_non_core_attack_factor

- army_org

- army_org_factor

- attrition

- attrition_for_controller

- breakthrough_factor

- cannot_retreat_while_attacking

- carrier_capacity_penalty_reduction

- carrier_sortie_hours_delay

- carrier_traffic

- cavalry_attack_factor

- combat_width_factor

- convoy_raiding_efficiency_factor

- coordination_bonus

- decryption

- decryption_factor

- enemy_attrition

- enemy_declare_war_tension

- enemy_justify_war_goal_time

- fighter_sortie_efficiency

- ground_attack

- ground_attack_factor

- heat_attrition

- heat_attrition_factor

- justify_war_goal_time

- justify_war_goal_when_in_major_war_time

- land_night_attack

- max_planning

- max_planning_factor

- max_training

- mechanized_attack_factor

- motorized_attack_factor

- naval_critical_score_chance_factor

- naval_critical_score_chance_factor_against

- naval_damage_factor

- naval_enemy_fleet_size_ratio_penalty_factor

- naval_enemy_positioning_in_initial_attack

- naval_has_potf_in_combat_attack

- naval_has_potf_in_combat_defense

- naval_heavy_gun_hit_chance_factor

- naval_hit_chance

- naval_invasion_planning_bonus_speed

- naval_light_gun_hit_chance_factor

- naval_night_attack

- naval_strike

- naval_supply_consumption_factor

- naval_torpedo_cooldown_factor

- naval_torpedo_hit_chance_factor

- naval_torpedo_screen_penetration_factor

- navy_capital_ship_attack_factor

- navy_capital_ship_attack_factor_against

- navy_carrier_air_agility_factor

- navy_carrier_air_attack_factor

- navy_carrier_air_targetting_factor

- navy_screen_attack_factor

- navy_screen_attack_factor_against

- navy_submarine_attack_factor

- navy_submarine_attack_factor_against

- no_supply_grace

- offence

- org_loss_when_moving

- out_of_supply_factor

- planning_decay_rate_factor

- planning_speed

- pocket_penalty

- port_strike

- rocket_attack_factor

- sortie_efficiency

- special_forces_attack_factor

- special_forces_no_supply_grace

- special_forces_out_of_supply_factor

- strike_force_movement_org_loss

- submarine_attack

- supply_combat_penalties_on_core_factor

- supply_consumption_factor

- training_time_factor

- winter_attrition

- winter_attrition_factor

### Modifiers for scope ai

- ai_badass_factor

- ai_call_ally_desire_factor

- ai_desired_divisions_factor

- ai_focus_aggressive_factor

- ai_focus_aviation_factor

- ai_focus_defense_factor

- ai_focus_military_advancements_factor

- ai_focus_military_equipment_factor

- ai_focus_naval_air_factor

- ai_focus_naval_factor

- ai_focus_peaceful_factor

- ai_focus_war_production_factor

- ai_get_ally_desire_factor

- ai_join_ally_desire_factor

- ai_license_acceptance

### Modifiers for scope air

- ace_effectiveness_factor

- air_accidents

- air_accidents_factor

- air_ace_bonuses_factor

- air_ace_generation_chance_factor

- air_advisor_cost_factor

- air_agility_factor

- air_attack_factor

- air_bombing_targetting

- air_carrier_night_penalty_reduction_factor

- air_cas_efficiency

- air_cas_present_factor

- air_close_air_support_org_damage_factor

- air_defence_factor

- air_detection

- air_escort_efficiency

- air_fuel_consumption_factor

- air_home_defence_factor

- air_intercept_efficiency

- air_interception_detect_factor

- air_invasion_division_cap

- air_invasion_preparation

- air_manpower_requirement_factor

- air_maximum_speed_factor

- air_mission_efficiency

- air_mission_xp_gain_factor

- air_nav_efficiency

- air_night_penalty

- air_power_projection_factor

- air_range_factor

- air_strategic_bomber_bombing_factor

- air_strategic_bomber_defence_factor

- air_strategic_bomber_night_penalty

- air_superiority_detect_factor

- air_superiority_efficiency

- air_training_xp_gain_factor

- air_untrained_pilots_penalty_factor

- air_weather_penalty

- air_wing_xp_loss_when_killed_factor

- army_bonus_air_superiority_factor

- carrier_night_traffic

- enemy_army_bonus_air_superiority_factor

- experience_gain_air

- experience_gain_air_factor

- ground_attack

- ground_attack_factor

- mines_planting_by_air_factor

- mines_sweeping_by_air_factor

- naval_strike_agility_factor

- naval_strike_attack_factor

- naval_strike_targetting_factor

- navy_weather_penalty

- strategic_bomb_visibility

### Modifiers for scope army

- <Trait>_xp_gain_factor

- acclimatization_cold_climate_gain_factor

- acclimatization_hot_climate_gain_factor

- air_superiority_bonus_in_combat

- armor_factor

- army_advisor_cost_factor

- army_armor_attack_factor

- army_armor_defence_factor

- army_armor_speed_factor

- army_artillery_attack_factor

- army_artillery_defence_factor

- army_attack_against_major_factor

- army_attack_against_minor_factor

- army_attack_factor

- army_attack_speed_factor

- army_breakthrough_against_major_factor

- army_breakthrough_against_minor_factor

- army_claim_attack_factor

- army_claim_defence_factor

- army_core_attack_factor

- army_core_defence_factor

- army_defence_against_major_factor

- army_defence_against_minor_factor

- army_defence_factor

- army_experience_from_volunteers

- army_fuel_capacity_factor

- army_fuel_consumption_factor

- army_infantry_attack_factor

- army_infantry_defence_factor

- army_morale

- army_morale_factor

- army_non_core_attack_factor

- army_non_core_defence_factor

- army_org

- army_org_factor

- army_org_regain

- army_retreat_speed_factor

- army_speed_factor

- army_speed_factor_for_controller

- army_strength_factor

- assign_army_leader_cp_cost

- attack_bonus_against

- attack_bonus_against_cores

- attrition

- attrition_for_controller

- breakthrough_bonus_against

- breakthrough_factor

- cannot_retreat_while_attacking

- cannot_retreat_while_defending

- cas_damage_reduction

- casualty_trickleback

- cavalry_attack_factor

- cavalry_defence_factor

- combat_entrenchment

- combat_width_factor

- command_abilities_cost_factor

- command_power_gain

- command_power_gain_mult

- coordination_bonus

- defence

- defense_bonus_against

- dig_in_speed

- dig_in_speed_factor

- disable_strategic_redeployment

- disable_strategic_redeployment_for_controller

- dont_lose_dig_in_on_attack

- enemy_army_speed_factor

- enemy_attrition

- experience_gain_army

- experience_gain_army_factor

- experience_gain_army_unit_factor

- extra_marine_supply_grace

- extra_paratrooper_supply_grace

- female_random_army_leader_chance

- heat_attrition

- heat_attrition_factor

- land_night_attack

- local_org_regain

- marines_special_forces_contribution_factor

- max_command_power

- max_command_power_mult

- max_commander_army_size

- max_dig_in

- max_dig_in_factor

- max_planning

- max_planning_factor

- max_training

- mechanized_attack_factor

- mechanized_defence_factor

- modifier_army_sub_unit_armored_car_attack_factor

- modifier_army_sub_unit_armored_car_defence_factor

- modifier_army_sub_unit_armored_car_max_org_factor

- modifier_army_sub_unit_armored_car_recon_attack_factor

- modifier_army_sub_unit_armored_car_recon_defence_factor

- modifier_army_sub_unit_armored_car_recon_max_org_factor

- modifier_army_sub_unit_armored_car_recon_speed_factor

- modifier_army_sub_unit_armored_car_speed_factor

- modifier_army_sub_unit_blackshirt_assault_battalion_attack_factor

- modifier_army_sub_unit_blackshirt_assault_battalion_defence_factor

- modifier_army_sub_unit_blackshirt_assault_battalion_max_org_factor

- modifier_army_sub_unit_blackshirt_assault_battalion_speed_factor

- modifier_army_sub_unit_camelry_attack_factor

- modifier_army_sub_unit_camelry_defence_factor

- modifier_army_sub_unit_camelry_speed_factor

- modifier_army_sub_unit_category_rocket_artillery_attack_factor

- modifier_army_sub_unit_category_special_forces_max_org_factor

- modifier_army_sub_unit_cavalry_attack_factor

- modifier_army_sub_unit_cavalry_defence_factor

- modifier_army_sub_unit_cavalry_speed_factor

- modifier_army_sub_unit_infantry_attack_factor

- modifier_army_sub_unit_infantry_defence_factor

- modifier_army_sub_unit_infantry_speed_factor

- modifier_army_sub_unit_irregular_infantry_attack_factor

- modifier_army_sub_unit_irregular_infantry_defence_factor

- modifier_army_sub_unit_irregular_infantry_max_org_factor

- modifier_army_sub_unit_irregular_infantry_speed_factor

- modifier_army_sub_unit_light_tank_recon_attack_factor

- modifier_army_sub_unit_light_tank_recon_defence_factor

- modifier_army_sub_unit_light_tank_recon_max_org_factor

- modifier_army_sub_unit_light_tank_recon_speed_factor

- modifier_army_sub_unit_long_range_patrol_support_attack_factor

- modifier_army_sub_unit_long_range_patrol_support_defence_factor

- modifier_army_sub_unit_marine_attack_factor

- modifier_army_sub_unit_marine_defence_factor

- modifier_army_sub_unit_marine_max_org_factor

- modifier_army_sub_unit_marine_speed_factor

- modifier_army_sub_unit_military_police_attack_factor

- modifier_army_sub_unit_military_police_defence_factor

- modifier_army_sub_unit_military_police_max_org_factor

- modifier_army_sub_unit_military_police_speed_factor

- modifier_army_sub_unit_militia_attack_factor

- modifier_army_sub_unit_militia_defence_factor

- modifier_army_sub_unit_militia_max_org_factor

- modifier_army_sub_unit_militia_org_recovery_cap_factor

- modifier_army_sub_unit_militia_speed_factor

- modifier_army_sub_unit_mountaineers_attack_factor

- modifier_army_sub_unit_mountaineers_defence_factor

- modifier_army_sub_unit_mountaineers_max_org_factor

- modifier_army_sub_unit_mountaineers_speed_factor

- modifier_army_sub_unit_paratrooper_attack_factor

- modifier_army_sub_unit_paratrooper_defence_factor

- modifier_army_sub_unit_paratrooper_max_org_factor

- modifier_army_sub_unit_paratrooper_speed_factor

- module_<EquipmentModule>_design_cost_factor

- motorized_attack_factor

- motorized_defence_factor

- mountaineers_special_forces_contribution_factor

- naval_invasion_planning_bonus_speed

- no_supply_grace

- offence

- org_damage_multiplier

- org_loss_at_low_org_factor

- org_loss_when_moving

- out_of_supply_factor

- paratroopers_special_forces_contribution_factor

- planning_decay_rate_factor

- planning_speed

- pocket_penalty

- rangers_special_forces_contribution_factor

- recon_factor

- recon_factor_while_entrenched

- river_crossing_factor_against

- rocket_attack_factor

- shore_bombardment_bonus

- special_forces_attack_factor

- special_forces_cap

- special_forces_cap_flat

- special_forces_defence_factor

- special_forces_min

- special_forces_no_supply_grace

- special_forces_out_of_supply_factor

- special_forces_training_time_factor

- str_damage_multiplier

- supply_combat_penalties_on_core_factor

- supply_consumption_factor

- terrain_penalty_reduction

- terrain_trait_xp_gain_factor

- training_time_army

- training_time_army_factor

- training_time_factor

- trait_<Trait>_xp_gain_factor

- unit_<Unit>_design_cost_factor

- unit_upkeep_attrition_factor

- war_support_reduction_on_damage

- winter_attrition

- winter_attrition_factor

### Modifiers for scope autonomy

- autonomy_gain

- autonomy_gain_global_factor

- autonomy_gain_ll_to_overlord

- autonomy_gain_ll_to_overlord_factor

- autonomy_gain_ll_to_subject

- autonomy_gain_ll_to_subject_factor

- autonomy_gain_trade

- autonomy_gain_trade_factor

- autonomy_gain_warscore

- autonomy_gain_warscore_factor

- autonomy_manpower_share

- autonomy_manpower_share_from_subjects

- can_master_build_for_us

- cic_to_overlord_factor

- extra_trade_to_overlord_factor

- license_subject_master_purchase_cost

- master_build_autonomy_factor

- mic_to_overlord_factor

- overlord_trade_cost_factor

- resources_to_overlord_factor

- subjects_autonomy_gain

### Modifiers for scope character

- scientist_breakthrough_bonus_factor

- scientist_research_bonus_factor

- scientist_xp_gain_factor

### Modifiers for scope country

- <Building>_max_level_terrain_limit

- <Building>_max_level_terrain_limit

- <CombatTactic>_preferred_weight_factor

- <Doctrine>_mastery_gain_factor

- <Doctrine>_mastery_gain_factor

- <Doctrine>_mastery_gain_factor

- <Doctrine>_track_mastery_gain_factor

- <Equipment>_design_cost_factor

- <IdeaCategory>_category_type_cost_factor

- <IdeaGroup>_cost_factor

- <ModifierStat>_factor

- <ModifierStatValue>_value_factor

- <SpecialProject>_speed_factor

- <Technology>_cost_factor

- <Trait>_xp_gain_factor

- additional_brigade_column_size

- agency_upgrade_time

- air_doctrine_cost_factor

- air_equipment_upgrade_xp_cost

- air_invasion_plan_cap

- air_invasion_prep_days

- air_volunteer_cap

- airforce_intel_to_others

- annex_subject_cost_factor

- army_intel_to_others

- assign_army_leader_cp_cost

- assign_navy_leader_cp_cost

- automatic_grant_medal_chance

- base_fuel_gain

- base_fuel_gain_factor

- can_guarantee_other_ideologies

- choose_preferred_tactics_cost

- cic_construction_boost

- cic_construction_boost_factor

- cic_to_target_factor

- civil_war_involvement_tension

- civilian_factory_use

- civilian_intel_to_others

- coastal_bunker_effectiveness_factor

- command_abilities_cost_factor

- command_power_gain

- command_power_gain_mult

- compliance_gain

- compliance_growth

- compliance_growth_on_our_occupied_states

- conscription

- conscription_factor

- consumer_goods_expected_value

- consumer_goods_factor

- conversion_cost_civ_to_mil_factor

- conversion_cost_mil_to_civ_factor

- country_resource_<Resource>

- country_resource_cost_<Resource>

- critical_receive_chance

- decryption

- decryption_factor

- defensive_war_stability_factor

- disabled_ideas

- embargo_cost_factor

- embargo_threshold_factor

- encryption

- encryption_factor

- enemy_declare_war_tension

- enemy_justify_war_goal_time

- enemy_operative_capture_chance_factor

- enemy_operative_detection_chance

- enemy_operative_detection_chance_factor

- enemy_operative_detection_chance_factor_over_occupied_tag

- enemy_operative_detection_chance_over_occupied_tag

- enemy_operative_forced_into_hiding_time_factor

- enemy_operative_harmed_time_factor

- enemy_operative_intel_extraction_rate

- enemy_spy_negative_status_factor

- energy_gain_factor

- energy_scale_per_trade_factory_export_factor

- equipment_capture

- equipment_capture_factor

- equipment_conversion_speed

- equipment_upgrade_xp_cost

- exiled_government_weekly_manpower

- experience_gain_<Unit>_combat_factor

- experience_gain_<Unit>_mission_factor

- experience_gain_<Unit>_training_factor

- experience_loss_factor

- extra_trade_to_target_factor

- faction_trade_opinion_factor

- factory_energy_consumption

- female_divisional_commander_chance

- female_random_admiral_chance

- female_random_army_leader_chance

- female_random_country_leader_chance

- female_random_operative_chance

- female_random_scientist_chance

- field_officer_promotion_penalty

- floating_harbor_duration

- floating_harbor_range

- floating_harbor_supply

- forced_surrender_limit

- foreign_subversive_activites

- fuel_cost

- fuel_gain

- fuel_gain_factor

- fuel_gain_factor_from_states

- fuel_gain_from_states

- generate_wargoal_tension

- generate_wargoal_tension_against

- global_building_slots

- global_building_slots_factor

- grant_medal_cost_factor

- guarantee_cost

- guarantee_tension

- improve_relations_maintain_cost_factor

- industrial_capacity_dockyard

- industrial_capacity_dockyard_powered

- industrial_capacity_factory

- industrial_capacity_factory_powered

- industry_air_damage_factor

- industry_free_repair_factor

- industry_repair_factor

- initiative_factor

- intel_from_combat_factor

- intel_network_gain

- intel_network_gain_factor

- join_faction_tension

- justify_war_goal_time

- justify_war_goal_when_in_major_war_time

- land_bunker_effectiveness_factor

- land_doctrine_cost_factor

- land_equipment_upgrade_xp_cost

- land_reinforce_rate

- lend_lease_tension

- lend_lease_tension_with_overlord

- license_air_purchase_cost

- license_anti_tank_eq_cost_factor

- license_anti_tank_eq_production_speed_factor

- license_anti_tank_eq_tech_difference_speed_factor

- license_armor_purchase_cost

- license_artillery_eq_cost_factor

- license_artillery_eq_production_speed_factor

- license_artillery_eq_tech_difference_speed_factor

- license_infantry_eq_cost_factor

- license_infantry_eq_production_speed_factor

- license_infantry_eq_tech_difference_speed_factor

- license_infantry_purchase_cost

- license_light_tank_eq_cost_factor

- license_light_tank_eq_production_speed_factor

- license_light_tank_eq_tech_difference_speed_factor

- license_naval_purchase_cost

- license_production_speed

- license_purchase_cost

- license_tech_difference_speed

- line_change_production_efficiency_factor

- local_resources_<Resource>_factor

- max_command_power

- max_command_power_mult

- max_fuel

- max_fuel_building

- max_fuel_factor

- max_surrender_limit_offset

- mic_to_target_factor

- min_export

- minimum_training_level

- module_<EquipmentModule>_design_cost_factor

- monthly_population

- naval_doctrine_cost_factor

- naval_equipment_upgrade_xp_cost

- naval_invasion_plan_cap

- naval_invasion_prep_days

- navy_intel_to_others

- no_compliance_gain

- nuclear_production

- nuclear_production_factor

- offensive_war_stability_factor

- opinion_gain_monthly

- opinion_gain_monthly_factor

- opinion_gain_monthly_same_ideology

- opinion_gain_monthly_same_ideology_factor

- out_of_power_impact_factor

- own_operative_capture_chance_factor

- own_operative_detection_chance

- own_operative_detection_chance_factor

- own_operative_forced_into_hiding_time_factor

- own_operative_harmed_time_factor

- own_operative_intel_extraction_rate

- paradrop_organization_factor

- paratrooper_aa_defense

- paratrooper_weight_factor

- party_popularity_stability_factor

- political_power_cost

- political_power_factor

- political_power_gain

- power_balance_daily

- power_balance_weekly

- production_cost_<Building>_factor

- production_factory_efficiency_gain_factor

- production_factory_max_efficiency_factor

- production_factory_start_efficiency_factor

- production_lack_of_resource_penalty_factor

- production_oil_factor

- production_speed_<Building>_factor

- production_speed_buildings_factor

- production_speed_buildings_powered_factor

- production_speed_facility_factor

- railway_gun_bombardment_factor

- refit_ic_cost

- refit_speed

- repair_speed_<Building>_factor

- repair_speed_factor

- request_lease_tension

- required_garrison_factor

- research_sharing_per_country_bonus

- research_sharing_per_country_bonus_factor

- research_speed_factor

- resistance_activity

- resistance_damage_to_garrison

- resistance_damage_to_garrison_on_our_occupied_states

- resistance_decay

- resistance_decay_on_our_occupied_states

- resistance_garrison_penetration_chance

- resistance_growth

- resistance_growth_on_our_occupied_states

- resistance_target

- resistance_target_on_our_occupied_states

- resource_trade_cost_bonus_per_factory

- screening_without_screens

- send_volunteer_divisions_required

- send_volunteer_factor

- send_volunteer_size

- send_volunteers_tension

- shore_bombardment_collateral_damage_factor

- special_forces_doctrine_cost_factor

- special_project_facility_supply_consumption_factor

- special_project_speed_factor

- stability_factor

- stability_weekly

- stability_weekly_factor

- starting_compliance

- subversive_activites_upkeep

- supply_factor

- supply_node_range

- surrender_limit

- tech_air_damage_factor

- terrain_trait_xp_gain_factor

- thermonuclear_production

- thermonuclear_production_factor

- trade_cost_for_target_factor

- trade_opinion_factor

- trait_<Trait>_xp_gain_factor

- truck_attrition

- truck_attrition_factor

- underway_replenishment_convoy_cost

- underway_replenishment_range

- unit_<Unit>_design_cost_factor

- unit_leader_as_advisor_cp_cost_factor

- unit_medal_effectiveness

- war_stability_factor

- war_support_factor

- war_support_weekly

- war_support_weekly_factor

- weekly_bombing_war_support

- weekly_casualties_war_support

- weekly_convoys_war_support

- weekly_manpower

### Modifiers for scope defensive

- armor_factor

- army_armor_defence_factor

- army_artillery_defence_factor

- army_breakthrough_against_major_factor

- army_breakthrough_against_minor_factor

- army_claim_defence_factor

- army_core_defence_factor

- army_defence_against_major_factor

- army_defence_against_minor_factor

- army_defence_factor

- army_infantry_defence_factor

- army_morale

- army_morale_factor

- army_non_core_defence_factor

- army_org

- army_org_factor

- army_retreat_speed_factor

- attrition

- attrition_for_controller

- cannot_retreat_while_defending

- cavalry_defence_factor

- combat_entrenchment

- convoy_escort_efficiency

- convoy_retreat_speed

- defence

- dig_in_speed

- dig_in_speed_factor

- dont_lose_dig_in_on_attack

- encryption

- encryption_factor

- enemy_attrition

- guarantee_tension

- local_intel_to_enemies

- max_dig_in

- max_dig_in_factor

- mechanized_defence_factor

- motorized_defence_factor

- naval_retreat_chance

- naval_retreat_chance_after_initial_combat

- naval_retreat_speed

- naval_retreat_speed_after_initial_combat

- naval_supply_consumption_factor

- naval_torpedo_damage_reduction_factor

- naval_torpedo_enemy_critical_chance_factor

- navy_capital_ship_defence_factor

- navy_capital_ship_defence_factor_against

- navy_screen_defence_factor

- navy_screen_defence_factor_against

- navy_submarine_defence_factor

- navy_submarine_defence_factor_against

- navy_submarine_detection_factor

- org_damage_multiplier

- puppet_cost_factor

- recon_factor

- recon_factor_while_entrenched

- send_volunteers_tension

- special_forces_defence_factor

- static_anti_air_damage_factor

- static_anti_air_hit_chance_factor

- str_damage_multiplier

- sub_retreat_speed

- supply_consumption_factor

- terrain_penalty_reduction

- war_support_reduction_on_damage

### Modifiers for scope faction

- faction_influence_contribution_factor

- faction_influence_war_score_factor

- faction_subject_contribution_gain

### Modifiers for scope government_in_exile

- dockyard_donations

- exile_manpower_factor

- industrial_factory_donations

- legitimacy_daily

- legitimacy_gain_factor

- military_factory_donations

- targeted_legitimacy_daily

### Modifiers for scope intelligence_agency

- <Operation>_cost

- <Operation>_outcome

- <Operation>_risk

- airforce_intel_decryption_bonus

- airforce_intel_factor

- army_intel_decryption_bonus

- army_intel_factor

- boost_ideology_mission_factor

- boost_resistance_factor

- civilian_intel_decryption_bonus

- civilian_intel_factor

- commando_trait_chance_factor

- control_trade_mission_factor

- crypto_department_enabled

- crypto_strength

- decryption_power

- decryption_power_factor

- defense_impact_on_blueprint_stealing

- diplomatic_pressure_mission_factor

- enemy_operative_recruitment_chance

- female_random_operative_chance

- intel_from_operatives_factor

- intel_network_gain

- intel_network_gain_factor

- intelligence_agency_defense

- intelligence_operation_speed

- navy_intel_decryption_bonus

- navy_intel_factor

- new_operative_slot_bonus

- occupied_operative_recruitment_chance

- operation_cost

- operation_infiltrate_outcome

- operation_outcome

- operative_death_on_capture_chance

- operative_slot

- propaganda_mission_factor

- root_out_resistance_effectiveness_factor

- target_sabotage_factor

### Modifiers for scope military_advancements

- experience_gain_army

- experience_gain_army_factor

- experience_gain_army_unit

- experience_gain_army_unit_factor

- experience_gain_factor

- experience_gain_navy

- experience_gain_navy_factor

- experience_gain_navy_unit

- experience_gain_navy_unit_factor

- research_speed_factor

### Modifiers for scope naval

- <Trait>_xp_gain_factor

- amphibious_invasion

- amphibious_invasion_against

- amphibious_invasion_defence

- assign_navy_leader_cp_cost

- carrier_capacity_penalty_reduction

- carrier_sortie_hours_delay

- carrier_traffic

- convoy_escort_efficiency

- convoy_raiding_efficiency_factor

- convoy_retreat_speed

- critical_receive_chance

- experience_gain_<Unit>_combat_factor

- experience_gain_<Unit>_mission_factor

- experience_gain_<Unit>_training_factor

- experience_gain_navy

- experience_gain_navy_factor

- experience_gain_navy_unit

- experience_gain_navy_unit_factor

- female_random_admiral_chance

- fighter_sortie_efficiency

- headquarters_experience_gain_factor

- invasion_preparation

- invasion_preparation_against

- max_organisation

- mines_planting_by_fleets_factor

- mines_sweeping_by_fleets_factor

- module_<EquipmentModule>_design_cost_factor

- naval_accidents_chance

- naval_attrition

- naval_commando_raid_distance

- naval_coordination

- naval_critical_effect_factor

- naval_critical_score_chance_factor

- naval_critical_score_chance_factor_against

- naval_damage_factor

- naval_defense_factor

- naval_detection

- naval_enemy_fleet_size_ratio_penalty_factor

- naval_enemy_positioning_in_initial_attack

- naval_enemy_retreat_chance

- naval_has_potf_in_combat_attack

- naval_has_potf_in_combat_defense

- naval_heavy_gun_hit_chance_factor

- naval_hit_chance

- naval_hit_chance_against

- naval_invasion_capacity

- naval_invasion_division_cap

- naval_invasion_penalty

- naval_light_gun_hit_chance_factor

- naval_mine_hit_chance

- naval_mines_damage_factor

- naval_mines_effect_reduction

- naval_mission_xp_factor

- naval_morale

- naval_morale_factor

- naval_night_attack

- naval_retreat_chance

- naval_retreat_chance_after_initial_combat

- naval_retreat_speed

- naval_retreat_speed_after_initial_combat

- naval_ship_recovery_chance

- naval_ship_recovery_chance_factor

- naval_speed_factor

- naval_strike

- naval_supply_consumption_factor

- naval_torpedo_cooldown_factor

- naval_torpedo_damage_reduction_factor

- naval_torpedo_enemy_critical_chance_factor

- naval_torpedo_hit_chance_factor

- naval_torpedo_reveal_chance_factor

- naval_torpedo_screen_penetration_factor

- navy_advisor_cost_factor

- navy_anti_air_attack

- navy_anti_air_attack_factor

- navy_capital_ship_attack_factor

- navy_capital_ship_attack_factor_against

- navy_capital_ship_defence_factor

- navy_capital_ship_defence_factor_against

- navy_carrier_air_agility_factor

- navy_carrier_air_attack_factor

- navy_carrier_air_targetting_factor

- navy_casualty_on_hit

- navy_casualty_on_sink

- navy_fuel_consumption_factor

- navy_max_range

- navy_max_range_factor

- navy_org

- navy_org_factor

- navy_screen_attack_factor

- navy_screen_attack_factor_against

- navy_screen_defence_factor

- navy_screen_defence_factor_against

- navy_submarine_attack_factor

- navy_submarine_attack_factor_against

- navy_submarine_defence_factor

- navy_submarine_defence_factor_against

- navy_submarine_detection_factor

- navy_visibility

- night_spotting_chance

- port_strike

- positioning

- production_cost_max_<NavalEquipment>

- repair_speed_factor

- screening_efficiency

- screening_without_screens

- ships_at_battle_start

- sortie_efficiency

- spotting_chance

- spotting_chance_against

- strike_force_movement_org_loss

- sub_retreat_speed

- submarine_attack

- terrain_trait_xp_gain_factor

- trait_<Trait>_xp_gain_factor

- transport_capacity

- unit_<Unit>_design_cost_factor

### Modifiers for scope peace

- annex_cost_factor

- peace_score_ratio_transferred_to_overlord

- peace_score_ratio_transferred_to_players

- puppet_cost_factor

### Modifiers for scope politics

- <Ideology>_acceptance

- <Ideology>_drift

- <Ideology>_drift_from_guarantees

- drift_defence_factor

- embargo_cost_factor

- embargo_threshold_factor

- guarantee_cost

- master_ideology_drift

### Modifiers for scope scientist

- female_random_scientist_chance

### Modifiers for scope state

- <ModifierStat>_factor

- <ModifierStatValue>_value_factor

- <SpecialProject>_speed_factor

- army_speed_factor_for_controller

- coastal_bunker_effectiveness_factor

- compliance_gain

- compliance_growth

- compliance_growth_on_our_occupied_states

- disable_strategic_redeployment

- disable_strategic_redeployment_for_controller

- enemy_army_speed_factor

- enemy_attrition

- enemy_intel_network_gain_factor_over_occupied_tag

- enemy_local_supplies

- enemy_spy_negative_status_factor

- enemy_truck_attrition_factor

- equipment_capture_factor_for_controller

- equipment_capture_for_controller

- intel_network_gain

- intel_network_gain_factor

- land_bunker_effectiveness_factor

- local_building_slots

- local_building_slots_factor

- local_factories

- local_factory_energy_consumption

- local_factory_energy_consumption_per_infrastructure

- local_factory_sabotage

- local_intel_to_enemies

- local_manpower

- local_non_core_manpower

- local_non_core_supply_impact_factor

- local_resource_gain_efficiency_per_infrastructure

- local_resources

- local_resources_factor

- local_supplies

- local_supplies_for_controller

- mobilization_speed

- no_compliance_gain

- non_core_manpower

- recruitable_population

- recruitable_population_factor

- required_garrison_factor

- resistance_activity

- resistance_damage_to_garrison

- resistance_damage_to_garrison_on_our_occupied_states

- resistance_decay

- resistance_decay_on_our_occupied_states

- resistance_garrison_penetration_chance

- resistance_growth

- resistance_growth_on_our_occupied_states

- resistance_target

- resistance_target_on_our_occupied_states

- starting_compliance

- state_<Building>_max_level_terrain_limit

- state_<Building>_max_level_terrain_limit

- state_production_speed_<Building>_factor

- state_production_speed_buildings_factor

- state_production_speed_facility_factor

- state_repair_speed_<Building>_factor

- state_resource_<Resource>

- state_resource_cost_<Resource>

- state_resources_<Resource>_factor

- state_resources_factor

- supply_factor

- temporary_state_resource_<Resource>

- truck_attrition

- truck_attrition_factor

### Modifiers for scope unit_leader

- air_invasion_preparation

- amphibious_invasion

- amphibious_invasion_defence

- army_leader_cost_factor

- army_leader_start_attack_level

- army_leader_start_defense_level

- army_leader_start_level

- army_leader_start_logistics_level

- army_leader_start_planning_level

- cannot_use_abilities

- carrier_capacity_penalty_reduction

- carrier_sortie_hours_delay

- carrier_traffic

- convoy_escort_efficiency

- convoy_raiding_efficiency_factor

- convoy_retreat_speed

- critical_receive_chance

- enemy_operative_capture_chance_factor

- enemy_operative_detection_chance

- enemy_operative_detection_chance_factor

- enemy_operative_detection_chance_factor_over_occupied_tag

- enemy_operative_detection_chance_over_occupied_tag

- enemy_operative_forced_into_hiding_time_factor

- enemy_operative_harmed_time_factor

- enemy_operative_intel_extraction_rate

- exiled_divisions_attack_factor

- exiled_divisions_defense_factor

- experience_gain_factor

- experience_gain_navy

- experience_gain_navy_factor

- experience_gain_navy_unit

- experience_gain_navy_unit_factor

- fighter_sortie_efficiency

- fortification_collateral_chance

- fortification_damage

- initiative_factor

- intel_network_gain

- intel_network_gain_factor

- invasion_preparation

- max_army_group_size

- military_leader_cost_factor

- naval_coordination

- naval_critical_effect_factor

- naval_critical_score_chance_factor

- naval_critical_score_chance_factor_against

- naval_damage_factor

- naval_defense_factor

- naval_detection

- naval_enemy_fleet_size_ratio_penalty_factor

- naval_enemy_positioning_in_initial_attack

- naval_enemy_retreat_chance

- naval_has_potf_in_combat_attack

- naval_has_potf_in_combat_defense

- naval_heavy_gun_hit_chance_factor

- naval_hit_chance

- naval_invasion_penalty

- naval_invasion_prep_speed

- naval_light_gun_hit_chance_factor

- naval_morale

- naval_morale_factor

- naval_retreat_chance

- naval_retreat_chance_after_initial_combat

- naval_retreat_speed

- naval_retreat_speed_after_initial_combat

- naval_speed_factor

- naval_strike

- naval_torpedo_cooldown_factor

- naval_torpedo_damage_reduction_factor

- naval_torpedo_enemy_critical_chance_factor

- naval_torpedo_hit_chance_factor

- naval_torpedo_reveal_chance_factor

- naval_torpedo_screen_penetration_factor

- navy_anti_air_attack

- navy_anti_air_attack_factor

- navy_capital_ship_attack_factor

- navy_capital_ship_defence_factor

- navy_carrier_air_agility_factor

- navy_carrier_air_attack_factor

- navy_carrier_air_targetting_factor

- navy_leader_cost_factor

- navy_leader_start_attack_level

- navy_leader_start_coordination_level

- navy_leader_start_defense_level

- navy_leader_start_level

- navy_leader_start_maneuvering_level

- navy_max_range

- navy_max_range_factor

- navy_org

- navy_org_factor

- navy_screen_attack_factor

- navy_screen_defence_factor

- navy_submarine_attack_factor

- navy_submarine_defence_factor

- navy_submarine_detection_factor

- own_exiled_divisions_attack_factor

- own_exiled_divisions_defense_factor

- own_operative_capture_chance_factor

- own_operative_detection_chance

- own_operative_detection_chance_factor

- own_operative_forced_into_hiding_time_factor

- own_operative_harmed_time_factor

- own_operative_intel_extraction_rate

- paradrop_organization_factor

- paratrooper_aa_defense

- paratrooper_weight_factor

- port_strike

- positioning

- promote_cost_factor

- reassignment_duration_factor

- river_crossing_factor

- screening_efficiency

- ships_at_battle_start

- sickness_chance

- skill_bonus_factor

- sortie_efficiency

- spotting_chance

- strike_force_movement_org_loss

- sub_retreat_speed

- submarine_attack

- unit_leader_as_advisor_cp_cost_factor

- wounded_chance_factor

### Modifiers for scope war_production

- cic_construction_boost

- cic_construction_boost_factor

- civilian_factory_use

- conscription

- conscription_factor

- consumer_goods_expected_value

- consumer_goods_factor

- conversion_cost_civ_to_mil_factor

- conversion_cost_mil_to_civ_factor

- enemy_local_supplies

- equipment_conversion_speed

- exiled_government_weekly_manpower

- faction_trade_opinion_factor

- global_building_slots

- global_building_slots_factor

- industrial_capacity_dockyard

- industrial_capacity_dockyard_powered

- industrial_capacity_factory

- industrial_capacity_factory_powered

- industry_air_damage_factor

- industry_free_repair_factor

- industry_repair_factor

- land_reinforce_rate

- line_change_production_efficiency_factor

- local_building_slots

- local_building_slots_factor

- local_factories

- local_manpower

- local_non_core_manpower

- local_resources

- local_resources_factor

- local_supplies

- local_supplies_for_controller

- military_industrial_organization_design_team_assign_cost

- military_industrial_organization_design_team_change_cost

- military_industrial_organization_funds_gain

- military_industrial_organization_industrial_manufacturer_assign_cost

- military_industrial_organization_policy_cooldown

- military_industrial_organization_policy_cost

- military_industrial_organization_research_bonus

- military_industrial_organization_size_up_requirement

- military_industrial_organization_task_capacity

- min_export

- minimum_training_level

- mobilization_speed

- monthly_population

- non_core_manpower

- out_of_power_impact_factor

- production_factory_efficiency_gain_factor

- production_factory_max_efficiency_factor

- production_factory_start_efficiency_factor

- production_lack_of_resource_penalty_factor

- production_oil_factor

- production_speed_buildings_factor

- production_speed_buildings_powered_factor

- special_forces_training_time_factor

- state_production_speed_buildings_factor

- state_resources_factor

- tech_air_damage_factor

- trade_opinion_factor

- training_time_army

- training_time_army_factor

- weekly_manpower

### <Building>_max_level_terrain_limit

### <Building>_max_level_terrain_limit

-

Description: Maximum allowed building level for specific terrain.

-

Number with 0 decimal places

-

Categories: country

-

Modified types

### <CombatTactic>_preferred_weight_factor

### <Doctrine>_mastery_gain_factor

-

Description: Mastery gain bonus factor.

-

Number with 0 decimal places

-

Categories: country

-

Modified types: air, land, naval, special_forces

### <Doctrine>_mastery_gain_factor

### <Doctrine>_mastery_gain_factor

-

Description: Mastery gain bonus factor.

-

Number with 0 decimal places

-

Categories: country

-

Modified types: grand_battleplan, mass_assault, new_base_strike, new_battlefield_support, new_convoy_raiding, new_fleet_in_being, new_mobile_warfare, new_operational_integrity, new_strategic_destruction, special_forces_quality, special_forces_quantity, superior_firepower

### <Doctrine>_track_mastery_gain_factor

-

Description: Mastery gain bonus factor.

-

Number with 0 decimal places

-

Categories: country

-

Modified types: armor, capital_ships, carriers, combat_support, fighter_aircraft, heavy_aircraft, infantry, medium_aircraft, operations, screens, special_forces_first, special_forces_second, strike_aircraft, submarines

### <Equipment>_design_cost_factor

### <IdeaCategory>_category_type_cost_factor

-

Description: Idea category type cost factor.

-

Number with 0 decimal places

-

Categories: country

-

Modified types: air_spirit, army_spirit, navy_spirit

### <IdeaGroup>_cost_factor

-

Description: Idea group cost factor.

-

Number with 0 decimal places

-

Categories: country

-

Modified types: academy_spirit, air_chief, air_force_academy_spirit, air_force_command_spirit, air_force_spirit, aircraft_manufacturer, army_chief, army_spirit, country, division_command_spirit, economy, hidden_ideas, high_command, industrial_concern, materiel_manufacturer, mobilization_laws, naval_academy_spirit, naval_command_spirit, naval_manufacturer, navy_chief, navy_spirit, political_advisor, tank_manufacturer, theorist, trade_laws

### <Ideology>_acceptance

-

Description: Ideology acceptance.

-

Number with 0 decimal places

-

Categories: politics

-

Modified types: communism, democratic, fascism, neutrality

### <Ideology>_drift

-

Description: Ideology drift.

-

Number with 2 decimal places

-

Categories: politics

-

Modified types: communism, democratic, fascism, neutrality

### <Ideology>_drift_from_guarantees

-

Description: Ideology drift guarantees

-

Number with 2 decimal places

-

Categories: politics

-

Modified types: communism, democratic, fascism, neutrality

### <ModifierStat>_factor

-

Description: Modifier stat factors

-

Number with 0 decimal places

-

Categories: country, state

-

Modified types: naval_general_support, naval_repair_support

### <ModifierStatValue>_value_factor

-

Description: Modifier stat value factors

-

Number with 0 decimal places

-

Categories: country, state

-

Modified types: naval_general_support, naval_repair_support

### <Operation>_cost

### <Operation>_outcome

### <Operation>_risk

### <SpecialProject>_speed_factor

### <Technology>_cost_factor

-

Description: Technology cost factor.

-

Number with 0 decimal places

-

Categories: country

-

Modified types: cat_air_bombs, cat_air_engine, cat_air_guns, cat_anti_air, cat_anti_tank, cat_armored_cars, cat_base_strike, cat_battlefield_support, cat_deep_battle, cat_fleet_in_being, cat_fortification, cat_grand_battle_plan, cat_heavy_armor, cat_heavy_fighter, cat_light_armor, cat_marines_doctrine, cat_maritime_patrol, cat_mass_assault, cat_mass_mobilization, cat_mechanized_equipment, cat_medium_armor, cat_mobile_warfare, cat_mountaineers_doctrine, cat_operational_integrity, cat_paratroopers_doctrine, cat_production, cat_rangers_doctrine, cat_scout_plane, cat_ship_heavy_battery, cat_ship_light_battery, cat_ship_medium_battery, cat_special_forces_generic, cat_strategic_bomber, cat_strategic_destruction, cat_superior_firepower, cat_synth_oil, cat_synth_rubber, cat_torpedoes, cat_trade_interdiction

### <Trait>_xp_gain_factor

-

Description: Xp gain factor (used if the trait has prefix 'trait_').

-

Number with 2 decimal places

-

Categories: naval, country, army

-

Modified types: trait_BUL_ff_sympathizer, trait_BUL_tsar_loyalist, trait_BUL_zveno_member, trait_GRE_fascist_sympathizer, trait_GRE_marxist_acolyte, trait_GRE_stauch_monarchist, trait_GRE_venezelist_loyalist, trait_HUN_fascist_sympathies, trait_HUN_vitez, trait_JAP_kodoha_sympathizer, trait_SOV_bukharinist, trait_SOV_cowed_by_stalin_army, trait_SOV_cowed_by_stalin_navy, trait_SOV_determined, trait_SOV_foreign_military_advisor, trait_SOV_monarchist_sympathizer, trait_SOV_stalinist, trait_SOV_trotskyist, trait_SPA_carlist_loyalties, trait_SPA_falangist_loyalties, trait_SPA_nationalist_sympathies, trait_SPR_anti_stalinist_loyalties, trait_SPR_republican_loyalties, trait_SPR_stalinist_loyalties, trait_TUR_kemalist_champion, trait_cautious, trait_engineer, trait_mountaineer, trait_reckless

### acclimatization_cold_climate_gain_factor

- Number with 1 decimal places

- Categories: army

### acclimatization_hot_climate_gain_factor

- Number with 1 decimal places

- Categories: army

### ace_effectiveness_factor

- Number with 1 decimal places

- Categories: air

### additional_brigade_column_size

- Number with 0 decimal places

- Categories: country

### agency_upgrade_time

- Number with 1 decimal places

- Categories: country

### ai_badass_factor

- Number with 1 decimal places

- Categories: ai

### ai_call_ally_desire_factor

- Number with 0 decimal places

- Categories: ai

### ai_desired_divisions_factor

- Number with 1 decimal places

- Categories: ai

### ai_focus_aggressive_factor

- Number with 1 decimal places

- Categories: ai

### ai_focus_aviation_factor

- Number with 1 decimal places

- Categories: ai

### ai_focus_defense_factor

- Number with 1 decimal places

- Categories: ai

### ai_focus_military_advancements_factor

- Number with 1 decimal places

- Categories: ai

### ai_focus_military_equipment_factor

- Number with 1 decimal places

- Categories: ai

### ai_focus_naval_air_factor

- Number with 1 decimal places

- Categories: ai

### ai_focus_naval_factor

- Number with 1 decimal places

- Categories: ai

### ai_focus_peaceful_factor

- Number with 1 decimal places

- Categories: ai

### ai_focus_war_production_factor

- Number with 1 decimal places

- Categories: ai

### ai_get_ally_desire_factor

- Number with 0 decimal places

- Categories: ai

### ai_join_ally_desire_factor

- Number with 0 decimal places

- Categories: ai

### ai_license_acceptance

- Number with 0 decimal places

- Categories: ai

### air_accidents

- Number with 1 decimal places

- Categories: air

### air_accidents_factor

- Number with 1 decimal places

- Categories: air

### air_ace_bonuses_factor

- Number with 0 decimal places

- Categories: air

### air_ace_generation_chance_factor

- Number with 2 decimal places

- Categories: air

### air_advisor_cost_factor

- Number with 0 decimal places

- Categories: air

### air_agility_factor

- Number with 0 decimal places

- Categories: air

### air_attack_factor

- Number with 0 decimal places

- Categories: air

### air_bombing_targetting

- Number with 1 decimal places

- Categories: air

### air_carrier_night_penalty_reduction_factor

- Number with 2 decimal places

- Categories: air

### air_cas_efficiency

- Number with 0 decimal places

- Categories: air

### air_cas_present_factor

- Number with 2 decimal places

- Categories: air

### air_close_air_support_org_damage_factor

- Number with 0 decimal places

- Categories: air

### air_defence_factor

- Number with 0 decimal places

- Categories: air

### air_detection

- Number with 1 decimal places

- Categories: air

### air_doctrine_cost_factor

- Number with 2 decimal places

- Categories: country

### air_equipment_upgrade_xp_cost

- Number with 0 decimal places

- Categories: country

### air_escort_efficiency

- Number with 0 decimal places

- Categories: air

### air_fuel_consumption_factor

- Number with 2 decimal places

- Categories: air

### air_home_defence_factor

- Number with 0 decimal places

- Categories: air

### air_intercept_efficiency

- Number with 0 decimal places

- Categories: air

### air_interception_detect_factor

- Number with 2 decimal places

- Categories: air

### air_invasion_division_cap

- Number with 0 decimal places

- Categories: air

### air_invasion_plan_cap

- Number with 0 decimal places

- Categories: country

### air_invasion_prep_days

- Number with 1 decimal places

- Categories: country

### air_invasion_preparation

- Number with 1 decimal places

- Categories: air, unit_leader

### air_manpower_requirement_factor

- Number with 2 decimal places

- Categories: air

### air_maximum_speed_factor

- Number with 0 decimal places

- Categories: air

### air_mission_efficiency

- Number with 1 decimal places

- Categories: air

### air_mission_xp_gain_factor

- Number with 0 decimal places

- Categories: air

### air_nav_efficiency

- Number with 0 decimal places

- Categories: air

### air_night_penalty

- Number with 2 decimal places

- Categories: air

### air_power_projection_factor

- Number with 0 decimal places

- Categories: air

### air_range_factor

- Number with 0 decimal places

- Categories: air

### air_strategic_bomber_bombing_factor

- Number with 1 decimal places

- Categories: air

### air_strategic_bomber_defence_factor

- Number with 2 decimal places

- Categories: air

### air_strategic_bomber_night_penalty

- Number with 2 decimal places

- Categories: air

### air_superiority_bonus_in_combat

- Number with 1 decimal places

- Categories: army

### air_superiority_detect_factor

- Number with 2 decimal places

- Categories: air

### air_superiority_efficiency

- Number with 0 decimal places

- Categories: air

### air_training_xp_gain_factor

- Number with 0 decimal places

- Categories: air

### air_untrained_pilots_penalty_factor

- Number with 0 decimal places

- Categories: air

### air_volunteer_cap

- Number with 0 decimal places

- Categories: country

### air_weather_penalty

- Number with 2 decimal places

- Categories: air

### air_wing_xp_loss_when_killed_factor

- Number with 0 decimal places

- Categories: air

### airforce_intel_decryption_bonus

- Number with 0 decimal places

- Categories: intelligence_agency

### airforce_intel_factor

- Number with 0 decimal places

- Categories: intelligence_agency

### airforce_intel_to_others

- Number with 1 decimal places

- Categories: country

### amphibious_invasion

- Number with 1 decimal places

- Categories: naval, unit_leader

### amphibious_invasion_against

- Number with 1 decimal places

- Categories: naval

### amphibious_invasion_defence

- Number with 0 decimal places

- Categories: naval, unit_leader

### annex_cost_factor

- Number with 1 decimal places

- Categories: peace, aggressive

### annex_subject_cost_factor

- Number with 2 decimal places

- Categories: country

### armor_factor

- Number with 2 decimal places

- Categories: army, defensive

### army_advisor_cost_factor

- Number with 0 decimal places

- Categories: army

### army_armor_attack_factor

- Number with 1 decimal places

- Categories: army, aggressive

### army_armor_defence_factor

- Number with 1 decimal places

- Categories: army, defensive

### army_armor_speed_factor

- Number with 1 decimal places

- Categories: army, aggressive

### army_artillery_attack_factor

- Number with 1 decimal places

- Categories: army, aggressive

### army_artillery_defence_factor

- Number with 1 decimal places

- Categories: army, defensive

### army_attack_against_major_factor

- Number with 1 decimal places

- Categories: army, aggressive

### army_attack_against_minor_factor

- Number with 1 decimal places

- Categories: army, aggressive

### army_attack_factor

- Number with 1 decimal places

- Categories: army, aggressive

### army_attack_speed_factor

- Number with 2 decimal places

- Categories: army

### army_bonus_air_superiority_factor

- Number with 2 decimal places

- Categories: air

### army_breakthrough_against_major_factor

- Number with 1 decimal places

- Categories: army, defensive

### army_breakthrough_against_minor_factor

- Number with 1 decimal places

- Categories: army, defensive

### army_claim_attack_factor

- Number with 1 decimal places

- Categories: army, aggressive

### army_claim_defence_factor

- Number with 1 decimal places

- Categories: army, defensive

### army_core_attack_factor

- Number with 1 decimal places

- Categories: army, aggressive

### army_core_defence_factor

- Number with 1 decimal places

- Categories: army, defensive

### army_defence_against_major_factor

- Number with 1 decimal places

- Categories: army, defensive

### army_defence_against_minor_factor

- Number with 1 decimal places

- Categories: army, defensive

### army_defence_factor

- Number with 1 decimal places

- Categories: army, defensive

### army_experience_from_volunteers

- Number with 1 decimal places

- Categories: army

### army_fuel_capacity_factor

- Number with 2 decimal places

- Categories: army

### army_fuel_consumption_factor

- Number with 2 decimal places

- Categories: army

### army_infantry_attack_factor

- Number with 1 decimal places

- Categories: army, aggressive

### army_infantry_defence_factor

- Number with 1 decimal places

- Categories: army, defensive

### army_intel_decryption_bonus

- Number with 0 decimal places

- Categories: intelligence_agency

### army_intel_factor

- Number with 0 decimal places

- Categories: intelligence_agency

### army_intel_to_others

- Number with 1 decimal places

- Categories: country

### army_leader_cost_factor

- Number with 1 decimal places

- Categories: unit_leader

### army_leader_start_attack_level

- Number with 0 decimal places

- Categories: unit_leader

### army_leader_start_defense_level

- Number with 0 decimal places

- Categories: unit_leader

### army_leader_start_level

- Number with 0 decimal places

- Categories: unit_leader

### army_leader_start_logistics_level

- Number with 0 decimal places

- Categories: unit_leader

### army_leader_start_planning_level

- Number with 0 decimal places

- Categories: unit_leader

### army_morale

- Number with 1 decimal places

- Categories: army, defensive, aggressive

### army_morale_factor

- Number with 1 decimal places

- Categories: army, defensive, aggressive

### army_non_core_attack_factor

- Number with 1 decimal places

- Categories: army, aggressive

### army_non_core_defence_factor

- Number with 1 decimal places

- Categories: army, defensive

### army_org

- Number with 1 decimal places

- Categories: army, defensive, aggressive

### army_org_factor

- Number with 1 decimal places

- Categories: army, defensive, aggressive

### army_org_regain

- Number with 2 decimal places

- Categories: army

### army_retreat_speed_factor

- Number with 2 decimal places

- Categories: army, defensive

### army_speed_factor

- Number with 2 decimal places

- Categories: army

### army_speed_factor_for_controller

- Number with 2 decimal places

- Categories: state, army

### army_strength_factor

- Number with 2 decimal places

- Categories: army

### assign_army_leader_cp_cost

### assign_navy_leader_cp_cost

- Number with 0 decimal places

- Categories: naval, country

### attack_bonus_against

- Number with 1 decimal places

- Categories: army

### attack_bonus_against_cores

- Number with 1 decimal places

- Categories: army

### attrition

- Number with 1 decimal places

- Categories: army, defensive, aggressive

### attrition_for_controller

- Number with 1 decimal places

- Categories: army, defensive, aggressive

### automatic_grant_medal_chance

- Number with 0 decimal places

- Categories: country

### autonomy_gain

- Number with 1 decimal places

- Categories: autonomy

### autonomy_gain_global_factor

- Number with 1 decimal places

- Categories: autonomy

### autonomy_gain_ll_to_overlord

- Number with 2 decimal places

- Categories: autonomy

### autonomy_gain_ll_to_overlord_factor

- Number with 2 decimal places

- Categories: autonomy

### autonomy_gain_ll_to_subject

- Number with 2 decimal places

- Categories: autonomy

### autonomy_gain_ll_to_subject_factor

- Number with 2 decimal places

- Categories: autonomy

### autonomy_gain_trade

- Number with 2 decimal places

- Categories: autonomy

### autonomy_gain_trade_factor

- Number with 2 decimal places

- Categories: autonomy

### autonomy_gain_warscore

- Number with 2 decimal places

- Categories: autonomy

### autonomy_gain_warscore_factor

- Number with 2 decimal places

- Categories: autonomy

### autonomy_manpower_share

- Number with 2 decimal places

- Categories: autonomy

### autonomy_manpower_share_from_subjects

- Number with 2 decimal places

- Categories: autonomy

### base_fuel_gain

- Number with 0 decimal places

- Categories: country

### base_fuel_gain_factor

- Number with 2 decimal places

- Categories: country

### boost_ideology_mission_factor

- Number with 0 decimal places

- Categories: intelligence_agency

### boost_resistance_factor

- Number with 0 decimal places

- Categories: intelligence_agency

### breakthrough_bonus_against

- Number with 1 decimal places

- Categories: army

### breakthrough_factor

- Number with 2 decimal places

- Categories: army, aggressive

### can_guarantee_other_ideologies

- Boolean

- Categories: country

### can_master_build_for_us

- Boolean

- Categories: autonomy

### cannot_retreat_while_attacking

- Boolean

- Categories: army, aggressive

### cannot_retreat_while_defending

- Boolean

- Categories: army, defensive

### cannot_use_abilities

- Boolean

- Categories: unit_leader

### carrier_capacity_penalty_reduction

- Number with 1 decimal places

- Categories: naval, unit_leader, aggressive

### carrier_night_traffic

- Number with 2 decimal places

- Categories: air

### carrier_sortie_hours_delay

- Number with 0 decimal places

- Categories: naval, unit_leader, aggressive

### carrier_traffic

- Number with 0 decimal places

- Categories: naval, unit_leader, aggressive

### cas_damage_reduction

- Number with 1 decimal places

- Categories: army

### casualty_trickleback

- Number with 2 decimal places

- Categories: army

### cavalry_attack_factor

- Number with 1 decimal places

- Categories: army, aggressive

### cavalry_defence_factor

- Number with 1 decimal places

- Categories: army, defensive

### choose_preferred_tactics_cost

- Number with 0 decimal places

- Categories: country

### cic_construction_boost

- Number with 1 decimal places

- Categories: country, war_production

### cic_construction_boost_factor

- Number with 1 decimal places

- Categories: country, war_production

### cic_to_overlord_factor

- Number with 2 decimal places

- Categories: autonomy

### cic_to_target_factor

- Number with 2 decimal places

- Categories: country

### civil_war_involvement_tension

- Number with 1 decimal places

- Categories: country

### civilian_factory_use

- Number with 0 decimal places

- Categories: country, war_production

### civilian_intel_decryption_bonus

- Number with 0 decimal places

- Categories: intelligence_agency

### civilian_intel_factor

- Number with 0 decimal places

- Categories: intelligence_agency

### civilian_intel_to_others

- Number with 1 decimal places

- Categories: country

### coastal_bunker_effectiveness_factor

- Number with 0 decimal places

- Categories: country, state

### combat_entrenchment

- Number with 1 decimal places

- Categories: army, defensive

### combat_width_factor

- Number with 1 decimal places

- Categories: army, aggressive

### command_abilities_cost_factor

- Number with 2 decimal places

- Categories: country, army

### command_power_gain

- Number with 2 decimal places

- Categories: country, army

### command_power_gain_mult

- Number with 0 decimal places

- Categories: country, army

### commando_trait_chance_factor

- Number with 0 decimal places

- Categories: intelligence_agency

### compliance_gain

- Number with 3 decimal places

- Categories: country, state

### compliance_growth

- Number with 0 decimal places

- Categories: country, state

### compliance_growth_on_our_occupied_states

- Number with 0 decimal places

- Categories: country, state

### conscription

- Number with 2 decimal places

- Categories: country, war_production

### conscription_factor

- Number with 0 decimal places

- Categories: country, war_production

### consumer_goods_expected_value

- Number with 1 decimal places

- Categories: country, war_production

### consumer_goods_factor

- Number with 1 decimal places

- Categories: country, war_production

### control_trade_mission_factor

- Number with 0 decimal places

- Categories: intelligence_agency

### conversion_cost_civ_to_mil_factor

- Number with 2 decimal places

- Categories: country, war_production

### conversion_cost_mil_to_civ_factor

- Number with 2 decimal places

- Categories: country, war_production

### convoy_escort_efficiency

- Number with 1 decimal places

- Categories: naval, unit_leader, defensive

### convoy_raiding_efficiency_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### convoy_retreat_speed

- Number with 0 decimal places

- Categories: naval, unit_leader, defensive

### coordination_bonus

- Number with 1 decimal places

- Categories: army, aggressive

### country_resource_<Resource>

-

Description: Country resource.

-

Number with 0 decimal places

-

Categories: country

-

Modified types: aluminium, chromium, coal, oil, rubber, steel, tungsten

### country_resource_cost_<Resource>

-

Description: Country resource cost.

-

Number with 0 decimal places

-

Categories: country

-

Modified types: aluminium, chromium, coal, oil, rubber, steel, tungsten

### critical_receive_chance

- Number with 1 decimal places

- Categories: naval, unit_leader, country

### crypto_department_enabled

- Boolean

- Categories: intelligence_agency

### crypto_strength

- Number with 0 decimal places

- Categories: intelligence_agency

### decryption

- Number with 2 decimal places

- Categories: country, aggressive

### decryption_factor

- Number with 2 decimal places

- Categories: country, aggressive

### decryption_power

- Number with 0 decimal places

- Categories: intelligence_agency

### decryption_power_factor

- Number with 0 decimal places

- Categories: intelligence_agency

### defence

- Number with 2 decimal places

- Categories: army, defensive

### defense_bonus_against

- Number with 1 decimal places

- Categories: army

### defense_impact_on_blueprint_stealing

- Number with 1 decimal places

- Categories: intelligence_agency

### defensive_war_stability_factor

- Number with 2 decimal places

- Categories: country

### dig_in_speed

- Number with 0 decimal places

- Categories: army, defensive

### dig_in_speed_factor

- Number with 1 decimal places

- Categories: army, defensive

### diplomatic_pressure_mission_factor

- Number with 0 decimal places

- Categories: intelligence_agency

### disable_strategic_redeployment

- Boolean

- Categories: state, army

### disable_strategic_redeployment_for_controller

- Boolean

- Categories: state, army

### disabled_ideas

- Boolean

- Categories: country

### dockyard_donations

- Number with 0 decimal places

- Categories: government_in_exile

### dont_lose_dig_in_on_attack

- Boolean

- Categories: army, defensive

### drift_defence_factor

- Number with 1 decimal places

- Categories: politics

### embargo_cost_factor

- Number with 1 decimal places

- Categories: country, politics

### embargo_threshold_factor

- Number with 1 decimal places

- Categories: country, politics

### encryption

- Number with 2 decimal places

- Categories: country, defensive

### encryption_factor

- Number with 2 decimal places

- Categories: country, defensive

### enemy_army_bonus_air_superiority_factor

- Number with 2 decimal places

- Categories: air

### enemy_army_speed_factor

- Number with 2 decimal places

- Categories: state, army

### enemy_attrition

- Number with 1 decimal places

- Categories: state, army, defensive, aggressive

### enemy_declare_war_tension

- Number with 1 decimal places

- Categories: country, aggressive

### enemy_intel_network_gain_factor_over_occupied_tag

- Number with 0 decimal places

- Categories: state

### enemy_justify_war_goal_time

- Number with 1 decimal places

- Categories: country, aggressive

### enemy_local_supplies

- Number with 0 decimal places

- Categories: state, war_production

### enemy_operative_capture_chance_factor

- Number with 0 decimal places

- Categories: unit_leader, country

### enemy_operative_detection_chance

- Number with 2 decimal places

- Categories: unit_leader, country

### enemy_operative_detection_chance_factor

- Number with 0 decimal places

- Categories: unit_leader, country

### enemy_operative_detection_chance_factor_over_occupied_tag

- Number with 0 decimal places

- Categories: unit_leader, country

### enemy_operative_detection_chance_over_occupied_tag

- Number with 2 decimal places

- Categories: unit_leader, country

### enemy_operative_forced_into_hiding_time_factor

- Number with 0 decimal places

- Categories: unit_leader, country

### enemy_operative_harmed_time_factor

- Number with 0 decimal places

- Categories: unit_leader, country

### enemy_operative_intel_extraction_rate

- Number with 0 decimal places

- Categories: unit_leader, country

### enemy_operative_recruitment_chance

- Number with 0 decimal places

- Categories: intelligence_agency

### enemy_spy_negative_status_factor

- Number with 0 decimal places

- Categories: country, state

### enemy_truck_attrition_factor

- Number with 0 decimal places

- Categories: state

### energy_gain_factor

- Number with 2 decimal places

- Categories: country

### energy_scale_per_trade_factory_export_factor

- Number with 2 decimal places

- Categories: country

### equipment_capture

- Number with 1 decimal places

- Categories: country

### equipment_capture_factor

- Number with 1 decimal places

- Categories: country

### equipment_capture_factor_for_controller

- Number with 1 decimal places

- Categories: state

### equipment_capture_for_controller

- Number with 1 decimal places

- Categories: state

### equipment_conversion_speed

- Number with 0 decimal places

- Categories: country, war_production

### equipment_upgrade_xp_cost

- Number with 0 decimal places

- Categories: country

### exile_manpower_factor

- Number with 2 decimal places

- Categories: government_in_exile

### exiled_divisions_attack_factor

- Number with 2 decimal places

- Categories: unit_leader

### exiled_divisions_defense_factor

- Number with 2 decimal places

- Categories: unit_leader

### exiled_government_weekly_manpower

- Number with 0 decimal places

- Categories: country, war_production

### experience_gain_<Unit>_combat_factor

### experience_gain_<Unit>_mission_factor

### experience_gain_<Unit>_training_factor

### experience_gain_air

- Number with 2 decimal places

- Categories: air

### experience_gain_air_factor

- Number with 1 decimal places

- Categories: air

### experience_gain_army

- Number with 2 decimal places

- Categories: army, military_advancements

### experience_gain_army_factor

- Number with 1 decimal places

- Categories: army, military_advancements

### experience_gain_army_unit

- Number with 1 decimal places

- Categories: army, military_advancements

### experience_gain_army_unit_factor

- Number with 1 decimal places

- Categories: army, military_advancements

### experience_gain_factor

- Number with 1 decimal places

- Categories: unit_leader, military_advancements

### experience_gain_navy

- Number with 2 decimal places

- Categories: naval, unit_leader, military_advancements

### experience_gain_navy_factor

- Number with 1 decimal places

- Categories: naval, unit_leader, military_advancements

### experience_gain_navy_unit

- Number with 1 decimal places

- Categories: naval, unit_leader, military_advancements

### experience_gain_navy_unit_factor

- Number with 1 decimal places

- Categories: naval, unit_leader, military_advancements

### experience_loss_factor

- Number with 1 decimal places

- Categories: country

### extra_marine_supply_grace

- Number with 1 decimal places

- Categories: army

### extra_paratrooper_supply_grace

- Number with 1 decimal places

- Categories: army

### extra_trade_to_overlord_factor

- Number with 2 decimal places

- Categories: autonomy

### extra_trade_to_target_factor

- Number with 2 decimal places

- Categories: country

### faction_influence_contribution_factor

- Number with 2 decimal places

- Categories: faction

### faction_influence_war_score_factor

- Number with 2 decimal places

- Categories: faction

### faction_subject_contribution_gain

- Number with 2 decimal places

- Categories: faction

### faction_trade_opinion_factor

- Number with 2 decimal places

- Categories: country, war_production

### factory_energy_consumption

- Number with 2 decimal places

- Categories: country

### female_divisional_commander_chance

- Number with 0 decimal places

- Categories: country

### female_random_admiral_chance

- Number with 0 decimal places

- Categories: naval, country

### female_random_army_leader_chance

- Number with 0 decimal places

- Categories: country, army

### female_random_country_leader_chance

- Number with 0 decimal places

- Categories: country

### female_random_operative_chance

- Number with 0 decimal places

- Categories: country, intelligence_agency

### female_random_scientist_chance

- Number with 0 decimal places

- Categories: country, scientist

### field_officer_promotion_penalty

- Number with 0 decimal places

- Categories: country

### fighter_sortie_efficiency

- Number with 0 decimal places

- Categories: naval, unit_leader, aggressive

### floating_harbor_duration

- Number with 0 decimal places

- Categories: country

### floating_harbor_range

- Number with 0 decimal places

- Categories: country

### floating_harbor_supply

- Number with 0 decimal places

- Categories: country

### forced_surrender_limit

- Number with 2 decimal places

- Categories: country

### foreign_subversive_activites

- Number with 0 decimal places

- Categories: country

### fortification_collateral_chance

- Number with 1 decimal places

- Categories: unit_leader

### fortification_damage

- Number with 1 decimal places

- Categories: unit_leader

### fuel_cost

- Number with 0 decimal places

- Categories: country

### fuel_gain

- Number with 2 decimal places

- Categories: country

### fuel_gain_factor

- Number with 2 decimal places

- Categories: country

### fuel_gain_factor_from_states

- Number with 2 decimal places

- Categories: country

### fuel_gain_from_states

- Number with 2 decimal places

- Categories: country

### generate_wargoal_tension

- Number with 1 decimal places

- Categories: country

### generate_wargoal_tension_against

- Number with 1 decimal places

- Categories: country

### global_building_slots

- Number with 0 decimal places

- Categories: country, war_production

### global_building_slots_factor

- Number with 0 decimal places

- Categories: country, war_production

### grant_medal_cost_factor

- Number with 1 decimal places

- Categories: country

### ground_attack

- Number with 1 decimal places

- Categories: air, aggressive

### ground_attack_factor

- Number with 1 decimal places

- Categories: air, aggressive

### guarantee_cost

- Number with 0 decimal places

- Categories: country, politics

### guarantee_tension

### headquarters_experience_gain_factor

- Number with 2 decimal places

- Categories: naval

### heat_attrition

- Number with 1 decimal places

- Categories: army, aggressive

### heat_attrition_factor

- Number with 2 decimal places

- Categories: army, aggressive

### improve_relations_maintain_cost_factor

- Number with 0 decimal places

- Categories: country

### industrial_capacity_dockyard

- Number with 2 decimal places

- Categories: country, war_production

### industrial_capacity_dockyard_powered

- Number with 2 decimal places

- Categories: country, war_production

### industrial_capacity_factory

- Number with 2 decimal places

- Categories: country, war_production

### industrial_capacity_factory_powered

- Number with 2 decimal places

- Categories: country, war_production

### industrial_factory_donations

- Number with 0 decimal places

- Categories: government_in_exile

### industry_air_damage_factor

- Number with 2 decimal places

- Categories: country, war_production

### industry_free_repair_factor

- Number with 2 decimal places

- Categories: country, war_production

### industry_repair_factor

- Number with 2 decimal places

- Categories: country, war_production

### initiative_factor

- Number with 1 decimal places

- Categories: unit_leader, country

### intel_from_combat_factor

- Number with 2 decimal places

- Categories: country

### intel_from_operatives_factor

- Number with 0 decimal places

- Categories: intelligence_agency

### intel_network_gain

- Number with 1 decimal places

- Categories: unit_leader, country, state, intelligence_agency

### intel_network_gain_factor

- Number with 0 decimal places

- Categories: unit_leader, country, state, intelligence_agency

### intelligence_agency_defense

- Number with 2 decimal places

- Categories: intelligence_agency

### intelligence_operation_speed

- Number with 0 decimal places

- Categories: intelligence_agency

### invasion_preparation

- Number with 1 decimal places

- Categories: naval, unit_leader

### invasion_preparation_against

- Number with 1 decimal places

- Categories: naval

### join_faction_tension

- Number with 1 decimal places

- Categories: country

### justify_war_goal_time

- Number with 1 decimal places

- Categories: country, aggressive

### justify_war_goal_when_in_major_war_time

- Number with 1 decimal places

- Categories: country, aggressive

### land_bunker_effectiveness_factor

- Number with 0 decimal places

- Categories: country, state

### land_doctrine_cost_factor

- Number with 2 decimal places

- Categories: country

### land_equipment_upgrade_xp_cost

- Number with 0 decimal places

- Categories: country

### land_night_attack

- Number with 1 decimal places

- Categories: army, aggressive

### land_reinforce_rate

- Number with 1 decimal places

- Categories: country, war_production

### legitimacy_daily

- Number with 2 decimal places

- Categories: government_in_exile

### legitimacy_gain_factor

- Number with 0 decimal places

- Categories: government_in_exile

### lend_lease_tension

- Number with 1 decimal places

- Categories: country

### lend_lease_tension_with_overlord

- Number with 1 decimal places

- Categories: country

### license_air_purchase_cost

- Number with 0 decimal places

- Categories: country

### license_anti_tank_eq_cost_factor

- Number with 0 decimal places

- Categories: country

### license_anti_tank_eq_production_speed_factor

- Number with 0 decimal places

- Categories: country

### license_anti_tank_eq_tech_difference_speed_factor

- Number with 0 decimal places

- Categories: country

### license_armor_purchase_cost

- Number with 0 decimal places

- Categories: country

### license_artillery_eq_cost_factor

- Number with 0 decimal places

- Categories: country

### license_artillery_eq_production_speed_factor

- Number with 0 decimal places

- Categories: country

### license_artillery_eq_tech_difference_speed_factor

- Number with 0 decimal places

- Categories: country

### license_infantry_eq_cost_factor

- Number with 0 decimal places

- Categories: country

### license_infantry_eq_production_speed_factor

- Number with 0 decimal places

- Categories: country

### license_infantry_eq_tech_difference_speed_factor

- Number with 0 decimal places

- Categories: country

### license_infantry_purchase_cost

- Number with 0 decimal places

- Categories: country

### license_light_tank_eq_cost_factor

- Number with 0 decimal places

- Categories: country

### license_light_tank_eq_production_speed_factor

- Number with 0 decimal places

- Categories: country

### license_light_tank_eq_tech_difference_speed_factor

- Number with 0 decimal places

- Categories: country

### license_naval_purchase_cost

- Number with 0 decimal places

- Categories: country

### license_production_speed

- Number with 0 decimal places

- Categories: country

### license_purchase_cost

- Number with 0 decimal places

- Categories: country

### license_subject_master_purchase_cost

- Number with 2 decimal places

- Categories: autonomy

### license_tech_difference_speed

- Number with 0 decimal places

- Categories: country

### line_change_production_efficiency_factor

- Number with 2 decimal places

- Categories: country, war_production

### local_building_slots

- Number with 0 decimal places

- Categories: state, war_production

### local_building_slots_factor

- Number with 0 decimal places

- Categories: state, war_production

### local_factories

- Number with 0 decimal places

- Categories: state, war_production

### local_factory_energy_consumption

- Number with 0 decimal places

- Categories: state

### local_factory_energy_consumption_per_infrastructure

- Number with 2 decimal places

- Categories: state

### local_factory_sabotage

- Number with 0 decimal places

- Categories: state

### local_intel_to_enemies

- Number with 0 decimal places

- Categories: state, defensive

### local_manpower

- Number with 0 decimal places

- Categories: state, war_production

### local_non_core_manpower

- Number with 2 decimal places

- Categories: state, war_production

### local_non_core_supply_impact_factor

- Number with 0 decimal places

- Categories: state

### local_org_regain

- Number with 2 decimal places

- Categories: army

### local_resource_gain_efficiency_per_infrastructure

- Number with 2 decimal places

- Categories: state

### local_resources

- Number with 0 decimal places

- Categories: state, war_production

### local_resources_<Resource>_factor

-

Description: Local resources factor.

-

Number with 0 decimal places

-

Categories: country

-

Modified types: aluminium, chromium, coal, oil, rubber, steel, tungsten

### local_resources_factor

- Number with 2 decimal places

- Categories: state, war_production

### local_supplies

- Number with 0 decimal places

- Categories: state, war_production

### local_supplies_for_controller

- Number with 0 decimal places

- Categories: state, war_production

### local_supply_impact_factor

- Number with 0 decimal places

- Categories: state

### marines_special_forces_contribution_factor

- Number with 0 decimal places

- Categories: army

### master_build_autonomy_factor

- Boolean

- Categories: autonomy

### master_ideology_drift

- Number with 2 decimal places

- Categories: politics

### max_army_group_size

- Number with 0 decimal places

- Categories: unit_leader

### max_command_power

- Number with 0 decimal places

- Categories: country, army

### max_command_power_mult

- Number with 0 decimal places

- Categories: country, army

### max_commander_army_size

- Number with 0 decimal places

- Categories: army

### max_dig_in

- Number with 1 decimal places

- Categories: army, defensive

### max_dig_in_factor

- Number with 1 decimal places

- Categories: army, defensive

### max_fuel

- Number with 2 decimal places

- Categories: country

### max_fuel_building

- Number with 2 decimal places

- Categories: country

### max_fuel_factor

- Number with 2 decimal places

- Categories: country

### max_organisation

- Number with 0 decimal places

- Categories: naval

### max_planning

- Number with 1 decimal places

- Categories: army, aggressive

### max_planning_factor

- Number with 1 decimal places

- Categories: army, aggressive

### max_surrender_limit_offset

- Number with 2 decimal places

- Categories: country

### max_training

- Number with 2 decimal places

- Categories: army, aggressive

### mechanized_attack_factor

- Number with 1 decimal places

- Categories: army, aggressive

### mechanized_defence_factor

- Number with 1 decimal places

- Categories: army, defensive

### mic_to_overlord_factor

- Number with 2 decimal places

- Categories: autonomy

### mic_to_target_factor

- Number with 2 decimal places

- Categories: country

### military_factory_donations

- Number with 0 decimal places

- Categories: government_in_exile

### military_industrial_organization_design_team_assign_cost

- Number with 0 decimal places

- Categories: war_production

### military_industrial_organization_design_team_change_cost

- Number with 0 decimal places

- Categories: war_production

### military_industrial_organization_funds_gain

- Number with 0 decimal places

- Categories: war_production

### military_industrial_organization_industrial_manufacturer_assign_cost

- Number with 0 decimal places

- Categories: war_production

### military_industrial_organization_policy_cooldown

- Number with 0 decimal places

- Categories: war_production

### military_industrial_organization_policy_cost

- Number with 0 decimal places

- Categories: war_production

### military_industrial_organization_research_bonus

- Number with 0 decimal places

- Categories: war_production

### military_industrial_organization_size_up_requirement

- Number with 0 decimal places

- Categories: war_production

### military_industrial_organization_task_capacity

- Number with 0 decimal places

- Categories: war_production

### military_leader_cost_factor

- Number with 1 decimal places

- Categories: unit_leader

### min_export

- Number with 0 decimal places

- Categories: country, war_production

### mines_planting_by_air_factor

- Number with 0 decimal places

- Categories: air

### mines_planting_by_fleets_factor

- Number with 0 decimal places

- Categories: naval

### mines_sweeping_by_air_factor

- Number with 0 decimal places

- Categories: air

### mines_sweeping_by_fleets_factor

- Number with 0 decimal places

- Categories: naval

### minimum_training_level

- Number with 0 decimal places

- Categories: country, war_production

### mobilization_speed

- Number with 2 decimal places

- Categories: state, war_production

### modifier_army_sub_unit_armored_car_attack_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_armored_car_defence_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_armored_car_max_org_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_armored_car_recon_attack_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_armored_car_recon_defence_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_armored_car_recon_max_org_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_armored_car_recon_speed_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_armored_car_speed_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_blackshirt_assault_battalion_attack_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_blackshirt_assault_battalion_defence_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_blackshirt_assault_battalion_max_org_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_blackshirt_assault_battalion_speed_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_camelry_attack_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_camelry_defence_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_camelry_speed_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_category_rocket_artillery_attack_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_category_special_forces_max_org_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_cavalry_attack_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_cavalry_defence_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_cavalry_speed_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_infantry_attack_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_infantry_defence_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_infantry_speed_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_irregular_infantry_attack_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_irregular_infantry_defence_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_irregular_infantry_max_org_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_irregular_infantry_speed_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_light_tank_recon_attack_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_light_tank_recon_defence_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_light_tank_recon_max_org_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_light_tank_recon_speed_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_long_range_patrol_support_attack_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_long_range_patrol_support_defence_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_marine_attack_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_marine_defence_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_marine_max_org_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_marine_speed_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_military_police_attack_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_military_police_defence_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_military_police_max_org_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_military_police_speed_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_militia_attack_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_militia_defence_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_militia_max_org_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_militia_org_recovery_cap_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_militia_speed_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_mountaineers_attack_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_mountaineers_defence_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_mountaineers_max_org_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_mountaineers_speed_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_paratrooper_attack_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_paratrooper_defence_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_paratrooper_max_org_factor

- Number with 2 decimal places

- Categories: army

### modifier_army_sub_unit_paratrooper_speed_factor

- Number with 2 decimal places

- Categories: army

### module_<EquipmentModule>_design_cost_factor

### monthly_population

- Number with 1 decimal places

- Categories: country, war_production

### motorized_attack_factor

- Number with 1 decimal places

- Categories: army, aggressive

### motorized_defence_factor

- Number with 1 decimal places

- Categories: army, defensive

### mountaineers_special_forces_contribution_factor

- Number with 0 decimal places

- Categories: army

### naval_accidents_chance

- Number with 2 decimal places

- Categories: naval

### naval_attrition

- Number with 2 decimal places

- Categories: naval

### naval_commando_raid_distance

- Number with 0 decimal places

- Categories: naval

### naval_coordination

- Number with 0 decimal places

- Categories: naval, unit_leader

### naval_critical_effect_factor

- Number with 2 decimal places

- Categories: naval, unit_leader

### naval_critical_score_chance_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### naval_critical_score_chance_factor_against

### naval_damage_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### naval_defense_factor

- Number with 2 decimal places

- Categories: naval, unit_leader

### naval_detection

- Number with 0 decimal places

- Categories: naval, unit_leader

### naval_doctrine_cost_factor

- Number with 2 decimal places

- Categories: country

### naval_enemy_fleet_size_ratio_penalty_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### naval_enemy_positioning_in_initial_attack

- Number with 0 decimal places

- Categories: naval, unit_leader, aggressive

### naval_enemy_retreat_chance

- Number with 2 decimal places

- Categories: naval, unit_leader

### naval_equipment_upgrade_xp_cost

- Number with 0 decimal places

- Categories: country

### naval_has_potf_in_combat_attack

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### naval_has_potf_in_combat_defense

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### naval_heavy_gun_hit_chance_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### naval_hit_chance

- Number with 0 decimal places

- Categories: naval, unit_leader, aggressive

### naval_hit_chance_against

- Number with 0 decimal places

- Categories: naval

### naval_invasion_capacity

- Number with 0 decimal places

- Categories: naval

### naval_invasion_division_cap

- Number with 0 decimal places

- Categories: naval

### naval_invasion_penalty

- Number with 0 decimal places

- Categories: naval, unit_leader

### naval_invasion_plan_cap

- Number with 0 decimal places

- Categories: country

### naval_invasion_planning_bonus_speed

- Number with 0 decimal places

- Categories: army, aggressive

### naval_invasion_prep_days

- Number with 0 decimal places

- Categories: country

### naval_invasion_prep_speed

- Number with 1 decimal places

- Categories: unit_leader

### naval_light_gun_hit_chance_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### naval_mine_hit_chance

- Number with 2 decimal places

- Categories: naval

### naval_mines_damage_factor

- Number with 0 decimal places

- Categories: naval

### naval_mines_effect_reduction

- Number with 0 decimal places

- Categories: naval

### naval_mission_xp_factor

- Number with 3 decimal places

- Categories: naval

### naval_morale

- Number with 1 decimal places

- Categories: naval, unit_leader

### naval_morale_factor

- Number with 1 decimal places

- Categories: naval, unit_leader

### naval_night_attack

- Number with 1 decimal places

- Categories: naval, aggressive

### naval_retreat_chance

- Number with 0 decimal places

- Categories: naval, unit_leader, defensive

### naval_retreat_chance_after_initial_combat

- Number with 0 decimal places

- Categories: naval, unit_leader, defensive

### naval_retreat_speed

- Number with 1 decimal places

- Categories: naval, unit_leader, defensive

### naval_retreat_speed_after_initial_combat

- Number with 0 decimal places

- Categories: naval, unit_leader, defensive

### naval_ship_recovery_chance

- Number with 0 decimal places

- Categories: naval

### naval_ship_recovery_chance_factor

- Number with 0 decimal places

- Categories: naval

### naval_speed_factor

- Number with 0 decimal places

- Categories: naval, unit_leader

### naval_strike

- Number with 0 decimal places

- Categories: naval, unit_leader, aggressive

### naval_strike_agility_factor

- Number with 0 decimal places

- Categories: air

### naval_strike_attack_factor

- Number with 0 decimal places

- Categories: air

### naval_strike_targetting_factor

- Number with 0 decimal places

- Categories: air

### naval_supply_consumption_factor

- Number with 1 decimal places

- Categories: naval, defensive, aggressive

### naval_torpedo_cooldown_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### naval_torpedo_damage_reduction_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, defensive

### naval_torpedo_enemy_critical_chance_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, defensive

### naval_torpedo_hit_chance_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### naval_torpedo_reveal_chance_factor

- Number with 2 decimal places

- Categories: naval, unit_leader

### naval_torpedo_screen_penetration_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### navy_advisor_cost_factor

- Number with 0 decimal places

- Categories: naval

### navy_anti_air_attack

- Number with 1 decimal places

- Categories: naval, unit_leader

### navy_anti_air_attack_factor

- Number with 2 decimal places

- Categories: naval, unit_leader

### navy_capital_ship_attack_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### navy_capital_ship_attack_factor_against

- Number with 2 decimal places

- Categories: naval, aggressive

### navy_capital_ship_defence_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, defensive

### navy_capital_ship_defence_factor_against

- Number with 2 decimal places

- Categories: naval, defensive

### navy_carrier_air_agility_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### navy_carrier_air_attack_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### navy_carrier_air_targetting_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### navy_casualty_on_hit

- Number with 2 decimal places

- Categories: naval

### navy_casualty_on_sink

- Number with 2 decimal places

- Categories: naval

### navy_fuel_consumption_factor

- Number with 2 decimal places

- Categories: naval

### navy_intel_decryption_bonus

- Number with 0 decimal places

- Categories: intelligence_agency

### navy_intel_factor

- Number with 0 decimal places

- Categories: intelligence_agency

### navy_intel_to_others

- Number with 1 decimal places

- Categories: country

### navy_leader_cost_factor

- Number with 1 decimal places

- Categories: unit_leader

### navy_leader_start_attack_level

- Number with 0 decimal places

- Categories: unit_leader

### navy_leader_start_coordination_level

- Number with 0 decimal places

- Categories: unit_leader

### navy_leader_start_defense_level

- Number with 0 decimal places

- Categories: unit_leader

### navy_leader_start_level

- Number with 0 decimal places

- Categories: unit_leader

### navy_leader_start_maneuvering_level

- Number with 0 decimal places

- Categories: unit_leader

### navy_max_range

- Number with 1 decimal places

- Categories: naval, unit_leader

### navy_max_range_factor

- Number with 2 decimal places

- Categories: naval, unit_leader

### navy_org

- Number with 1 decimal places

- Categories: naval, unit_leader

### navy_org_factor

- Number with 1 decimal places

- Categories: naval, unit_leader

### navy_screen_attack_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### navy_screen_attack_factor_against

- Number with 2 decimal places

- Categories: naval, aggressive

### navy_screen_defence_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, defensive

### navy_screen_defence_factor_against

- Number with 2 decimal places

- Categories: naval, defensive

### navy_submarine_attack_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### navy_submarine_attack_factor_against

- Number with 2 decimal places

- Categories: naval, aggressive

### navy_submarine_defence_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, defensive

### navy_submarine_defence_factor_against

- Number with 2 decimal places

- Categories: naval, defensive

### navy_submarine_detection_factor

- Number with 2 decimal places

- Categories: naval, unit_leader, defensive

### navy_visibility

- Number with 2 decimal places

- Categories: naval

### navy_weather_penalty

- Number with 2 decimal places

- Categories: air

### new_operative_slot_bonus

- Number with 0 decimal places

- Categories: intelligence_agency

### night_spotting_chance

- Number with 1 decimal places

- Categories: naval

### no_compliance_gain

- Boolean

- Categories: country, state

### no_supply_grace

- Number with 1 decimal places

- Categories: army, aggressive

### non_core_manpower

- Number with 2 decimal places

- Categories: state, war_production

### nuclear_production

- Boolean

- Categories: country

### nuclear_production_factor

- Number with 0 decimal places

- Categories: country

### occupied_operative_recruitment_chance

- Number with 0 decimal places

- Categories: intelligence_agency

### offence

- Number with 2 decimal places

- Categories: army, aggressive

### offensive_war_stability_factor

- Number with 2 decimal places

- Categories: country

### operation_cost

- Number with 0 decimal places

- Categories: intelligence_agency

### operation_infiltrate_outcome

- Number with 0 decimal places

- Categories: intelligence_agency

### operation_outcome

- Number with 0 decimal places

- Categories: intelligence_agency

### operative_death_on_capture_chance

- Number with 0 decimal places

- Categories: intelligence_agency

### operative_slot

- Number with 0 decimal places

- Categories: intelligence_agency

### opinion_gain_monthly

- Number with 1 decimal places

- Categories: country

### opinion_gain_monthly_factor

- Number with 2 decimal places

- Categories: country

### opinion_gain_monthly_same_ideology

- Number with 1 decimal places

- Categories: country

### opinion_gain_monthly_same_ideology_factor

- Number with 2 decimal places

- Categories: country

### org_damage_multiplier

- Number with 1 decimal places

- Categories: army, defensive

### org_loss_at_low_org_factor

- Number with 2 decimal places

- Categories: army

### org_loss_when_moving

- Number with 1 decimal places

- Categories: army, aggressive

### out_of_power_impact_factor

- Number with 2 decimal places

- Categories: country, war_production

### out_of_supply_factor

- Number with 1 decimal places

- Categories: army, aggressive

### overlord_trade_cost_factor

- Number with 2 decimal places

- Categories: autonomy

### own_exiled_divisions_attack_factor

- Number with 2 decimal places

- Categories: unit_leader

### own_exiled_divisions_defense_factor

- Number with 2 decimal places

- Categories: unit_leader

### own_operative_capture_chance_factor

- Number with 0 decimal places

- Categories: unit_leader, country

### own_operative_detection_chance

- Number with 2 decimal places

- Categories: unit_leader, country

### own_operative_detection_chance_factor

- Number with 0 decimal places

- Categories: unit_leader, country

### own_operative_forced_into_hiding_time_factor

- Number with 0 decimal places

- Categories: unit_leader, country

### own_operative_harmed_time_factor

- Number with 0 decimal places

- Categories: unit_leader, country

### own_operative_intel_extraction_rate

- Number with 0 decimal places

- Categories: unit_leader, country

### paradrop_organization_factor

- Number with 1 decimal places

- Categories: unit_leader, country

### paratrooper_aa_defense

- Number with 1 decimal places

- Categories: unit_leader, country

### paratrooper_weight_factor

- Number with 1 decimal places

- Categories: unit_leader, country

### paratroopers_special_forces_contribution_factor

- Number with 0 decimal places

- Categories: army

### party_popularity_stability_factor

- Number with 2 decimal places

- Categories: country

### peace_score_ratio_transferred_to_overlord

- Number with 2 decimal places

- Categories: peace

### peace_score_ratio_transferred_to_players

- Number with 2 decimal places

- Categories: peace

### planning_decay_rate_factor

- Number with 2 decimal places

- Categories: army, aggressive

### planning_speed

- Number with 1 decimal places

- Categories: army, aggressive

### pocket_penalty

- Number with 1 decimal places

- Categories: army, aggressive

### political_power_cost

- Number with 2 decimal places

- Categories: country

### political_power_factor

- Number with 0 decimal places

- Categories: country

### political_power_gain

- Number with 2 decimal places

- Categories: country

### port_strike

- Number with 1 decimal places

- Categories: naval, unit_leader, aggressive

### positioning

- Number with 1 decimal places

- Categories: naval, unit_leader

### power_balance_daily

- Number with 2 decimal places

- Categories: country

### power_balance_weekly

- Number with 2 decimal places

- Categories: country

### production_cost_<Building>_factor

### production_cost_max_<NavalEquipment>

-

Description: Max naval equipment production cost.

-

Number with 0 decimal places

-

Categories: naval

-

Modified types: convoy, floating_harbor_equipment, repair_ship_hull, ship_hull_carrier, ship_hull_cruiser, ship_hull_heavy, ship_hull_light, ship_hull_submarine, support_ship_hull

### production_factory_efficiency_gain_factor

- Number with 2 decimal places

- Categories: country, war_production

### production_factory_max_efficiency_factor

- Number with 2 decimal places

- Categories: country, war_production

### production_factory_start_efficiency_factor

- Number with 2 decimal places

- Categories: country, war_production

### production_lack_of_resource_penalty_factor

- Number with 2 decimal places

- Categories: country, war_production

### production_oil_factor

- Number with 2 decimal places

- Categories: country, war_production

### production_speed_<Building>_factor

### production_speed_buildings_factor

- Number with 2 decimal places

- Categories: country, war_production

### production_speed_buildings_powered_factor

- Number with 2 decimal places

- Categories: country, war_production

### production_speed_facility_factor

- Number with 2 decimal places

- Categories: country

### promote_cost_factor

- Number with 1 decimal places

- Categories: unit_leader

### propaganda_mission_factor

- Number with 0 decimal places

- Categories: intelligence_agency

### puppet_cost_factor

- Number with 1 decimal places

- Categories: peace, defensive

### railway_gun_bombardment_factor

- Number with 0 decimal places

- Categories: country

### rangers_special_forces_contribution_factor

- Number with 0 decimal places

- Categories: army

### reassignment_duration_factor

- Number with 1 decimal places

- Categories: unit_leader

### recon_factor

- Number with 1 decimal places

- Categories: army, defensive

### recon_factor_while_entrenched

- Number with 1 decimal places

- Categories: army, defensive

### recruitable_population

- Number with 3 decimal places

- Categories: state

### recruitable_population_factor

- Number with 2 decimal places

- Categories: state

### refit_ic_cost

- Number with 0 decimal places

- Categories: country

### refit_speed

- Number with 0 decimal places

- Categories: country

### repair_speed_<Building>_factor

### repair_speed_factor

- Number with 0 decimal places

- Categories: naval, country

### request_lease_tension

- Number with 1 decimal places

- Categories: country

### required_garrison_factor

- Number with 0 decimal places

- Categories: country, state

### research_sharing_per_country_bonus

- Number with 2 decimal places

- Categories: country

### research_sharing_per_country_bonus_factor

- Number with 2 decimal places

- Categories: country

### research_speed_factor

- Number with 2 decimal places

- Categories: country, military_advancements

### resistance_activity

- Number with 1 decimal places

- Categories: country, state

### resistance_damage_to_garrison

- Number with 2 decimal places

- Categories: country, state

### resistance_damage_to_garrison_on_our_occupied_states

- Number with 2 decimal places

- Categories: country, state

### resistance_decay

- Number with 0 decimal places

- Categories: country, state

### resistance_decay_on_our_occupied_states

- Number with 0 decimal places

- Categories: country, state

### resistance_garrison_penetration_chance

- Number with 2 decimal places

- Categories: country, state

### resistance_growth

- Number with 0 decimal places

- Categories: country, state

### resistance_growth_on_our_occupied_states

- Number with 0 decimal places

- Categories: country, state

### resistance_target

- Number with 0 decimal places

- Categories: country, state

### resistance_target_on_our_occupied_states

- Number with 0 decimal places

- Categories: country, state

### resource_trade_cost_bonus_per_factory

- Number with 0 decimal places

- Categories: country

### resources_to_overlord_factor

- Number with 2 decimal places

- Categories: autonomy

### river_crossing_factor

- Number with 2 decimal places

- Categories: unit_leader

### river_crossing_factor_against

- Number with 2 decimal places

- Categories: army

### rocket_attack_factor

- Number with 1 decimal places

- Categories: army, aggressive

### root_out_resistance_effectiveness_factor

- Number with 0 decimal places

- Categories: intelligence_agency

### scientist_breakthrough_bonus_factor

- Number with 2 decimal places

- Categories: character

### scientist_research_bonus_factor

- Number with 2 decimal places

- Categories: character

### scientist_xp_gain_factor

- Number with 2 decimal places

- Categories: character

### screening_efficiency

- Number with 1 decimal places

- Categories: naval, unit_leader

### screening_without_screens

- Number with 1 decimal places

- Categories: naval, country

### send_volunteer_divisions_required

- Number with 1 decimal places

- Categories: country

### send_volunteer_factor

- Number with 1 decimal places

- Categories: country

### send_volunteer_size

### send_volunteers_tension

- Number with 1 decimal places

- Categories: country, defensive

### ships_at_battle_start

- Number with 0 decimal places

- Categories: naval, unit_leader

### shore_bombardment_bonus

- Number with 1 decimal places

- Categories: army

### shore_bombardment_collateral_damage_factor

- Number with 2 decimal places

- Categories: country

### sickness_chance

- Number with 2 decimal places

- Categories: unit_leader

### skill_bonus_factor

- Number with 1 decimal places

- Categories: unit_leader

### sortie_efficiency

- Number with 0 decimal places

- Categories: naval, unit_leader, aggressive

### special_forces_attack_factor

- Number with 1 decimal places

- Categories: army, aggressive

### special_forces_cap

- Number with 1 decimal places

- Categories: army

### special_forces_cap_flat

- Number with 0 decimal places

- Categories: army

### special_forces_defence_factor

- Number with 1 decimal places

- Categories: army, defensive

### special_forces_doctrine_cost_factor

- Number with 2 decimal places

- Categories: country

### special_forces_min

- Number with 0 decimal places

- Categories: army

### special_forces_no_supply_grace

- Number with 1 decimal places

- Categories: army, aggressive

### special_forces_out_of_supply_factor

- Number with 2 decimal places

- Categories: army, aggressive

### special_forces_training_time_factor

- Number with 1 decimal places

- Categories: army, war_production

### special_project_facility_supply_consumption_factor

- Number with 2 decimal places

- Categories: country

### special_project_speed_factor

- Number with 2 decimal places

- Categories: country

### spotting_chance

- Number with 0 decimal places

- Categories: naval, unit_leader

### spotting_chance_against

- Number with 0 decimal places

- Categories: naval

### stability_factor

- Number with 2 decimal places

- Categories: country

### stability_weekly

- Number with 2 decimal places

- Categories: country

### stability_weekly_factor

- Number with 2 decimal places

- Categories: country

### starting_compliance

- Number with 0 decimal places

- Categories: country, state

### state_<Building>_max_level_terrain_limit

### state_<Building>_max_level_terrain_limit

### state_production_speed_<Building>_factor

### state_production_speed_buildings_factor

- Number with 0 decimal places

- Categories: state, war_production

### state_production_speed_facility_factor

- Number with 2 decimal places

- Categories: state

### state_repair_speed_<Building>_factor

### state_resource_<Resource>

-

Description: State resource.

-

Number with 0 decimal places

-

Categories: state

-

Modified types: aluminium, chromium, coal, oil, rubber, steel, tungsten

### state_resource_cost_<Resource>

-

Description: State resource cost.

-

Number with 0 decimal places

-

Categories: state

-

Modified types: aluminium, chromium, coal, oil, rubber, steel, tungsten

### state_resources_<Resource>_factor

-

Description: State resource factor.

-

Number with 0 decimal places

-

Categories: state

-

Modified types: aluminium, chromium, coal, oil, rubber, steel, tungsten

### state_resources_factor

- Number with 0 decimal places

- Categories: state, war_production

### static_anti_air_damage_factor

- Number with 2 decimal places

- Categories: defensive

### static_anti_air_hit_chance_factor

- Number with 2 decimal places

- Categories: defensive

### str_damage_multiplier

- Number with 1 decimal places

- Categories: army, defensive

### strategic_bomb_visibility

- Number with 0 decimal places

- Categories: air

### strike_force_movement_org_loss

- Number with 2 decimal places

- Categories: naval, unit_leader, aggressive

### sub_retreat_speed

- Number with 0 decimal places

- Categories: naval, unit_leader, defensive

### subjects_autonomy_gain

- Number with 2 decimal places

- Categories: autonomy

### submarine_attack

- Number with 1 decimal places

- Categories: naval, unit_leader, aggressive

### subversive_activites_upkeep

- Number with 0 decimal places

- Categories: country

### supply_combat_penalties_on_core_factor

- Number with 1 decimal places

- Categories: army, aggressive

### supply_consumption_factor

- Number with 1 decimal places

- Categories: army, defensive, aggressive

### supply_factor

- Number with 0 decimal places

- Categories: country, state

### supply_node_range

- Number with 0 decimal places

- Categories: country

### surrender_limit

- Number with 2 decimal places

- Categories: country

### target_sabotage_factor

- Number with 0 decimal places

- Categories: intelligence_agency

### targeted_legitimacy_daily

- Number with 2 decimal places

- Categories: government_in_exile

### tech_air_damage_factor

- Number with 2 decimal places

- Categories: country, war_production

### temporary_state_resource_<Resource>

-

Description: Temporary state resource.

-

Number with 0 decimal places

-

Categories: state

-

Modified types: aluminium, chromium, coal, oil, rubber, steel, tungsten

### terrain_penalty_reduction

- Number with 1 decimal places

- Categories: army, defensive

### terrain_trait_xp_gain_factor

- Number with 2 decimal places

- Categories: naval, country, army

### thermonuclear_production

- Boolean

- Categories: country

### thermonuclear_production_factor

- Number with 0 decimal places

- Categories: country

### trade_cost_for_target_factor

- Number with 2 decimal places

- Categories: country

### trade_opinion_factor

- Number with 2 decimal places

- Categories: country, war_production

### training_time_army

- Number with 1 decimal places

- Categories: army, war_production

### training_time_army_factor

- Number with 1 decimal places

- Categories: army, war_production

### training_time_factor

- Number with 2 decimal places

- Categories: army, aggressive

### trait_<Trait>_xp_gain_factor

### transport_capacity

- Number with 0 decimal places

- Categories: naval

### truck_attrition

- Number with 2 decimal places

- Categories: country, state

### truck_attrition_factor

- Number with 0 decimal places

- Categories: country, state

### underway_replenishment_convoy_cost

- Number with 2 decimal places

- Categories: country

### underway_replenishment_range

- Number with 2 decimal places

- Categories: country

### unit_<Unit>_design_cost_factor

### unit_leader_as_advisor_cp_cost_factor

- Number with 1 decimal places

- Categories: unit_leader, country

### unit_medal_effectiveness

- Number with 0 decimal places

- Categories: country

### unit_upkeep_attrition_factor

- Number with 0 decimal places

- Categories: army

### war_stability_factor

- Number with 2 decimal places

- Categories: country

### war_support_factor

- Number with 2 decimal places

- Categories: country

### war_support_reduction_on_damage

- Number with 1 decimal places

- Categories: army, defensive

### war_support_weekly

- Number with 2 decimal places

- Categories: country

### war_support_weekly_factor

- Number with 2 decimal places

- Categories: country

### weekly_bombing_war_support

- Number with 2 decimal places

- Categories: country

### weekly_casualties_war_support

- Number with 2 decimal places

- Categories: country

### weekly_convoys_war_support

- Number with 2 decimal places

- Categories: country

### weekly_manpower

- Number with 0 decimal places

- Categories: country, war_production

### winter_attrition

- Number with 1 decimal places

- Categories: army, aggressive

### winter_attrition_factor

- Number with 1 decimal places

- Categories: army, aggressive

### wounded_chance_factor

- Number with 1 decimal places

- Categories: unit_leader

---

## Script Collection Input Documentation

> 源文件: script_collection_input_documentation.md
### Table of Content

- collection NAME

- constant NAME

- game all_countries

- game all_possible_countries

- game all_states

- game scope

### collection NAME

Use a named collection as input.

#### Example

Checks if there are more than 42 members in the collection named "my_named_collection".

```pdx
collection_size = {
    input = collection:my_named_collection
    value > 42
}
```

### constant NAME

Use a constant as input.

#### Example

Checks if there are more than 42 members in the collection named "my_named_collection".

```pdx
collection_size = {
	input = constant:my_constant
	value > 42
}
```

### game all_countries

All existing countries (including government in exile).

#### Example

```pdx
has_resources_in_collection = {
	collection = game:all_countries
	resource = steel
	amount > 799
	extracted = yes
}
```

### game all_possible_countries

All countries (including those that doesn't exist).

#### Example

```pdx
has_resources_in_collection = {
	collection = collection:all_possible_countries
	resource = steel
	amount > 799
	extracted = yes
}
```

### game all_states

All existing states.

#### Example

Check if there are more than 42 states in the game.

```pdx
collection_size = {
	input = game:all_states
	value > 42
}
```

### game scope

Current scope object.

#### Example

Check if there are more than 42 members in the faction of the current scope (assumes current scope is country scope).

```pdx
collection_size = {
    input = {
        input = game:scope
        operators = { faction_members }
    }
	value > 42
}
```

---

## Script Collection Operator Documentation

> 源文件: script_collection_operator_documentation.md
### Table of Content

- controlled_states

- country_and_all_subjects

- faction_members

- limit = PAYLOAD

- owned_states

### controlled_states

All states controlled by the current country.

Will be used to localize if used as first operator after an input that accepts operator localization.

#### Example

```pdx
collection_size = {
    input = game:all_countries
    operators = { controlled_states }
    value > 5
}
```

### country_and_all_subjects

The current country and all its subjects.
If the country has no subjects, then the collection will only contain the country itself.

Will be used to localize if used as first operator after an input that accepts operator localization.

#### Example

```pdx
collection_size = {
    input = game:scope
    operators = { country_and_all_subjects }
    value > 1
}
```

### faction_members

Gets all the faction members of the provided country (including the country itself).
The collection will be empty if there are no faction members.

Will be used to localize if used as first operator after an input that accepts operator localization.

#### Example

```pdx
collection_size = {
    input = game:all_countries
    operators = { faction_members }
    value > 3
}
```

### limit = PAYLOAD

Filters the collection by a trigger.

#### Example

```pdx
collection_size = {
    input = game:all_countries
    operators = { trigger = { has_government = democratic } }
    value > 2
}
```

### owned_states

All states owned states by the current country.

Will be used to localize if used as first operator after an input that accepts operator localization.

#### Example

```pdx
collection_size = {
    input = game:all_countries
    operators = { owned_states }
    value > 5
}
```

---

## Script Concepts Documentation

> 源文件: script_concept_documentation.md
### Table of Content

- Bindable Localization

- Collections

- Contextual Localization

- Formatted Localization

- Math Expressions

- Script Constants

### Bindable Localization

Bindable localization is a modular way of binding localization parameters in script for the specified localization key.
Any variable that accepts a bindable localization accepts the following:

- A formatted localization .

- A bound localization object.

The bound localization object has the following members:

- `localization_key = KEY`: The localization key that is used for the object.

- `PARAMETER = BINDABLE_LOC`: A parameter to the localization key that is replaced with the localized version `BINDABLE_LOC`,
where `BINDABLE_LOC` is a bound localization object itself.

#### Examples

The following are example usages where the `tooltip` is a bindable localization:

```pdx
tooltip = MY_TOOLTIP # Simple loc key tooltip

#### Loc entries
MY_TOOLTIP = "This is a tooltip"

#### Localized result
This is a tooltip
```

```pdx
tooltip = {
	localization_key = MY_TOOLTIP # Root look key
	IMPORTANT_QUESTION = { # ID IMPORTANT_QUESTION in MY_TOOLTIP will get value:
		localization_key = MEANING_OF_LIFE # Root loc key in IMPORTANT_QUESTION
		ANSWER = "42" # ID ANSWER in IMPORTANT_QUESTION will get value 42
	}
	THE_REST_IS = UNIMPORTANT
}

#### Loc entries
MY_TOOLTIP = "The thing everyone wonders is if $IMPORTANT_QUESTION$. The rest is $THE_REST_IS$."
MEANING_OF_LIFE = "the meaning of life is $ANSWER$"
UNIMPORTANT = "unimportant"

#### Result
The thing everyone wonders is if the meaning of life is 42. The rest is unimportant.
```

```pdx
# Using a formatter
custom_effect_tooltip = idea_desc|canadian_pacific_railway
```

### Collections

Collections are a collection of game objects of the same type, just like the game arrays.
However, unlike arrays they support operations to transform, expand or filter the original
collection in a unified and efficient way. In many cases, using arrays in combinations with
triggers can achieve the same results as collections. However, in quite a few of them, collections
are expected to be more efficient and easier to script. For example, checking that the number of
owned states within the faction is larger than 42 would require doing an implicit loop over all faction members
(using an all of trigger) and adding the number of owned states to a temporary variable.
Finally, that variable would be compared to whatever value is needed. To make it clear to the
player that probably needs a custom tooltip as well. With collections, you could achieve the
same result with a single trigger:

```pdx
collection_size = {
	input = {
		input = game:scope
		operators = { faction_members owned_states }
		name = "States owned by any faction member"
	}
	value > 42
}
```

#### Collection structure

A collection contains three properties `input`, `operators` and `name`.
Where both `operators` and `name` are optional.

- `input` is the original set of item to use as the base of the collection.
All available inputs can be found in their documentation .

- `operators` are all the operations that can be applied to the collection in order.
To generate the desired set of game items. All operators are documented here .

- `name` is the name of the collection. It is used to describe the collection where it is used.

A collection is built from the `input` and the `operators` by going through all the items
in the input and apply all the operators to that item in order. So in the example of the
owned states within the faction, the collections input is the current scope (which we
assume is a country). So for each country in the scope (one), the `faction_members operator is applied, that yields all the members of the faction (including the country itself). Now for every country in the faction, the operator`owned_states` is applied.
This generates a set of states owned by the faction members.

#### Shorthand notations

There is currently one shorthand notation for collections: Using only input. This allows you only provide
the input to the collection instead of the complete object. For example, the following collections are equivalent:

```pdx
my_collection = {
	input = game:all_states
}

my_collection = game:all_states
```

#### Uniqueness of game items

There is one pitfall that should be noted, there is no guarantee that the objects in
the collection is unique. So if we for example replace the `owned_states` operator with
a `core_states` operator, the collection will contain the same state multiple times if
multiple faction members has core of the same state.

#### Named collections

A named collection is a collection that is defined in the collections database. It has a unique name
and can be used as input in other collections. For more information see the input documentation .

#### Localization of collections

A collection is localized using the `name` property. If the collection has no name, it will use the name of the input
collection.

### Contextual Localization

Contextual localization is a way to access data from Localization Objects when localizing a string.
The concept differs slightly from standard values ($VAL$) that can be injected into the localization string by allowing the localization string
to select which properties to add to the resulting string and where.
When a string is contextually localized with a localization object, then there's one root object (either a Scope or Localization Environment .
In general this object can only be used for two purposes: Accessing other objects and getting the current date.

The documentation for the different localization objects can be found at Localization Objects .

#### Using a localization object

The localization objects are used with the following syntax: `[(Object.)+Property]`.
`(Object.)+` refers to a sequence of at least one object accessor and `Property` is the property
that is accessed by the last object in the sequence. For example, if the localization string is localized with an Character object
the following queries would get the character's name and the name of the country that the character belongs to `[Character.GetName]`
and `[Character.Owner.GetName]`, respectively.

#### Condition in contextual localization

Conditions in contextual localization can be used to check if objects are null or not. The basic syntax for the condition is `[(OBJECT ? TRUE_CASE : FALSE_CASE)]`.
Where:

- `OBJECT` is any object you can use to access a property from (for example, `Character` and `Character.Owner` are valid objects).

- `TRUE_CASE` and `FALSE_CASE` are what is to be localized if `OBJECT` is not null and null, respectively. These can hold one of the following values:

- `'LOC_KEY` - A localization key (`LOC_KEY`, note the prepending `'` that means that it's a localization key) that will be localized using the same context as the root contextual localization.

- `(OBJECT.)+Property` - Standard access of a property from an object (discards the object before the `?`). `(OBJECT.)+` stands for a sequence of at least one object, with dots as separators.

- (true case only) `.(OBJECT.)*Property` - Continue that object sequence from the object before the `?`. `(OBJECT.)*` stands for a potentially empty sequence of objects with dots as separators. This is more efficient than the second option since it will not redo the object getters before the `?`.

#### Relation to Event Scopes

When a localization string is localized from a scoped context (for example effects or triggers), then the root Scope is created
from the event scope of that context. For example, an effect that creates a trade route between two countries `FROM` and `THIS`
could be localized with: `LOC_KEY: "Creates a trade route between [FROM.GetName] and [THIS.GetName]"`. For more information on
how the scope accessors `FROM`, `THIS`, `PREV` and `ROOT` works on `Scope` see TODO: Add link.

#### Documentation of localized objects

In general a scoped context (for example, effects and triggers) are localized using a Scope object based on the scope of that context.
However, there are legacy systems where this may not hold. For other places where localization keys are provided, please see the documentation
for which localization objects that are defined for that context.

### Formatted Localization

Formatted localization is a concept for generating texts based on a specific token. It can for example, be used to
generate a description of an idea from the ideas token. A formatted localization entry also accepts standard localization keys
and raw localization strings giving the following allowed options:

- A localization tag.

- A string (can for example be used to inject things based on the Localization Scope Object if one exists).

- A formatter and it's associated tag.

Documentation for the existing formatters can be found at Localization formatter .

#### Example

```pdx
# Using a  formatter
custom_effect_tooltip = idea_desc|canadian_pacific_railway

# Using a standard loc key
custom_effect_tooltip = WHILE_FOCUSING

# Using a loc string with a localization scope object
custom_effect_tooltip = "[ROOT.GetName]"
```

### Math Expressions

Math expressions allow for mathematical calculations using constants, scoped variables and mathematical functions.
Using math expressions is expected to be more performant than using temporary variables for calculations.

All math expressions are based on fixed point arithmetic. For boolean operations, 0.0 is considered false and any
other value is considered true. All operators that return a boolean value will return 1.0 for true and 0.0 for false.

A list of math functions can be found here .

#### Syntax

Math expressions use a base value (`value = ...`) that is then modified by sequential statements.
Statements can either be:

- No argument statement (e.g. `round = yes`) that simply applies an operation to the accumulator.

- Simple statements that takes one or more math expression as argument (e.g. `add = 5`, `clamp = { min = 0 max = 100 }`).

- Control flow statements that take a block of statements as argument (e.g. `if = { limit = { value = x greater_than = 10 } add = 100 }`).

- Collection iterators that takes a named collection and a block of modification statements to apply for each element. The collection elements will be scoped to.

#### Error Handling

If a math expression fails to parse properly, it will be replaced with the value 0.0 for runtime operations.

#### Examples

```pdx
{ value = num_cavalry
  add = num_motorized
  add = num_mechanized
  greater_than = { value = num_units  multiply = 0.4 }
}
```

### Script Constants

Script constants are a way to define constants in scripts that can be reused in any script file (except for other script constants files).
In general, script constants can be used instead of the script macro operator `@` that is file local.
Note that the script constants has a negligible load time impact and no runtime performance cost.
Like many other concepts, the script constant is only supported where explicitly stated that it is supported. However, all scoped variables
accepts script constants that are pointing to a single fixed point value, by using the prefix `constant:`.

#### Reloading

A script constant is a bit specific when it comes to reloading the database.
It's not enough to reload the script constant database itself since script constants are injected into the script on load.
Instead one have to first reload the script constant database, and then reload the database that uses the script constant.

#### Example

In the script constant file, the following constant file definition is made:

```pdx
numeric_constants = {
    schema = {
        any_key = yes
        data = fixed_point # floating point
    }
	pi = 3.14159
	e = 2.71828
}
```

These can then be used in a script file like this:

```pdx
some_scoped_variable = constant:numeric_constants.pi
some_fixed_point_supporting_constants = numeric_constants.e
```

---

## Script Math Functions

> 源文件: script_math_functions.md
### Table of Content

- <

- >

- add

- and

- atan

- atan2

- clamp

- cos

- divide

- equals

- every_collection

- greater_than_or_equals

- if

- lerp

- less_than_or_equals

- log

- max

- min

- mod

- multiply

- not

- not_equals

- or

- pow

- root

- round

- sin

- subtract

- tan

- xor

### <

Returns 1 if the accumulator is less than the value, otherwise 0.

#### Example

```pdx
{ value = 2  less_than = 5 }
```

### >

Returns 1 if the accumulator is greater than the value, otherwise 0.

#### Example

```pdx
{ value = 10  greater_than = 5 }
```

### add

Adds a value to the accumulator.

#### Example

```pdx
{ value = 5.0  add = num_factories }
```

### and

Returns 1 if both the accumulator and the value are non-zero, otherwise 0.

#### Example

```pdx
{ value = 1  and = 1 }
```

### atan

Sets the accumulator to the arctangent of itself. The result is expressed in radians.

Note: this is computed with a numerical approximation and may be off by a few hundredths of a radian. Follow with `round = yes` if you need an exact result.

#### Example

```pdx
{ value = 1  atan = yes }
```

### atan2

Sets the accumulator to the quadrant-aware arctangent atan2(y, x), where the accumulator is y and the value is x. The result is expressed in radians.

Note: this is computed with a numerical approximation and may be off by a few hundredths of a radian; follow with `round = yes` if you need an exact result. The degenerate case atan2(0, 0) returns roughly pi/2 rather than 0.

#### Example

```pdx
{ value = 1  atan2 = 1 }
```

### clamp

Clamps the accumulator between a minimum and maximum bound. Note that arguments are order sensitive.

#### Example

```pdx
{ value = num_units  clamp = { min = 0 max = 100 } }
```

### cos

Sets the accumulator to the cosine of itself. The angle is expressed in radians.

#### Example

```pdx
{ value = 0  cos = yes }
```

### divide

Divides the accumulator by a value.

#### Example

```pdx
{ value = 100  divide = 5 }
```

### equals

Returns 1 if the accumulator equals the value, otherwise 0.

#### Example

```pdx
{ value = 7  equals = 7 }
```

### every_collection

Iterates over a named collection, applying statements to the accumulator for each element.

#### Example

```pdx
{ value = 0
  every_collection = {
    named_collection = my_collection
    add = element_value } }
```

### greater_than_or_equals

Returns 1 if the accumulator is greater than or equal to the value, otherwise 0.

#### Example

```pdx
{ value = 5  greater_than_or_equals = 5 }
```

### if

Conditional statement that modifies the accumulator based on a condition.
Note that the limit is a math expression. It is considered true if the value is anything but 0.

#### Example

```pdx
{ value = x
  if = { limit = { value = x  greater_than = 10 }  add = 100 }
  else = { subtract = 1 } }
```

### lerp

Linearly interpolates from the accumulator towards `to` by `alpha`, where alpha is clamped between 0 and 1. An alpha of 0 keeps the accumulator, 1 returns `to`.

#### Example

```pdx
{ value = 10  lerp = { to = 20  alpha = 0.5 } }
```

### less_than_or_equals

Returns 1 if the accumulator is less than or equal to the value, otherwise 0.

#### Example

```pdx
{ value = 5  less_than_or_equals = 5 }
```

### log

Sets the accumulator to its logarithm in the given base.

Note: this is computed with a numerical approximation and may produce small rounding errors (e.g. 3.00001 instead of 3). Follow with `round = yes` if you need an exact integer result.

#### Example

```pdx
{ value = 1000  log = 10 }
{ value = 1000  log = 10  round = yes }
```

### max

Sets the accumulator to the maximum of itself and the value.

#### Example

```pdx
{ value = 9  max = 15 }
```

### min

Sets the accumulator to the minimum of itself and the value.

#### Example

```pdx
{ value = 9  min = 4 }
```

### mod

Sets the accumulator to the remainder of dividing it by the value.

#### Example

```pdx
{ value = 17  mod = 5 }
```

### multiply

Multiplies the accumulator by a value.

#### Example

```pdx
{ value = 2.3  multiply = num_units }
```

### not

Returns 1 if the accumulator is zero, otherwise 0.

#### Example

```pdx
{ value = 0  not = yes }
```

### not_equals

Returns 1 if the accumulator does not equal the value, otherwise 0.

#### Example

```pdx
{ value = 7  not_equals = 5 }
```

### or

Returns 1 if either the accumulator or the value is non-zero, otherwise 0.

#### Example

```pdx
{ value = 0  or = 1 }
```

### pow

Raises the accumulator to the given power.

Integer exponents are computed exactly by repeated multiplication. Fractional exponents (e.g. `pow = 0.5`) use a numerical approximation and may produce small rounding errors; follow with `round = yes` if you need an exact integer result.

#### Example

```pdx
{ value = 2  pow = 10 }
{ value = 2  pow = 10  round = yes }
```

### root

Takes the root of the accumulator. The argument is the degree of the root, so 2 gives the square root, 3 the cube root and so on.

Note: this is a numerical approximation and may produce small rounding errors (e.g. 4.00001 instead of 4). Follow with `round = yes` if you need an exact integer result.

#### Example

```pdx
{ value = 16  root = 2 }
{ value = 27  root = 3 }
{ value = 16  root = 2  round = yes }
```

### round

Rounds the accumulator to the nearest integer.

#### Example

```pdx
{ value = 3.7  round = yes }
```

### sin

Sets the accumulator to the sine of itself. The angle is expressed in radians.

#### Example

```pdx
{ value = 0  sin = yes }
```

### subtract

Subtracts a value from the accumulator.

#### Example

```pdx
{ value = 20  subtract = 5 }
```

### tan

Sets the accumulator to the tangent of itself. The angle is expressed in radians.

#### Example

```pdx
{ value = 0  tan = yes }
```

### xor

Returns 1 if exactly one of the accumulator and the value is non-zero, otherwise 0.

#### Example

```pdx
{ value = 1  xor = 0 }
```

---

## Triggers Documentation

> 源文件: triggers_documentation.md
### Table of Content

- 

```pdx
Check number of units commanded by the unit leader
 num_units > 2
```

ACE

- CHARACTER

- COMBATANT

- COUNTRY

- FACTION

- INDUSTRIAL_ORG

- OPERATION

- PURCHASE_CONTRACT

- RAID_INSTANCE

- SPECIAL_PROJECT

- STATE

- STRATEGIC_REGION

- any

### Triggers for scope ACE

- hidden_trigger

- is_female

- meta_trigger

### Triggers for scope CHARACTER

- advisor_can_be_fired

- attack_skill_level

- average_stats

- can_be_captured

- can_be_country_leader

- can_select_trait

- defense_skill_level

- has_ability

- has_advisor_role

- has_air_ledger

- has_army_ledger

- has_character_flag

- has_dynamic_modifier

- has_id

- has_ideology

- has_ideology_group

- has_nationality

- has_navy_ledger

- has_scientist_level

- has_trait

- has_unit_leader_flag

- hidden_trigger

- is_active_scientist

- is_advisor

- is_air_chief

- is_army_chief

- is_army_leader

- is_assigned

- is_border_war

- is_character

- is_character_slot

- is_corps_commander

- is_country_leader

- is_exiled_leader

- is_exiled_leader_from

- is_female

- is_field_marshal

- is_general_captured

- is_high_command

- is_hired_as_advisor

- is_in_state

- is_leading_army

- is_leading_army_group

- is_leading_army_in_province

- is_leading_volunteer_group

- is_leading_volunteer_group_with_original_country

- is_navy_chief

- is_navy_leader

- is_operative

- is_operative_captured

- is_political_advisor

- is_promoted_from_unit

- is_scientist_injured

- is_theorist

- is_unit_leader

- logistics_skill_level

- meta_trigger

- not_already_hired_except_as

- num_units

- operative_leader_mission

- operative_leader_operation

- planning_skill_level

- skill

- tag

### Triggers for scope COMBATANT

- armor

- attack_skill_level

- average_stats

- can_select_trait

- defense_skill_level

- dig_in

- fastest_unit

- frontage_full

- hardness

- has_artillery_ratio

- has_carrier_airwings_in_own_combat

- has_carrier_airwings_on_mission

- has_cavalry_ratio

- has_combat_modifier

- has_flanked_opponent

- has_max_planning

- has_reserves

- has_trait

- has_unit_type

- hidden_trigger

- is_amphibious_invasion

- is_attacker

- is_border_war

- is_defender

- is_fighting_air_units

- is_fighting_in_terrain

- is_fighting_in_weather

- is_leading_volunteer_group

- is_leading_volunteer_group_with_original_country

- is_winning

- less_combat_width_than_opponent

- logistics_skill_level

- meta_trigger

- min_planning

- night

- phase

- planning_skill_level

- province_vp

- recon_advantage

- reserves

- skill

- skill_advantage

- tag

- temperature

### Triggers for scope COUNTRY

- agency_upgrade_number

- ai_has_role_division

- ai_has_role_template

- ai_irrationality

- ai_liberate_desire

- ai_wants_divisions

- all_active_scientist

- all_allied_country

- all_army_leader

- all_character

- all_controlled_state

- all_core_state

- all_enemy_country

- all_guaranteed_country

- all_military_industrial_organization

- all_navy_leader

- all_neighbor_country

- all_occupied_country

- all_operative_leader

- all_owned_state

- all_purchase_contracts

- all_scientists

- all_subject_countries

- all_unit_leader

- alliance_naval_strength_ratio

- alliance_strength_ratio

- amount_manpower_in_deployment_queue

- amount_research_slots

- amount_taken_ideas

- any_active_scientist

- any_allied_country

- any_army_leader

- any_character

- any_claim

- any_controlled_state

- any_core_state

- any_country_division

- any_enemy_country

- any_guaranteed_country

- any_home_area_neighbor_country

- any_military_industrial_organization

- any_navy_leader

- any_neighbor_country

- any_occupied_country

- any_operative_leader

- any_owned_state

- any_purchase_contract

- any_scientist

- any_subject_country

- any_unit_leader

- any_war_score

- army_manpower_in_state

- building_count_trigger

- can_assign_supportive_scientist_to_faction

- can_be_country_leader

- can_declare_war_on

- can_research

- casualties

- casualties_inflicted_by

- casualties_k

- civilwar_target

- command_power

- command_power_daily

- compare_autonomy_progress_ratio

- compare_autonomy_state

- compare_ideology_with_faction

- compare_intel_with

- conscription_ratio

- controls_province

- controls_state

- convoy_threat

- core_compliance

- core_resistance

- count_in_collection

- current_conscription_amount

- days_since_capitulated

- decryption_progress

- divisions_in_border_state

- divisions_in_state

- enemies_naval_strength_ratio

- enemies_strength_ratio

- energy_ratio

- estimated_intel_max_armor

- estimated_intel_max_piercing

- exists

- faction_goal_fulfillment

- faction_influence_rank

- faction_influence_ratio

- faction_influence_score

- faction_manifest_fulfillment

- faction_power_projection

- faction_upgrade_level

- fighting_army_strength_ratio

- focus_progress

- foreign_manpower

- fuel_ratio

- garrison_manpower_need

- get_highest_scored_country_temp

- get_sorted_scored_countries_temp

- get_supply_vehicles_temp

- gives_military_access_to

- has_active_mission

- has_active_rule

- has_added_tension_amount

- has_air_experience

- has_allowed_idea_with_traits

- has_annex_war_goal

- has_any_captured_general

- has_any_general_captured_by

- has_any_grand_doctrine

- has_any_license

- has_any_power_balance

- has_army_experience

- has_army_manpower

- has_army_size

- has_attache

- has_attache_from

- has_autonomy_state

- has_available_idea_with_traits

- has_bombing_war_support

- has_border_war

- has_border_war_with

- has_breakthrough_points

- has_built

- has_capitulated

- has_captured_operative

- has_casualties_war_support

- has_character

- has_civil_war

- has_collaboration

- has_completed_faction_goal

- has_completed_focus

- has_completed_goal

- has_completed_subdoctrine

- has_completed_track

- has_contested_owner

- has_convoys_war_support

- has_core_occupation_modifier

- has_cosmetic_tag

- has_country_custom_difficulty_setting

- has_country_flag

- has_country_leader

- has_country_leader_ideology

- has_country_leader_with_trait

- has_damaged_buildings

- has_decision

- has_defensive_war

- has_defensive_war_with

- has_deployed_air_force_size

- has_design_based_on

- has_doctrine

- has_done_agency_upgrade

- has_dynamic_modifier

- has_elections

- has_enemy_naval_control

- has_enough_influence_for_leadership

- has_equipment

- has_facility_specialization

- has_faction_goal

- has_faction_military_unlocked

- has_faction_research_unlocked

- has_faction_template

- has_finished_collecting_for_operation

- has_focus_tree

- has_full_control_of_state

- has_government

- has_guaranteed

- has_idea

- has_idea_with_trait

- has_industry_to_become_leader

- has_intelligence_agency

- has_legitimacy

- has_license

- has_manpower

- has_manpower_for_recruit_change_to

- has_manpower_to_become_leader

- has_market_access_with

- has_mastery

- has_mastery_level

- has_military_access_to

- has_military_industrial_organization

- has_mined

- has_mines

- has_naval_control

- has_naval_invasion_against_state

- has_navy_experience

- has_navy_size

- has_non_aggression_pact_with

- has_offensive_war

- has_offensive_war_with

- has_offensive_war_without_friend

- has_operation_token

- has_opinion

- has_opinion_modifier

- has_political_power

- has_power_balance

- has_relation_modifier

- has_resources_in_collection

- has_resources_in_country

- has_resources_rights

- has_scientist_specialization

- has_shine_effect_on_focus

- has_stability

- has_subdoctrine_in_track

- has_subject

- has_tactic

- has_tech

- has_tech_bonus

- has_template

- has_template_ai_majority_unit

- has_template_containing_unit

- has_template_majority_unit

- has_terrain

- has_truce_with

- has_unit_leader

- has_volunteers_amount_from

- has_war

- has_war_support

- has_war_together_with

- has_war_with

- has_war_with_major

- has_war_with_wargoal_against

- has_wargoal_against

- hidden_trigger

- ic_ratio

- ideology_support_trigger

- intel_level_over

- is_active_decryption_bonuses_enabled

- is_ai

- is_ally_with

- is_cryptology_department_active

- is_decrypting

- is_dynamic_country

- is_embargoed_by

- is_embargoing

- is_exile_host

- is_exiled_in

- is_faction_leader

- is_female

- is_fully_decrypted

- is_government_in_exile

- is_guaranteed_by

- is_hosting_exile

- is_in_faction

- is_in_faction_with

- is_in_peace_conference

- is_in_tech_sharing_group

- is_justifying_wargoal_against

- is_leader_visible

- is_lend_leasing

- is_licensing_any_to

- is_licensing_to

- is_major

- is_neighbor_of

- is_on_same_continent_as

- is_owner_neighbor_of

- is_preparing_operation

- is_puppet

- is_puppet_of

- is_researching_technology

- is_running_operation

- is_special_project_being_researched

- is_special_project_completed

- is_spymaster

- is_staging_coup

- is_subject

- is_subject_of

- is_target_of_coup

- land_doctrine_level

- longest_war_length

- manpower_per_military_factory

- meta_trigger

- mine_threat

- naval_strength_comparison

- naval_strength_ratio

- network_national_coverage

- network_strength

- num_battalions_in_states

- num_divisions

- num_divisions_in_states

- num_faction_members

- num_fake_intel_divisions

- num_finished_operations

- num_free_operative_slots

- num_nukes_being_dropped

- num_nukes_left_to_drop

- num_occupied_states

- num_of_available_civilian_factories

- num_of_available_military_factories

- num_of_available_naval_factories

- num_of_civilian_factories

- num_of_civilian_factories_available_for_projects

- num_of_controlled_factories

- num_of_controlled_states

- num_of_factories

- num_of_military_factories

- num_of_naval_factories

- num_of_nukes

- num_of_operatives

- num_of_owned_factories

- num_of_supply_nodes

- num_operative_slots

- num_planes_stationed_in_regions

- num_researched_technologies

- num_subjects

- num_tech_sharing_groups

- occupation_law

- original_research_slots

- original_tag

- owns_any_state_of

- owns_state

- pc_current_score

- pc_is_forced_government

- pc_is_forced_government_by

- pc_is_forced_government_to

- pc_is_liberated

- pc_is_loser

- pc_is_on_same_side_as

- pc_is_on_winning_side

- pc_is_puppeted

- pc_is_puppeted_by

- pc_is_winner

- pc_total_score

- political_power_daily

- political_power_growth

- received_expeditionary_forces

- resource_count_trigger

- ships_in_area

- ships_in_state_ports

- stockpile_ratio

- strength_ratio

- surrender_progress

- tag

- target_conscription_amount

- war_length_with

### Triggers for scope FACTION

- hidden_trigger

- meta_trigger

### Triggers for scope INDUSTRIAL_ORG

- has_mio_equipment_type

- has_mio_flag

- has_mio_number_of_completed_traits

- has_mio_policy

- has_mio_policy_active

- has_mio_research_category

- has_mio_size

- has_mio_trait

- hidden_trigger

- is_military_industrial_organization

- is_mio_assigned_to_task

- is_mio_available

- is_mio_trait_available

- is_mio_trait_completed

- is_mio_visible

- meta_trigger

### Triggers for scope OPERATION

- all_operative_leader

- any_operative_leader

- hidden_trigger

- is_operation_type

- meta_trigger

### Triggers for scope PURCHASE_CONTRACT

- buyer

- contract_contains_equipment

- deal_completion

- hidden_trigger

- meta_trigger

- seller

### Triggers for scope RAID_INSTANCE

- hidden_trigger

- meta_trigger

### Triggers for scope SPECIAL_PROJECT

- has_project_flag

- hidden_trigger

- meta_trigger

### Triggers for scope STATE

- all_claimant

- all_neighbor_state

- any_country_with_core

- any_neighbor_state

- any_province_building_level

- any_state_division

- area

- building_count_trigger

- can_construct_building

- compliance

- compliance_speed

- days_since_last_strategic_bombing

- distance_to

- free_building_slots

- has_active_resistance

- has_border_war

- has_border_war_with

- has_contested_owner

- has_dynamic_modifier

- has_occupation_modifier

- has_resistance

- has_resources_amount

- has_resources_rights

- has_state_category

- has_state_flag

- hidden_trigger

- impassable

- is_border_conflict

- is_capital

- is_claimed_by

- is_coastal

- is_controlled_by

- is_core_of

- is_demilitarized_zone

- is_fully_controlled_by

- is_in_home_area

- is_island_state

- is_on_continent

- is_on_same_continent_as

- is_one_state_island

- is_owned_and_controlled_by

- is_owned_by

- meta_trigger

- non_damaged_building_level

- num_owned_neighbour_states

- occupation_law

- occupied_country_tag

- pc_does_state_stack_demilitarized

- pc_does_state_stack_dismantled

- pc_is_state_claimed

- pc_is_state_claimed_and_taken_by

- pc_is_state_claimed_by

- pc_is_state_outside_influence_for_winner

- region

- resistance

- resistance_speed

- resistance_target

- resource_count_trigger

- state

- state_and_terrain_strategic_value

- state_population

- state_population_k

- state_strategic_value

### Triggers for scope STRATEGIC_REGION

- hidden_trigger

- meta_trigger

### Triggers for scope any

- add_to_temp_array

- add_to_temp_variable

- all_collection_elements

- all_country

- all_country_of

- all_country_with_original_tag

- all_of

- all_of_scopes

- all_other_country

- all_state

- always

- and

- any_collection_element

- any_country

- any_country_of

- any_country_with_original_tag

- any_country_with_original_tag_of

- any_of

- any_of_scopes

- any_other_country

- any_other_country_of

- any_other_country_with_original_tag_of

- any_state

- any_state_in

- any_state_of

- can_build_railway

- career_profile_check_medal

- career_profile_check_playthrough_ratio

- career_profile_check_playthrough_value

- career_profile_check_points

- career_profile_check_ratio

- career_profile_check_ribbon

- career_profile_check_value

- career_profile_has_player_flag

- career_profile_set_temp_playthrough_variable

- career_profile_set_temp_variable

- check_expr

- check_variable

- clamp_temp_variable

- clear_temp_array

- collection_contains

- collection_size

- count_triggers

- country_exists

- custom_override_tooltip

- custom_trigger_tooltip

- date

- debug_math_expr

- difficulty

- divide_temp_variable

- find_highest_in_array

- find_lowest_in_array

- game_rules_allow_achievements

- has_any_custom_difficulty_setting

- has_border_war_between

- has_completed_custom_achievement

- has_custom_difficulty_setting

- has_dlc

- has_event_target

- has_game_rule

- has_global_flag

- has_power_balance_modifier

- has_railway_connection

- has_railway_level

- has_rule

- has_start_date

- has_variable

- if

- is_debug

- is_historical_focus_on

- is_in_array

- is_ironman

- is_power_balance_in_range

- is_power_balance_side_active

- is_tutorial

- log

- modulo_temp_variable

- multiply_temp_variable

- not

- num_of_career_profile_points

- or

- pc_turn

- power_balance_daily_change

- power_balance_value

- power_balance_weekly_change

- print_variables

- remove_from_temp_array

- resize_temp_array

- round_temp_variable

- scope_exists

- set_temp_variable

- set_temp_variable_to_random

- subtract_from_temp_variable

- threat

### add_to_temp_array

- Supported Scopes: any

- Supported Targets: none

```pdx
Adds an element to a temporary array
Example: add_to_temp_array = {
	array = array_name
	value = 42 #optional, if not defined adds scope
	index = 3 #optional, default is end. otherwise elements are shifted
}
#shorter usage: add_to_temp_array = { array_name = 42 }
```

### add_to_temp_variable

- Supported Scopes: any

- Supported Targets: none

Adds a value, a variable, or a math expression to a temporary variable.

#### Examples

```pdx
add_to_temp_variable = { num_dogs = 42 }
add_to_temp_variable = {
	num_dogs = { value = num_cats  multiply = 2 }
}
```

### advisor_can_be_fired

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Return true if the character has an advisor role and they can be fired.
Warning: will return false if the character has no advisor role or it does not match the input slot. You should use has_advisor_role trigger first to really test the can_be_fired flag.

Examples:
some_character_scope = {
  advisor_can_be_fired = {
    slot = political_advisor # mandatory if the character has several advisor role
  }
}

some_character_scope = {
  advisor_can_be_fired = yes # or no
}
```

### agency_upgrade_number

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks the number of upgrade done in the intelligence agency.
agency_upgrade_number > 4
```

### ai_has_role_division

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if the ai controlled country has any fielded divisions for a specific role
```

### ai_has_role_template

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if the ai controlled country has any template for a specific role
```

### ai_irrationality

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check the ai irrationality value
```

### ai_liberate_desire

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check what liberation desire the country has towards a specified country
```

### ai_wants_divisions

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Will compare towards the amount of divisions an ai wants to have.
```

### all_active_scientist

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if all active scientists of the Country in scope matches the triggers.
ex: GER = {
  all_active_scientists = {
	tooltip = my_loc_key # Optional
     ... Character scope triggers ...
  }
}
```

### all_allied_country

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Check if all allied countries meet the trigger. Does not include the country itself. tooltip=key can be defined to override title
```

### all_army_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if All Army Leader of the Country in scope match the triggers.
tooltip=key can be defined to override title.
ex: GER = {
  all_army_leader = {
	tooltip = my_loc_key # Optional
	include_invisible = yes # Optional - default = no
    ... character scope triggers ...
  }
}
```

### all_character

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if all characters meets the trigger. tooltip=key can be defined to override title
```

### all_claimant

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Checks if the provided trigger is true for all countries that claims the state in scope.
`tooltip` supports bindable localization.

#### Example

```pdx
all_claimant = {
	tooltip = my_loc # Optional bindable localization
	has_war_goal = yes
}
```

### all_collection_elements

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Checks if the triggers are true for all of the elements in the collection.

#### Example

```pdx
all_collection_elements = {
    collection = {
		input = game:scope
		operators = { controlled_states }
	}
	is_core_of = PREV
}
```

### all_controlled_state

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if all of the states controlled by the scope country meets the trigger. tooltip=key can be defined to override title
```

### all_core_state

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Check if all of the country core states for the scope meets the trigger. tooltip=key can be defined to override title
```

### all_country

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if all countries meets the trigger. tooltip=key can be defined to override title
```

### all_country_of

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Checks if all of the provided countries fulfill the specified triggers.
The `target` supports script constants and `tooltip` supports bindable localization.

#### Example

```pdx
all_country_of = {
	tooltip = my_loc # Optional bindable localization
	target = { SWE NOR FIN DEN ICE }
	has_defensive_war = yes
}

all_country_of = {
    tooltip = my_loc # Optional bindable localization
	target = constant:country_groups:nordics
	has_defensive_war = yes
}
```

### all_country_with_original_tag

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if all country with current scope's original tag meets the trigger. Example:
all_country_with_original_tag = {
  original_tag_to_check = ENG # the trigger check all countries that has this original tag
  # ... triggers to check
}
```

### all_enemy_country

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if all enemy countries meet the trigger. tooltip=key can be defined to override title
```

### all_guaranteed_country

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if every country with current scoped country guarantees. Example:
all_country_with_original_tag = {
  # ... triggers to check
}
```

### all_military_industrial_organization

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if all Military Industrial Organisations of the Country in scope match the triggers.
tooltip=key can be defined to override title.
ex: GER = {
  any_military_industrial_organization = {
	tooltip = my_loc_key # Optional
	include_invisible = yes # Optional - default = no
    ... MIO scope triggers ...
  }
}
```

### all_navy_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if all Navy Leaders of the Country in scope match the triggers.
tooltip=key can be defined to override title.
ex: GER = {
  all_navy_leader = {
	tooltip = my_loc_key # Optional
	include_invisible = yes # Optional - default = no
    ... character scope triggers ...
  }
}
```

### all_neighbor_country

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if all neighbor countries meet the trigger. tooltip=key can be defined to override title
```

### all_neighbor_state

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if all neighbor states meets the trigger. tooltip=key can be defined to override title
```

### all_occupied_country

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if all occupied countries meets the trigger. tooltip=key can be defined to override title
```

### all_of

- Supported Scopes: any

- Supported Targets: any

```pdx
Runs a loop on an array and check a trigger for each value, if any false returns false. otherwise returns true
Example: all_of = {
	array = array_name
	value = value_name #optional (default 'v') current value in array will be stored in this temp variable
	index = index_name #optional (default 'i') current index in array will be stored in this temp variable
 #trigger 1
 #trigger 2 ...
}
```

### all_of_scopes

- Supported Scopes: any

- Supported Targets: any

```pdx
Runs a loop on an array and check a trigger for each scope in it, if any false returns false. otherwise returns true
Example: all_of_scopes = {
	array = array_name
	tooltip = loc #if defined the trigger will output tooltip using this title. loc_NOT will be used if trigger is inside a NOT
 #trigger 1
 #trigger 2 ...
}
```

### all_operative_leader

- Supported Scopes: COUNTRY, OPERATION

- Supported Targets: none

```pdx
check if all operatives meets the trigger. tooltip=key can be defined to override title
```

### all_other_country

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if all other countries meets the trigger. Excludes current country. tooltip=key can be defined to override title
```

### all_owned_state

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if all owned states meets the trigger. tooltip=key can be defined to override title
```

### all_purchase_contracts

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if all purchase contracts of the Country in scope matches the triggers.
tooltip=key can be defined to override title.
ex: GER = {
  all_purchase_contracts = {
	tooltip = my_loc_key # Optional
     ... Purchase Contract scope triggers ...
  }
}
```

### all_scientists

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if all scientists of the Country in scope matches the triggers.
tooltip=key can be defined to override title.
ex: GER = {
  all_scientists = {
	tooltip = my_loc_key # Optional
     ... Character scope triggers ...
  }
}
```

### all_state

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if all states meets the trigger. tooltip=key can be defined to override title
```

### all_subject_countries

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if all subject countries meet the trigger. tooltip=key can be defined to override title
```

### all_unit_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if all Unit Leaders of the Country in scope match the triggers.
tooltip=key can be defined to override title.
ex: GER = {
  all_unit_leader = {
	tooltip = my_loc_key # Optional
	include_invisible = yes # Optional - default = no
    ... character scope triggers ...
  }
}
```

### alliance_naval_strength_ratio

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Compares the estimated naval strength between the scope country, his allies and his enemies.
```

### alliance_strength_ratio

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Compares the estimated army strength between the scope country, his allies and his enemies.
```

### always

- Supported Scopes: any

- Supported Targets: any

```pdx
always returns specified value
```

### amount_manpower_in_deployment_queue

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks for amount manpower currently in deploymentview. amount_manpower_in_training > 10
```

### amount_research_slots

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check number of research current research slots
 amount_research_slots > 2
```

### amount_taken_ideas

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
has current country picked specified amount of ideas. Category and slots is optional.
Excludes national_spirit, hidden, law = yes
amount_taken_ideas = {
	amount < <int> (mandatory)
	categories = { military_staff } (optional)
	slots = { army_chief political_advisor } (optional)
}
```

### and

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
all inside trigger must be true
```

### any_active_scientist

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if at least one active scientist of the Country in scope matches the triggers.
ex: GER = {
  any_active_scientist = {
	tooltip = my_loc_key # Optional
    ... Character scope triggers ...
  }
}
```

### any_allied_country

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Check if any allied country meets the trigger. Does not include the country itself. tooltip=key can be defined to override title
```

### any_army_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if at least one Army Leader of the Country in scope matches the triggers.
tooltip=key can be defined to override title.
ex: GER = {
  any_army_leader = {
	tooltip = my_loc_key # Optional
	include_invisible = yes # Optional - default = no
    ... character scope triggers ...
  }
}
```

### any_character

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if any character meets the trigger. tooltip=key can be defined to override title
```

### any_claim

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if there is a claim between a country and all others
```

### any_collection_element

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Checks if the triggers are true for any of the elements in the collection.
If optional parameter `count` is set, then it checks if the number of elements that the trigger is true for is equal or larger than `count`.

#### Example

```pdx
any_collection_element = {
    collection = {
		input = game:scope
		operators = { controlled_states }
	}
	is_core_of = PREV
}
any_collection_element = {
    collection = {
		input = game:scope
		operators = { controlled_states }
	}
	is_core_of = PREV
	count = 3
}
```

### any_controlled_state

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if any of the states controlled by the scope country meets the trigger. tooltip=key can be defined to override title
```

### any_core_state

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Check if any of the country core states for scope meets the trigger. tooltip=key can be defined to override title
```

### any_country

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if any country meets the trigger
```

### any_country_division

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if any division meets the trigger. tooltip=key can be defined to override title
```

### any_country_of

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Checks if any of the provided countries fulfill the specified triggers.
The `target` supports script constants and `tooltip` supports bindable localization.

#### Example

```pdx
any_country_of = {
	tooltip = my_loc # Optional bindable localization
	target = { SWE NOR FIN DEN ICE }
	has_defensive_war = yes
}

any_country_of = {
    tooltip = my_loc # Optional bindable localization
	target = constant:country_groups:nordics
	has_defensive_war = yes
}
```

### any_country_with_core

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if any country with a core on the scoped state meets the trigger. tooltip=key can be defined to override title
```

### any_country_with_original_tag

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if any country with current scope's original tag meets the trigger. Example:
any_country_with_original_tag = {
  original_tag_to_check = ENG # the trigger check all countries that has this original tag
  # ... triggers to check
}
```

### any_country_with_original_tag_of

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Checks if any country that has an original tag that matches any of the provided countries fulfill the specified triggers.
The `target` supports script constants and `tooltip` supports bindable localization.

#### Example

```pdx
any_country_with_original_tag_of = {
	tooltip = my_loc # Optional bindable localization
	target = { SWE NOR FIN DEN ICE }
	has_defensive_war = yes
}

any_country_with_original_tag_of = {
    tooltip = my_loc # Optional bindable localization
	target = constant:country_groups:nordics
	has_defensive_war = yes
}
```

### any_enemy_country

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if any enemy country meets the trigger. tooltip=key can be defined to override title
```

### any_guaranteed_country

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if any country with current scoped country guarantees. Example:
any_guaranteed_country = {
  # ... triggers to check
}
```

### any_home_area_neighbor_country

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if any neighbor country in the home area meets the trigger. tooltip=key can be defined to override title
```

### any_military_industrial_organization

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if at least one Military Industrial Organisation of the Country in scope matches the triggers.
tooltip=key can be defined to override title.
ex: GER = {
  any_military_industrial_organization = {
	tooltip = my_loc_key # Optional
	include_invisible = yes # Optional - default = no
    ... MIO scope triggers ...
  }
}
```

### any_navy_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if at least one Navy Leader of the Country in scope matches the triggers.
tooltip=key can be defined to override title.
ex: GER = {
  any_navy_leader = {
	tooltip = my_loc_key # Optional
	include_invisible = yes # Optional - default = no
    ... character scope triggers ...
  }
}
```

### any_neighbor_country

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if any neighbor country meets the trigger. tooltip=key can be defined to override title
```

### any_neighbor_state

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if any neighbor state meets the trigger. tooltip=key can be defined to override title
```

### any_occupied_country

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if any any occupied meets the trigger. tooltip=key can be defined to override title
```

### any_of

- Supported Scopes: any

- Supported Targets: any

```pdx
Runs a loop on an array and check a trigger for each value, if any true returns true. otherwise returns false
Example: any_of = {
	array = array_name
	value = value_name #optional (default 'value') current value in array will be stored in this temp variable
	index = index_name #optional (default 'index') current index in array will be stored in this temp variable
 #trigger 1
 #trigger 2 ...
}
```

### any_of_scopes

- Supported Scopes: any

- Supported Targets: any

```pdx
Runs a loop on an array and check a trigger for each scope in it, if any true returns true. otherwise returns false
Example: any_of_scopes = {
	array = array_name
	tooltip = loc #if defined the trigger will output tooltip using this title. loc_NOT will be used if trigger is inside a NOT
 #trigger 1
 #trigger 2 ...
}
```

### any_operative_leader

- Supported Scopes: COUNTRY, OPERATION

- Supported Targets: none

```pdx
check if any operatives meets the trigger. tooltip=key can be defined to override title
```

### any_other_country

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

### any_other_country_of

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Checks if any of the provided countries (except for the current country) fulfill the specified triggers.
The `target` supports script constants and `tooltip` supports bindable localization.

#### Example

```pdx
any_other_country_of = {
	tooltip = my_loc # Optional bindable localization
	target = { SWE NOR FIN DEN ICE }
	has_defensive_war = yes
}

any_other_country_of = {
    tooltip = my_loc # Optional bindable localization
	target = constant:country_groups:nordics
	has_defensive_war = yes
}
```

### any_other_country_with_original_tag_of

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Checks if any country that has an original tag that matches any of the provided countries and isn't the current country fulfill the specified triggers.
The `target` supports script constants and `tooltip` supports bindable localization.

#### Example

```pdx
any_country_with_original_tag_of = {
	tooltip = my_loc # Optional bindable localization
	target = { SWE NOR FIN DEN ICE }
	has_defensive_war = yes
}

any_country_with_original_tag_of = {
    tooltip = my_loc # Optional bindable localization
	target = constant:country_groups:nordics
	has_defensive_war = yes
}
```

### any_owned_state

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if any owned state meets the trigger. tooltip=key can be defined to override title
```

### any_province_building_level

- Supported Scopes: STATE

- Supported Targets: any

```pdx
In the current state, checks if any province within the specified limit has a building of the specified level.
Example:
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

### any_purchase_contract

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if at least one Purchase contract of the Country in scope matches the triggers.
tooltip=key can be defined to override title.
ex: GER = {
  any_purchase_contract = {
	tooltip = my_loc_key # Optional
    ... Purchase Contract scope triggers ...
  }
}
```

### any_scientist

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if at least one scientist of the Country in scope matches the triggers.
tooltip=key can be defined to override title.
ex: GER = {
  any_scientist = {
	tooltip = my_loc_key # Optional
    ... Character scope triggers ...
  }
}
```

### any_state

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if any state meets the trigger. tooltip=key can be defined to override title
```

### any_state_division

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if any division meets the trigger. tooltip=key can be defined to override title
```

### any_state_in

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if any state in the given category meets the trigger.
tooltip=key can be defined to override title.
The trigger takes one of the followings:
	array: an array of states.
	continent: A continent.
	ai_area: The id of an area.
	strategic_region: The id of an region.

* Note that no default tooltip is available for array and ai_area.
Example:
Check if the trigger is valid in any state in a continent:
any_state_in = {	conteinent = europe
	FOO_TRIGGER = BAR
}
```

### any_state_of

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Checks if any of the provided states fulfill the specified triggers.
The `target` supports script constants and `tooltip` supports bindable localization.

#### Example

```pdx
any_state_of = {
	tooltip = my_loc # Optional bindable localization
	target = { 1 42 1992 }
	controller = {
		has_defensive_war = yes
	}
}

any_state_of = {
    tooltip = my_loc # Optional bindable localization
	target = constant:country_groups:nordics
	controller = {
		has_defensive_war = yes
	}
}
```

### any_subject_country

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if any subject country meets the trigger. tooltip=key can be defined to override title
```

### any_unit_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if at least one Unit Leader of the Country in scope matches the triggers.
tooltip=key can be defined to override title.
ex: GER = {
  any_unit_leader = {
	tooltip = my_loc_key # Optional
	include_invisible = yes # Optional - default = no
    ... character scope triggers ...
  }
}
```

### any_war_score

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
compares the warscore of all wars in a country to see if any fullfills the comparison condition 0-100 - Example: any_war_score > 40
```

### area

- Supported Scopes: STATE

- Supported Targets: none

```pdx
check state's strategic area id
```

### armor

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
Check that average armor level of combatant is over a certain level
```

### army_manpower_in_state

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks for amount manpower currently the target state with option to specify a type.
Example:
army_manpower_in_state = {
	state = <id> (variables supported)
	amount < <int> (variables supported)
	type > <equipment_type> (armor, infantry, etc.)
```

### attack_skill_level

- Supported Scopes: CHARACTER, COMBATANT

- Supported Targets: none

```pdx
Compares attack skill level of a unit leader.
Example: attack_skill_level > 5
```

### average_stats

- Supported Scopes: CHARACTER, COMBATANT

- Supported Targets: none

```pdx
Compares the average stats for a unit leader.
Example: average_stats > 10
```

### building_count_trigger

- Supported Scopes: STATE, COUNTRY

- Supported Targets: none

### buyer

- Supported Scopes: PURCHASE_CONTRACT

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Check the buyer country. Example: buyer = GER
```

### can_assign_supportive_scientist_to_faction

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if the faction from the country in scope has a free slot for a supportive scientist for the country with the specialization type
ex:
Ger = {
	can_assign_supportive_scientist_to_faction = specialization_land
}
```

### can_be_captured

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
can_be_captured = yes/no - Checks if the current character can be captured while deployed in a division
```

### can_be_country_leader

- Supported Scopes: COUNTRY, CHARACTER

- Supported Targets: none

```pdx
Returns true if specified character has a least one country leader role.

Example:
can_be_country_leader = GER_erwin_rommelGER_erwin_rommel = { can_be_country_leader = yes }
```

### can_build_railway

- Supported Scopes: any

- Supported Targets: any

```pdx

```

### can_construct_building

- Supported Scopes: STATE

- Supported Targets: none

```pdx
Checks if the country (as ROOT) and state in scope can build a building in the state.
ex:
GER = {
	65 = {
		can_construct_building = land_facility
	}
}
```

### can_declare_war_on

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
checks if the country could potentially declare a war on the target ( according to game rules, relationship, etc... ). Example can_declare_war_on = GER
```

### can_research

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if country can research technology
```

### can_select_trait

- Supported Scopes: CHARACTER, COMBATANT

- Supported Targets: none

```pdx
check if leader can select a trait
```

### career_profile_check_medal

- Supported Scopes: any

- Supported Targets: any

```pdx
Checks if the required medal is achieved and collected
```

### career_profile_check_playthrough_ratio

- Supported Scopes: any

- Supported Targets: any

```pdx
Compares the ratio (first/second) of two playthrough values to a number
```

### career_profile_check_playthrough_value

- Supported Scopes: any

- Supported Targets: any

```pdx
Compares a playthrough value to a number
```

### career_profile_check_points

- Supported Scopes: any

- Supported Targets: any

```pdx
Compares a career points value to a number
```

### career_profile_check_ratio

- Supported Scopes: any

- Supported Targets: any

```pdx
Compares the ratio (first/second) of two career profile values to a number
```

### career_profile_check_ribbon

- Supported Scopes: any

- Supported Targets: any

```pdx
Checks if the required ribbon is achieved and collected
```

### career_profile_check_value

- Supported Scopes: any

- Supported Targets: any

```pdx
Compares a career profile value to a number
```

### career_profile_has_player_flag

- Supported Scopes: any

- Supported Targets: any

```pdx
Checks if the flag is set for the local player
```

### career_profile_set_temp_playthrough_variable

- Supported Scopes: any

- Supported Targets: none

```pdx
Sets a temporary variable to a value or another variable
Example: career_profile_set_temp_playthrough_variable = {
var = num_dogs
	value = num_dogs_in_career_profile
}
```

### career_profile_set_temp_variable

- Supported Scopes: any

- Supported Targets: none

```pdx
Sets a temporary variable to a value or another variable
Example: career_profile_set_temp_variable = {
var = num_dogs
	value = num_dogs_in_career_profile
}
```

### casualties

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Check the amount of casualties a country has suffered in all of it's wars
```

### casualties_inflicted_by

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks the casualties infliced by the speficied country to the scopped country.
E.g. true if Germany has been inflicted more than 200k casualties by Poland:
GER = {
  casualties_inflicted_by = {
    opponent = POL
    thousands > 200
  }
}
```

### casualties_k

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Check the amount of casualties in thousands a country has suffered in all of it's wars
```

### check_expr

- Supported Scopes: any

- Supported Targets: any

Evaluates a math expression and returns true when the result is non-zero.

#### Parameters

- `Expression`: Any supported math expression.

#### Example

```pdx
check_expr = { value = 2  add = 3  greater_than = 4 }
```

### check_variable

- Supported Scopes: any

- Supported Targets: any

```pdx
Compares a variable to a number or another variable
ex:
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
# some shorter versions :
check_variable = { varname = 0 }
check_variable = { varname > 12 }
check_variable = { varname < 42 }
check_variable = { varname > another_varname }
```

### civilwar_target

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
civilwar target is ( for civil wars checks )
```

### clamp_temp_variable

- Supported Scopes: any

- Supported Targets: none

```pdx
clamps a temp variable between two values/variables
```

### clear_temp_array

- Supported Scopes: any

- Supported Targets: none

```pdx
Clears the contents of a temporary array
Example: clear_temp_array = array_name
```

### collection_contains

- Supported Scopes: any

- Supported Targets: any

Checks if the provided collection contains all the provided elements. Possible types to check for are:

- Countries

#### Example

```pdx
collection_contains = {
    collection = game:all_countries
	countries = { ENG GER }
}
collection_contains = {
    collection = game:all_countries
	country = FRA
}
```

### collection_size

- Supported Scopes: any

- Supported Targets: any

Compares size of a collection to a value

NOTE! Comparison is inclusive, so "value > X" actually means "value >= X" etc.!!!

#### Example

```pdx
collection_size = {
	input = collection_id # see the documentation in common/collections for detailed info
	value > N # supported operators: <, >, =
	value < M # multiple comparisons are allowed!
	value < VAR # variables can be used
}
```

### command_power

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if available command power is more or less that specified value
 command_power > 1.5
```

### command_power_daily

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if daily command power increase is more or less that specified value
 command_power_daily > 1.5
```

### compare_autonomy_progress_ratio

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if autonomy progress ratio is higher than value, example:
compare_autonomy_progress_ratio > 0.5
```

### compare_autonomy_state

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if autonomy state is higher than other one, example:
compare_autonomy_state > puppet
```

### compare_ideology_with_faction

- Supported Scopes: COUNTRY

- Supported Targets: any

Compares the ideology support of the country's ruling party for the ideology of the faction it wants to join

#### Example

```pdx
compare_ideology_with_faction = {
	value > 0.5
	leader = FROM
}
```

### compare_intel_with

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Compare the intel of the scoped country with the specified one:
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

### compliance

- Supported Scopes: STATE

- Supported Targets: any

```pdx
Compares the current compliance level of a state to a value. Example: compliance > 50
```

### compliance_speed

- Supported Scopes: STATE

- Supported Targets: any

```pdx
Compares the current compliance speed of a state to a value. Example: compliance_speed > 50
```

### conscription_ratio

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks conscription ratio of the country compared to target conscription ratio.
```

### contract_contains_equipment

- Supported Scopes: PURCHASE_CONTRACT

- Supported Targets: none

```pdx
Check if contract contains equipment category, equipment archetype or equipment.
Example:
    contract_contains_equipment = infantry_equipment
```

### controls_province

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check controller for province
```

### controls_state

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, CAPITAL

```pdx
check controller for state(s)
```

### convoy_threat

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
A trigger to check convoy threat for a country. Controlled by NAVAL_CONVOY_DANGER defines. Returns a value between 0 and 1. Example convoy_threat > 0.5
```

### core_compliance

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Compares the core (average of all occupied states) compliance value of occupied_country_tag that is occuppied by the country in current scope.
Example:
core_compliance = {
 occupied_country_tag = ITA
 value > 35
}
```

### core_resistance

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Compares the core (average of all occupied states) resistance value of occupied_country_tag that is occuppied by the country in current scope.
Example:
core_resistance = {
 occupied_country_tag = ITA
 value > 35
}
```

### count_in_collection

- Supported Scopes: COUNTRY

- Supported Targets: none

Checks the size of a given collection.
Note: unit and building and manpower are mutually exclusive

#### Example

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

### count_triggers

- Supported Scopes: any

- Supported Targets: none

```pdx
Returns true if the specified number of sub-triggers return true
count_triggers = { amount = 2 <trigger> <trigger> <trigger> }
```

### country_exists

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if the specified country exist
```

### current_conscription_amount

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks the current conscription amount of the country.
```

### custom_override_tooltip

- Supported Scopes: any

- Supported Targets: none

An `AND` trigger that has an overridden custom tooltip.
A positive tooltip can be set with `tooltip` and the tooltip to be used inside a NOT can be set with `not_tooltip`.
If no positive tooltip is provided and the root key is a localization key (not a formatter, see formatted localization ),
then a negative tooltip will be generated by appending `_NOT` to the root localization for the positive tooltip.
Both tooltip and `not_tooltip` are bindable localizations .

#### Examples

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

### custom_trigger_tooltip

- Supported Scopes: any

- Supported Targets: none

Alias for custom_override_tooltip trigger (see that trigger for more info). Kept for backward compatibility.
Prefer custom_override_tooltip instead.

### date

- Supported Scopes: any

- Supported Targets: none

```pdx
checks for a specific date
```

### days_since_capitulated

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks the number of days since the country last capitulated, even if it is no longer capitulated.
	If it has not ever capitulated, the value is extremely large.
	It is recommended to combine this with has_capitulated = yes when you specifically want to ignore non-active capitulations.
Examples:
	HOL = { has_capitulated = yes days_since_capitulated > 60 } # The Netherlands has been capitulated for more than two months
	FRA = { has_capitulated = yes days_since_capitulated < 21 } # France has capitulated sometime within the past three weeks
	GER = { OR = { has_capitulated = no days_since_capitulated > 14 } } # Germany is not both actively and recently capitulated
```

### days_since_last_strategic_bombing

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks the days since last strategic bombing.
days_since_last_strategic_bombing < 10
```

### deal_completion

- Supported Scopes: PURCHASE_CONTRACT

- Supported Targets: none

```pdx
Check value of purchase contract completion. Example: deal_completition < 0.6
```

### debug_math_expr

- Supported Scopes: any

- Supported Targets: any

Evaluates a math expression and writes the numeric result to the tooltip.

Always returns true and is intended for debugging scripts.

#### Parameters

- `Expression`: Any supported math expression.

#### Example

```pdx
debug_math_expr = { value = 120  add = 15  clamp = { min = 0  max = 100 } }
```

### decryption_progress

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks decryption ratio against a country. Example:
decryption_progress = {
 target = GER
 value > 0.5
}
#or decryption_progress@GER as variable
```

### defense_skill_level

- Supported Scopes: CHARACTER, COMBATANT

- Supported Targets: none

```pdx
Compares defense skill level of a unit leader.
Example: defense_skill_level > 5
```

### difficulty

- Supported Scopes: any

- Supported Targets: none

```pdx
check if the difficulty is above or below specified value 0-2 (difficulty enum). Example: difficulty > 0 (above easy)
```

### dig_in

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check if we have digin level (lowest)
```

### distance_to

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check distance between two states
```

### divide_temp_variable

- Supported Scopes: any

- Supported Targets: none

Divides a temporary variable by a value, another variable, or a math expression .

#### Examples

```pdx
divide_temp_variable = { num_dogs = 2 }
divide_temp_variable = {
	num_dogs = { value = num_cats  add = 1 }
}
```

### division_has_battalion_in_template

- Supported Scopes:

- Supported Targets: none

```pdx
checks if division template has the subunit type.
```

### division_has_majority_template

- Supported Scopes:

- Supported Targets: none

```pdx
checks if division template has majority of subunit type.
```

### divisions_in_border_state

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks for amount of divisions in specified state owned by current country.
```

### divisions_in_state

```pdx
checks for amount of divisions in specified state owned by current country.
divisions_in_state = {
  state = state_id
  size > 42
  type = unit type eg. infantry, armor (optional)
  unit = specific unit eg. mountaineers, light_tank (optional)
}
```

### enemies_naval_strength_ratio

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Compares the estimated navy strength between the scope country and all its enemies
```

### enemies_strength_ratio

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Compares the estimated army strength between the scope country and all its enemies
```

### energy_ratio

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
energy_ratio > 0.8 - Compare current energy fulfilment to the factories, with 1 being 100% and 0 being 0%
```

### estimated_intel_max_armor

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Compares estimated max armor based on intel. Example: estimated_intel_max_armor = { tag = ITA value > 1 }
```

### estimated_intel_max_piercing

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Compares estimated max armor based on intel. Example: estimated_intel_max_piercing = { tag = ITA value > 1 }
```

### exists

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Check if the current country exist. The country of the scope you are in. Example: DEN = { exists = yes }
```

### faction_goal_fulfillment

- Supported Scopes: COUNTRY

- Supported Targets: any

Checks fulfillment of a faction goal for the current country's faction

#### Examples

```pdx
TAG = {
	faction_goal_fulfillment = {
		goal = goal_id
		value > X # supports > and <, can accept variables, can be repeated multiple times
	}
}
```

### faction_influence_rank

- Supported Scopes: COUNTRY

- Supported Targets: any

Checks influence rank in the faction of the current country

#### Examples

```pdx
TAG = {
	faction_influence_rank < 5
}
```

### faction_influence_ratio

- Supported Scopes: COUNTRY

- Supported Targets: any

Checks influence ratio of current country in the faction

#### Examples

```pdx
 TAG = {
	faction_influence_ratio > 0.1
}
```

### faction_influence_score

- Supported Scopes: COUNTRY

- Supported Targets: any

Checks influence value of current country in the faction

#### Examples

```pdx
 TAG = {
	faction_influence_score > 100
}
```

### faction_manifest_fulfillment

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Checks manifest fulfillment value of current country's faction manifest

#### Examples

```pdx
TAG = {
	faction_manifest_fulfillment > VALUE
}
```

### faction_power_projection

- Supported Scopes: COUNTRY

- Supported Targets: any

Checks power value of current country's faction projection

#### Examples

```pdx
TAG = {
	faction_power_projection > VALUE
}
```

### faction_upgrade_level

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Checks the active faction member upgrade against the specified upgrade. works with >, <, =

#### Examples

```pdx
TAG = {
	faction_upgrade_level > upgrade_token
}
```

### fastest_unit

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check if fastest unit of combatant is over this limit
```

### fighting_army_strength_ratio

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Compares the total army fighting strength between the scope country and the one set with 'tag'

Example 1:
fighting_army_strength_ratio = {
	tag = TAG
	ratio > 0.7 # can be '<','>' or '='
}

Example 2:
fighting_army_strength_ratio = {
	tag = TAG
	ratio > VARIABLE # can be '<','>' or '='
}
```

### find_highest_in_array

- Supported Scopes: any

- Supported Targets: any

```pdx
Runs a loop on for each element of an array, finds the highest value and stores result in temp variables
Example: find_highest_in_array = {
	array = array_name
	value = value_name #optional (default 'v') highest value in array will be stored in this temp variable
	index = index_name #optional (default 'i') index of highest value in array will be stored in this temp variable
}
```

### find_lowest_in_array

- Supported Scopes: any

- Supported Targets: any

```pdx
Runs a loop on for each element of an array, finds the lowest value and stores result in temp variables
Example: find_lowest_in_array = {
	array = array_name
	value = value_name #optional (default 'v') lowest value in array will be stored in this temp variable
	index = index_name #optional (default 'i') index of lowest value in array will be stored in this temp variable
}
```

### focus_progress

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks focus progress example:
 focus_progress = { focus = id progress > 0.5 }
```

### foreign_manpower

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check the amount of foreign garrison manpower we have
```

### free_building_slots

- Supported Scopes: STATE

- Supported Targets: none

```pdx
checks building for available construction levels
free_building_slots = {
	building = building_type
	size > 5
	include_locked = yes # Optional - only to be used for buildings using Shared Slots.
	province = 42 #will check province buildings if specified
}
```

### frontage_full

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check if sides front is full or can get more reinforcements
```

### fuel_ratio

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Compares the fuel ratio to a variable.
Example: fuel_ratio > 0.5
```

### game_rules_allow_achievements

- Supported Scopes: any

- Supported Targets: none

```pdx
Returns true if all of the active game rule options allow achievements.
```

### garrison_manpower_need

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check the amount of manpower needed by garrisons
```

### get_highest_scored_country_temp

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
calculates the highest scored country that is defined in a country scorer and sets it to a variable. Example:
get_highest_scored_country_temp = {
  scorer = scorer_id
  var = var_name # variable name that the result will be stored. default is highest_scored_country
}
```

### get_sorted_scored_countries_temp

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
calculates & sorts all countries in a country scorer and stores them and their scores in temp arrays. Example:
get_sorted_scored_countries_temp = {
  scorer = scorer_id # id that is used in country scorer  array = array_name # a name to store sorted countries as a temp array (default to sorted_country_list)
  scores = array_name # corresponding score temp array for countries stored in array (default to country_list_scores)
}
```

### get_supply_vehicles_temp

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
sets a temp variable to the number of supply vehicles in stockpile or that are needed. example
get_supply_vehicles_temp = {
	var = num_vehicles #variable to set
	type = truck #can be truck or train
	need = yes #default no. If yes, gets the number of needed vehicles
}
```

### gives_military_access_to

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if country gives military access to specified country
```

### hardness

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check lowest/highest hardness level on combatant
```

### has_ability

- Supported Scopes: CHARACTER

- Supported Targets: any

```pdx
does unit leader have the abilityCheck if a unit leader has the ability.
Example: has_ability = force_attack
```

### has_active_mission

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if country has an active mission with specified ID. has_active_mission = my_test_mission
```

### has_active_resistance

- Supported Scopes: STATE

- Supported Targets: any

```pdx
returns true if state has an active resistance (above zero)
```

### has_active_rule

- Supported Scopes: COUNTRY

- Supported Targets: any

Checks if the country's faction has a specific active rule

#### Examples

```pdx
TAG = {
	has_active_rule = rule_key
}
```

### has_added_tension_amount

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Compare if the country has added above or below the specified ammount of tension
```

### has_advisor_role

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
has_advisor_role = 'character_slot_name' - Checks if the character in scope has an advisor role for the given slot
```

### has_air_experience

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Compares current country's air experience with right side value.
 has_air_experience < <value>
```

### has_air_ledger

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
has_air_ledger = yes/no - Checks if the current character has an air ledger
```

### has_allowed_idea_with_traits

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if country has allowed ideas with specific traits more than limit. Example:
has_available_idea_with_traits = {
	idea = head_of_intelligence # trait names. can be a list of traits in { }
	limit = 1
	characters = yes/no - only runs this trigger on characters
	ignore = generic_head_of_intelligence # if specified, these ideas will be ignored. can be a list of ideas in { }
}
```

### has_annex_war_goal

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks a country has annex war goal on another country
```

### has_any_captured_general

- Supported Scopes: COUNTRY

- Supported Targets: none

Checks if any of the generals of the scoped country is captured by another country

#### Examples

```pdx
FRA = {
	has_any_captured_general = yes
}
```

### has_any_custom_difficulty_setting

- Supported Scopes: any

- Supported Targets: any

```pdx
Returns true if the game has any custom difficulty on
```

### has_any_general_captured_by

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Checks if the scoped country has any unit leader captured by the target country

#### Examples

```pdx
FRA = {
	has_any_general_captured_by = GER # This will be true if any of France's generals are captured by Germany
}
```

### has_any_grand_doctrine

- Supported Scopes: COUNTRY

- Supported Targets: none

Checks if any grand doctrine is currently assigned to the given folder

#### Examples

```pdx
TAG = {
	has_any_grand_doctrine = land
}
```

### has_any_license

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Country has any active licenses
Example: has_any_license = yes
```

### has_any_power_balance

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks if country has any active power balance

Example:
has_any_power_balance = yes/no
```

### has_army_experience

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Compares current country's army experience with right side value.
 has_army_experience < <value>
```

### has_army_ledger

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
has_army_ledger = yes/no - Checks if the current character has an army ledger
```

### has_army_manpower

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks for amount of manpower of selected type, additionally of a specified type
```

### has_army_size

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks for amount of divisions, additionally of a specified type
```

### has_artillery_ratio

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
Check that ratio of atrillery battalions in the composition of a side of combating troops are over a certain level.
For example:
has_artillery_ratio > 0.1
```

### has_attache

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Has attaché from any other country
```

### has_attache_from

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Has attaché from specified country
```

### has_autonomy_state

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if country currently has an autonomy state, example:
has_autonomy_state = puppet
```

### has_available_idea_with_traits

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if country has available ideas with specific traits more than limit. Example:
has_available_idea_with_traits = {
	idea = head_of_intelligence # trait names. can be a list of traits in { }
	limit = 1
	characters = yes/no - only runs this trigger on characters
	ignore = generic_head_of_intelligence # if specified, these ideas will be ignored. can be a list of ideas in { }
}
```

### has_bombing_war_support

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check value of bombing malus to war support 0-1: Example has_bombing_war_support < 0.1
```

### has_border_war

- Supported Scopes: STATE, COUNTRY

- Supported Targets: any

```pdx
Checks if a there is any border wars for country/state
```

### has_border_war_between

- Supported Scopes: any

- Supported Targets: any

```pdx
Checks if a there is a border war between two states
```

### has_border_war_with

- Supported Scopes: STATE, COUNTRY

- Supported Targets: any

```pdx
Checks if a there is a border against a state/country
```

### has_breakthrough_points

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if the country in scope has enough breakthroughs within a given specialization.
specialization = <specialization_token>
value = <point>
ex: GER = {
	  has_breakthrough_points = {
	    specialization = specialization_nuclear
		value = 1
      }
	}
```

### has_built

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks country has built a set number (at least) of a certain type of building since taking goal
has_built = {
  type = building_type
  value = 42
}
```

### has_capitulated

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks if the country has capitulated
```

### has_captured_operative

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if a country has a captured an operative ( supports scoped variables )
has_captured_operative = GER/yes/no
```

### has_carrier_airwings_in_own_combat

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
Check if carrier has airplanes that are part of the current combat
```

### has_carrier_airwings_on_mission

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check if side has a career with air wings on a mission
```

### has_casualties_war_support

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check value of casualties malus to war support 0-1: Example has_casualties_war_support < 0.1
```

### has_cavalry_ratio

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
Check that ratio of cavalry battalions in the composition of a side of combating troops are over a certain level.
For example:
has_cavalry_ratio > 0.5
```

### has_character

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Returns true if scoped country has character.

Example:
has_character = GER_erwin_rommel
```

### has_character_flag

- Supported Scopes: CHARACTER

- Supported Targets: any

```pdx
has a character flag been setCheck flag val date set and days since set.
Example: has_unit_leader_flag = test_flag
has_character_flag = {
	flag = <name> (mandatory)
	value < <int> (optional)
	date > <date> (optional)
	days > <int> (optional)
}
```

### has_civil_war

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if participant in civil war as revolter or target
```

### has_collaboration

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks the collaboration in a target country with our currently scoped country. Example:
has_collaboration = {
 target = GER
 value > 0.5
}
#or has_collaboration@GER as variable
```

### has_combat_modifier

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check if combatant has modifier
```

### has_completed_custom_achievement

- Supported Scopes: any

- Supported Targets: any

```pdx
Return true if the input achievement is found in currently loaded mods, and if this achievement has been completed (either in current game or in a previous one)

Example:
has_completed_custom_achievement = {
	mod = my_mod_unique_id # set in common/achievements files
	achievement = my_achievement_token
}
```

### has_completed_faction_goal

- Supported Scopes: COUNTRY

- Supported Targets: any

Checks if the country's faction has successfully completed a goal

#### Examples

```pdx
TAG = {
	has_completed_faction_goal = goal_id
}
```

### has_completed_focus

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
has country completed focus
```

### has_completed_goal

- Supported Scopes: COUNTRY

- Supported Targets: any

Checks if the country was a member of a faction when a specific goal was completed.
Persists across faction disband/recreate, unlike has_completed_faction_goal.

#### Examples

```pdx
TAG = {
	has_completed_goal = goal_id
}
```

### has_completed_subdoctrine

- Supported Scopes: COUNTRY

- Supported Targets: none

Checks if the current country has ever completed the specified subdoctrine (even if it was later switched out).

#### Examples

```pdx
TAG = {
	has_completed_subdoctrine = mobile_infantry
}
```

### has_completed_track

- Supported Scopes: COUNTRY

- Supported Targets: none

Checks if the given subdoctrine track has been completed

#### Examples

```pdx
TAG = {
	has_completed_track = infantry
}
```

### has_contested_owner

- Supported Scopes: STATE, COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Checks if a state has the specified country as a contested owner.
The trigger can be used either from a country or a state scope and accepts the other as parameter.
The trigger is localized with a localization environment containing `Country` and `State`.

#### Example

The following example has the same end result and localization.

```pdx
42 = {
	has_contested_owner = GER
}
GER = {
	has_contested_owner = 42
}
```

Standard scope accessors can also be used:

```pdx
#### Assuming current scope is a state and FROM is a country scope
has_contested_owner = FROM
```

### has_convoys_war_support

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check value of convoys sunk malus to war support 0-1: Example has_convoys_war_support < 0.1
```

### has_core_occupation_modifier

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
has an occupation modifier that applies to average resistance/compliance
Example:
has_core_occupation_modifier = {
 occupied_country_tag = ITA
 modifier = token
}
```

### has_cosmetic_tag

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if country has specific cosmetic tag set.
Example: INS = { has_cosmetic_tag = INS1 }
```

### has_country_custom_difficulty_setting

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Returns true if the game has any custom difficulty on the scope nation
```

### has_country_flag

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
has country flag been set.Check flag val date set and days since set.
Example: has_country_flag = test_flag
has_country_flag = {
	flag = <name> (mandatory)
	value < <int> (optional)
	date > <date> (optional)
	days > <int> (optional)
}
```

### has_country_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if country has leader with specified ID. Don't localize this. Tooltip only for debug.
has_country_leader = {
	ruling_only = yes/no (default = yes)
	character = <string> # recommended criteria
	name = <string> # alternative criteria
	id = <ID> # alternative criteria
}
```

### has_country_leader_ideology

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks the Ideology of the active country leader
```

### has_country_leader_with_trait

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if current country leader has specified trait.
has_country_leader_with_trait = big_fat_idiot
```

### has_custom_difficulty_setting

- Supported Scopes: any

- Supported Targets: any

```pdx
Returns true if the game has the specified custom difficulty on:
Example: has_custom_difficulty_setting = TheAxisIndustry
```

### has_damaged_buildings

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check for damaged buildings of nation
```

### has_decision

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if country has active selected decision
```

### has_defensive_war

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
is country at defensive war
```

### has_defensive_war_with

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

### has_deployed_air_force_size

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks for amount of aircrafts, additionally of a specified type
```

### has_design_based_on

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if country has a buildable non-obsolete design based on an archetype
```

### has_dlc

- Supported Scopes: any

- Supported Targets: none

```pdx
Checks if player has a DLC.
Example: has_dlc = "name of the dlc"
```

### has_doctrine

- Supported Scopes: COUNTRY

- Supported Targets: none

Checks if the given grand doctrine or subdoctrine is currently active for the country.

#### Examples

```pdx
TAG = {
	has_doctrine = mobile_warfare # Grand doctrine
}
TAG = {
	has_doctrine = mobile_infantry # Subdoctrine
}
```

### has_done_agency_upgrade

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
has country done this intelligence agency upgrade (to its highest level)
```

### has_dynamic_modifier

- Supported Scopes: STATE, COUNTRY, CHARACTER

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Checks if scope has a dynamic modifier.

#### Example 1

```pdx
has_dynamic_modifier = dynamic_modifier_name
```

#### Example 2

```pdx
has_dynamic_modifier = {
	modifier = dynamic_modifier_name
	scope = GER #optional, if the original modifier has been targeted
}
```

### has_elections

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Checks the country's politics on allowing elections. has_elections = yes
```

### has_enemy_naval_control

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Checks if any enemy has enough naval dominance to assert control in certain strategic region.

#### Examples

```pdx
TAG = {
	has_enemy_naval_control = REGION_ID
}
```

### has_enough_influence_for_leadership

- Supported Scopes: COUNTRY

- Supported Targets: any

Checks if the current country has enough political influence to become faction leader

#### Examples

```pdx
TAG = {
	has_enough_influence_for_leadership = yes
}
```

### has_equipment

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks for amount of equipment stored
```

### has_event_target

- Supported Scopes: any

- Supported Targets: any

```pdx
checks if current scope or global scope has the specified event target saved
```

### has_facility_specialization

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if the country in scope has a facility with specialization.
ex:
SOV = {
	has_facility_specialization = specialization_nuclear
}
```

### has_faction_goal

- Supported Scopes: COUNTRY

- Supported Targets: any

Checks if the country's faction has an active or completed goal

#### Examples

```pdx
TAG = {
	has_faction_goal = goal_id
}
```

### has_faction_military_unlocked

- Supported Scopes: COUNTRY

- Supported Targets: any

Whether the faction has unlocked the military operations

#### Examples

```pdx
TAG = {
	has_faction_military_unlocked = yes
}
```

### has_faction_research_unlocked

- Supported Scopes: COUNTRY

- Supported Targets: any

Whether the faction has unlocked the research

#### Examples

```pdx
TAG = {
	has_faction_research_unlocked = yes
}
```

### has_faction_template

- Supported Scopes: COUNTRY

- Supported Targets: any

Checks if the current country is in a faction with a template

#### Examples

```pdx
TAG = {
	has_faction_template = template_id
}
```

### has_finished_collecting_for_operation

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
checks if finished collecting of resources for an operation.
Example:
has_finished_collecting_for_operation = {
 target = ITA
 operation = operation_infiltrate_armed_forces_navy}
```

### has_flanked_opponent

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check if side has flanked their opponent
```

### has_focus_tree

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Does current country have the specified focus tree.
```

### has_fuel

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check amount of fuel
example:
has_fuel > 500
```

### has_full_control_of_state

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, CAPITAL

```pdx
check controller for state(s)
```

### has_game_rule

- Supported Scopes: any

- Supported Targets: none

```pdx
Checks if a game rule is set to a particular option.
Example:
has_game_rule = {
	rule = GER_can_remilitarize_rhineland
	option = yes
}
```

### has_global_flag

- Supported Scopes: any

- Supported Targets: any

```pdx
has global flag been set.Check flag val date set and days since set.
Example: has_global_flag = test_flag
has_global_flag = {
	flag = <name> (mandatory)
	value < <int> (optional)
	date > <date> (optional)
	days > <int> (optional)
}
```

### has_government

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
does country government (ruling party) belong to ideology group
```

### has_guaranteed

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if country has guaranteed specified country
```

### has_id

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
check unit leader has specified ID. Don't localize this. Tooltip only for debug.
```

### has_idea

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if country has idea
```

### has_idea_with_trait

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if country has idea with specified trait
```

### has_ideology

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
has_ideology = stalinism - Checks if the current character has a country leader role matching the sub-ideology
```

### has_ideology_group

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
has_ideology_group = communism - Checks if the current character has a country leader role matching the ideology group
```

### has_industry_to_become_leader

- Supported Scopes: COUNTRY

- Supported Targets: any

Checks if the current country exceeds the faction leader in number of factories

#### Examples

```pdx
TAG = {
	has_industry_to_become_leader = yes
}
```

### has_intelligence_agency

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
has country created an Intelligence Agency
```

### has_legitimacy

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Check scope country legitimacy 0-100: Example has_legitimacy < 60
```

### has_license

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Country has specific active license
Example: has_license = {
	from = TAG # has license from this country, optional
	 #if archetype is specified equipment should not be specified
	archetype = light_tank_chassis #any light tank chassis license
	equipment = { # classical equipment reference
		type = light_tank_equipment_2
		version = 0 # optional: omit to match any version of the type
	}
}
```

### has_manpower

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check amount of manpower
```

### has_manpower_for_recruit_change_to

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if manpower is enough to switch recruitment laws not to be negative
```

### has_manpower_to_become_leader

- Supported Scopes: COUNTRY

- Supported Targets: any

Checks if the current country exceeds the current faction leader and its subjects in deployed manpower

#### Examples

```pdx
TAG = {
	has_manpower_to_become_leader = yes
}
```

### has_market_access_with

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Check if the country has market access with another country. Example: has_market_access_with = GER
```

### has_mastery

- Supported Scopes: COUNTRY

- Supported Targets: none

Checks if any track of the given type has at least X mastery.

#### Examples

```pdx
TAG = {
	has_mastery = {
		amount = 200
		track = infantry
	}
}
```

### has_mastery_level

- Supported Scopes: COUNTRY

- Supported Targets: none

Checks if the country has reached the specified number of mastery levels (rewards) for the given subdoctrine

#### Examples

```pdx
TAG = {
	has_mastery_level = {
		amount = 2
		sub_doctrine = mobile_infantry
	}
}
```

### has_max_planning

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check if side has maximal planning bonus
```

### has_military_access_to

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check country has military access to specified country
```

### has_military_industrial_organization

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if the Country in scope has a  Military Industrial Organisation matching the input token.
Can use variable as input.
ex:
GER = {
  has_military_industrial_organization = infantry_mio_token
  has_military_industrial_organization = var:my_mio_var
}
```

### has_mined

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks the mines planted by the country of the parent scope on the coastline of the target countryE.g. true if Germany has more than 1000 mines around Poland coast:
GER = {
  has_mined = {
    target = POL
    value > 1000
  }
}
```

### has_mines

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if a region has amount of mines.
has_mines = {
    region = region_id
    amount = amount_of_mines
}
```

### has_mio_equipment_type

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Checks if the Military Industrial Organisation in scope has the input equipment type.
(possible values can be found in script_enum_equipment_bonus_type and in common/equipment_groups)
ex:
mio:my_mio = {
	has_mio_equipment_type = my_equipment_type_token
}
```

### has_mio_flag

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: any

```pdx
Check if flag has been set within the military industrial organization in scope.
May checks on the value or date/days since last modified date.
Examples:
has_mio_flag = my_flag
has_mio_flag = {
	flag = my_flag (mandatory)
	value < 12 (optional)
	date > 1936.3.25 (optional, compare with the date where the flag was last modified )
	days > 365 (optional, compare with the number of days since the flag was last modified )
}
```

### has_mio_number_of_completed_traits

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Make comparaison on the number of unlocked traits of the military industrial organization in the scope.
Can use < or > to compare the value with either a fixed value or from a variable.
ex:
var:my_mio_var = {
	has_mio_number_of_completed_traits > 5
	has_mio_number_of_completed_traits < 2
	has_mio_number_of_completed_traits > var:my_number_var
}
```

### has_mio_policy

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Checks if the Military Industrial Organisation in scope has an allowed policy matching the input token.
ex:
mio:my_mio = {
	has_mio_policy = my_policy_token
}
```

### has_mio_policy_active

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Checks if the Military Industrial Organisation in scope has an allowed matching the input token, which is currently attached to the MIO.
ex:
mio:my_mio = {
	has_mio_policy_active = my_policy_token
}
```

### has_mio_research_category

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Checks if the Military Industrial Organisation in scope has the input research category.
ex:
mio:my_mio = {
	has_mio_research_category = my_research_category_token
}
```

### has_mio_size

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Make comparaison on the size of the military industrial organization in the scope.
Can use < or > to compare the value with either a fixed value or with a variable.
ex:
var:my_mio_var = {
	has_mio_size > 5
	has_mio_size < 2
	has_mio_size > var:my_number_var
}
```

### has_mio_trait

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Checks if the Military Industrial Organisation in scope has a trait matching the input token.
ex:
mio:my_mio = {
	has_mio_trait = my_trait_token
	has_mio_trait = {
		trait = my_trait_token
	}
}
```

### has_nationality

- Supported Scopes: CHARACTER

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks whether the operative has the specified nationality.
NOTE: this is invalid on non-operatives.
Examples:
has_nationality = GER
```

### has_naval_control

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

Checks if friendly nations and country scope together has enough naval dominance to assert control in strategic region.

#### Examples

```pdx
TAG = {
	has_naval_control = REGION_ID
}
```

### has_naval_invasion_against_state

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Check if the scoped country has a naval invasion against the specified state.
Example 1:
has_naval_invasion_against_state = <STATE_ID>
Example 2:
 has_naval_invasion_against_state = {
   state = <STATE_ID>
   preparation > 0.0  # (optional: preparation percentage, with a default value of 0.0)
   activated = no   # (optional: if set, also check if invasion is activated or not)
}
```

### has_navy_experience

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Compares current country's navy experience with right side value.
 has_navy_experience < <value>
```

### has_navy_ledger

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
has_navy_ledger = yes/no - Checks if the current character has a navy ledger
```

### has_navy_size

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks for amount of ships, additionally of a specified type, archetype, or sub unit definition.

Examples:
	has_navy_size = { size > 10 type = convoy } # Must have more than 10 convoys.
	has_navy_size = { size < 1 archetype = ship_hull_light } # Must not have any ships with light hulls.
	has_navy_size = { size > 39 unit = heavy_cruiser } # Must have 40 or more heavy cruisers.
	has_navy_size = { size < 100 } # Must have fewer than 100 ships of any type.
```

### has_non_aggression_pact_with

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Check if country has non aggression pact with the specified country
```

### has_occupation_modifier

- Supported Scopes: STATE

- Supported Targets: any

```pdx
compares occupied country that creates resistance to a tag. Example: has_occupation_modifier = modifier_name
```

### has_offensive_war

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
is country at offensive war
```

### has_offensive_war_with

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
One country has offensive war against other country.
```

### has_offensive_war_without_friend

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
is country at offensive war without specific ally present
```

### has_officer_name

- Supported Scopes:

- Supported Targets: none

```pdx
checks if division has an officer with the provided name key.
Examples:
	has_officer_name = FIN_nikke_parmi
```

### has_operation_token

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if a country has a specific token against another country
has_operation_token = {
	tag = GER
	token = some_token_id
}
```

### has_opinion

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check what opinion the country has towards a specified country
```

### has_opinion_modifier

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if a country has the opinion modifier
```

### has_political_power

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check amount of political power
```

### has_power_balance

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks if power balance is active for country

Example:
has_power_balance = {
	id = power_balance_id
}
```

### has_power_balance_modifier

- Supported Scopes: any

- Supported Targets: none

```pdx
checks if the power balance has a modifier added to it

Example:
has_power_balance_modifier = {
	id = power_balance_id
	modifier = static_modifier_id
}
```

### has_project_flag

- Supported Scopes: SPECIAL_PROJECT

- Supported Targets: any

```pdx
Check if flag has been set within the special project in scope.
May checks on the value or date/days since last modified date.
Examples:
has_project_flag = my_flag
has_project_flag = {
	flag = my_flag (mandatory)
	value < 12 (optional)
	date > 1936.3.25 (optional, compare with the date where the flag was last modified )
	days > 365 (optional, compare with the number of days since the flag was last modified )
}
```

### has_railway_connection

- Supported Scopes: any

- Supported Targets: any

```pdx
Checks for an existing rail connection. Uses same params as can_build_railway. Example:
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

### has_railway_level

- Supported Scopes: any

- Supported Targets: any

```pdx
Checks if a state contains a railway at or above the specified level. Example:
has_railway_level = {
  level = 3
  state = 1234
}
```

### has_relation_modifier

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Country has specified relation modifier when dealing with _target_ county
Example: has_relation_modifier = {
	target = TAG # has license from this country, optional
	modifier = static_modifier_here
	}
}
```

### has_reserves

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check if side has reserves waiting
```

### has_resistance

- Supported Scopes: STATE

- Supported Targets: any

```pdx
returns true if state has a resistance
```

### has_resources_amount

- Supported Scopes: STATE

- Supported Targets: none

```pdx
checks for amount of resources in state
Example:
has_resources_amount = {
	resource = chromium
	amount > 10
	state = 31 (optional - can be used in state scope instead)
	delivered = no # (optional, default: no) check the actual delivered amount from the state to its controller, with all modifiers applied
```

### has_resources_in_collection

- Supported Scopes: COUNTRY

- Supported Targets: none

Checks for amount of resources in a given collection.

#### Example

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

### has_resources_in_country

- Supported Scopes: COUNTRY

- Supported Targets: none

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

### has_resources_rights

- Supported Scopes: STATE, COUNTRY

- Supported Targets: none

```pdx
Checks for resources rights in state.Warning! this always returns false if the state has no resource.
Example:
has_resources_rights = {
	state = 60 # optional - can be used in state scope instead
	receiver = GER # optional - can be used in country scope instead
	resources = {steel oil} # optional - if not provided checks all resources.
```

### has_rule

- Supported Scopes: any

- Supported Targets: none

```pdx
Checks if a rule set for a country.
Example: has_rule = can_puppet
```

### has_scientist_level

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Checks if the scientist of the character in scope matches the skill level condition for a specialization. Supports < > = operators.
level = <int>
specialization = <specialization_token>
ex: my_character = {
	  has_scientist_level = {
	    level > 2
	    specialization = specialization_nuclear
      }
	}
```

### has_scientist_specialization

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if the country in scope has a scientist with a skill level of at least 1 in specialization.
ex:
SOV = {
	has_scientist_specialization = specialization_nuclear
}
```

### has_shine_effect_on_focus

- Supported Scopes: COUNTRY

- Supported Targets: none

Check if country has shine effect on focus (either manually achieved or by being worked on).

Note that tooltips are only shown in debug mode.

#### Example

```pdx
has_shine_effect_on_focus = GER_prioritize_economic_growth
```

### has_stability

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check value of stability 0-1: Example has_stability < 0.6
```

### has_start_date

- Supported Scopes: any

- Supported Targets: none

```pdx
Compare the initial start date of current game.
```

### has_state_category

- Supported Scopes: STATE

- Supported Targets: none

```pdx
Check if state has a specific state category
```

### has_state_flag

- Supported Scopes: STATE

- Supported Targets: any

### has_subdoctrine_in_track

- Supported Scopes: COUNTRY

- Supported Targets: none

Checks if any subdoctrine is currently assigned to (any instance of) the given track

#### Examples

```pdx
TAG = {
	has_subdoctrine_in_track = infantry
}
```

### has_subject

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if the country has for subject the given country
```

### has_tactic

- Supported Scopes: COUNTRY

- Supported Targets: none

Check if the given tactic is unlocked (or active by default) for the country.

#### Examples

```pdx
TAG = {
	has_tactic = tactic_masterful_blitz
}
```

### has_tech

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if country has technology
```

### has_tech_bonus

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
checks if the country has a bonus for the specified technology or category
Example:
has_tech_bonus = {
	technology =  <tech>
	category = <tech cat>
	}
```

### has_template

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Check if country has a division template of specific name
```

### has_template_ai_majority_unit

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if country has a division template that is majority of specific unit using AI's priorities rather than visual
```

### has_template_containing_unit

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if country has a division template that contains a specific unit
```

### has_template_majority_unit

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if country has a division template that is majority of specific unit
```

### has_terrain

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if a country has any province of the specified terrain type.
Example: has_terrain = mountain
```

### has_trait

- Supported Scopes: CHARACTER, COMBATANT

- Supported Targets: none

```pdx
check if sides leader has trait
```

### has_truce_with

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
has_truce_with = yes/no - Checks if the country has truce with the specified country
```

### has_unit_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if country has unit leader with specified ID. Don't localize this. Tooltip only for debug.
```

### has_unit_leader_flag

- Supported Scopes: CHARACTER

- Supported Targets: any

```pdx
This trigger is deprecated in favor of has_character_flag (which does the same)has a character flag been setCheck flag val date set and days since set.
Example: has_unit_leader_flag = test_flag
has_unit_leader_flag = {
	flag = <name> (mandatory)
	value < <int> (optional)
	date > <date> (optional)
	days > <int> (optional)
}
```

### has_unit_type

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
Check if the combatant has at least one of the provided unit types.
For example:
has_unit_type = amphibious_mechanized
```

### has_variable

- Supported Scopes: any

- Supported Targets: any

```pdx
Checks if a variable exists in a scope
```

### has_volunteers_amount_from

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Compares number of volunteers from the country. Example: has_volunteers_amount_from = { tag = ITA count > 1 }
```

### has_war

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
is country at war
```

### has_war_support

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check value of war_support 0-1: Example has_war_support < 0.6
```

### has_war_together_with

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Are the countries fighting on the same side of a war
```

### has_war_with

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
is countries at war
```

### has_war_with_major

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
is country at war with a major
```

### has_war_with_wargoal_against

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if country has a war started with a wargoal against the target.
Example 1:
has_war_with_wargoal_against = {
  target = GER
  type = take_state  # (optional: if not specified any wargoal will do)
}
Example 2:
has_war_with_wargoal_against = GER  # (any wargoal will do)
```

### has_wargoal_against

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if country has a wargoal against the target.
Example 1:
ENG = { has_wargoal_against = GER }
Example 2:
ENG = {
  has_wargoal_against = {
    target = GER
    type = take_state  # (optional: if not specified any wargoal will do)
  }
}
```

### hidden_trigger

- Supported Scopes: STATE, COUNTRY, CHARACTER, COMBATANT, ACE, STRATEGIC_REGION, OPERATION, INDUSTRIAL_ORG, PURCHASE_CONTRACT, RAID_INSTANCE, SPECIAL_PROJECT, FACTION

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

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

### ic_ratio

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Compares the ratio of total industrial capacity between the scope country and the one set with 'tag'
```

### ideology_support_trigger

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if the current scope has the specified ideology above the specified amount.
Usage: <Ideology> < <float>
Supported Ideologies: democratic, communism, fascism, neutrality.
```

### if

- Supported Scopes: any

- Supported Targets: none

```pdx
if_, CIfTrigger, A conditional trigger
if = { limit = { <triggers> } <trigger> }
```

### impassable

- Supported Scopes: STATE

- Supported Targets: any

```pdx
checks if a state is impassable
```

### intel_level_over

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Compare the absolute, percentage based, intel level the scoped country has over
the specified one:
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

### is_active_decryption_bonuses_enabled

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
checks if the country activated their active cipher decryption bonuses. Example is_active_decryption_bonuses_enabled = GER
```

### is_active_scientist

- Supported Scopes: CHARACTER

- Supported Targets: any

```pdx
Checks if the scientist of the character in scope is assigned to a project
is_scientist_active = <bool>
ex: my_character = {
        is_scientist_active = yes
        is_scientist_active = no
	}
```

### is_advisor

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
is_advisor = yes/no - Checks if the current character is an advisor
```

### is_ai

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if country is AI controlled.
```

### is_air_chief

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
_is_air_chief = yes/no - Checks if the character in scope is hired as an air chief
```

### is_ally_with

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
checks if a country is ally with another country. will check if two countries are same/in same faction/has subject master relation
Example: is_ally_with = ITA
```

### is_amphibious_invasion

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check if combat is at night
```

### is_army_chief

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
is_army_chief = yes/no - Checks if the character in scope is hired as an army chief
```

### is_army_leader

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
is_army_leader = yes/no - Checks if the current character is a army leader
```

### is_assigned

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
is_assigned = yes/no - Checks if the current unit leader is assigned to command an army/navy
```

### is_attacker

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check if attacker side in combat
```

### is_border_conflict

- Supported Scopes: STATE

- Supported Targets: any

```pdx
checks if a state is in border conflict
```

### is_border_war

- Supported Scopes: CHARACTER, COMBATANT

- Supported Targets: any

```pdx
Checks if a the combatant or leader has a border war
```

### is_capital

- Supported Scopes: STATE

- Supported Targets: none

```pdx
Is scope state a capital. 169 = { is_capital = yes }
```

### is_character

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Checks whether the character in scope matches the character in input
```

### is_character_slot

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
alias of has_advisor_role
```

### is_claimed_by

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if state is claimed by country
```

### is_coastal

- Supported Scopes: STATE

- Supported Targets: none

```pdx
check if state is coastal
```

### is_controlled_by

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if state is controlled by
```

### is_core_of

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if state is core of country
```

### is_corps_commander

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
is_corps_commander = yes/no - Checks if the current character is a corps commander
```

### is_country_leader

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
is_country_leader = yes/no - Checks if the current character is a country leader
```

### is_cryptology_department_active

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
has country an active cryptology department
```

### is_debug

- Supported Scopes: any

- Supported Targets: any

```pdx
returns true if game is in debug mode (launched with -debug argument)
```

### is_decrypting

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
checks if is currently decrypting a cipher. Example is_decrypting = GER
```

### is_defender

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check if defender side in combat
```

### is_demilitarized_zone

- Supported Scopes: STATE

- Supported Targets: any

```pdx
checks if a state is a demilitarized zone
```

### is_dynamic_country

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
returns true if the country is a dynamic country (tag is D01-D50)
```

### is_embargoed_by

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if embargoed by specified country
```

### is_embargoing

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if country is embargoing specified country
```

### is_exile_host

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Checks if scope country is hosting an exile. is_exile_host = yes
```

### is_exiled_in

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if scope country is a government in exile in target tag. is_exiled_in = ENG
```

### is_exiled_leader

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Checks if scope leader is from an exiled government. is_exiled_leader = yes
```

### is_exiled_leader_from

- Supported Scopes: CHARACTER

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if scope leader is from specified exiled government. is_exiled_leader_from = FRA
```

### is_faction_leader

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if country leads a faction
```

### is_female

- Supported Scopes: COUNTRY, CHARACTER, ACE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
checks if scoped unit leader, ace or country is female
```

### is_field_marshal

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
is_field_marshal = yes/no - Checks if the current unit leader is a field marshall
```

### is_fighting_air_units

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check if side is fighting air units
```

### is_fighting_in_terrain

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check what terrain is in combat
```

### is_fighting_in_weather

- Supported Scopes: COMBATANT

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks the weather on a combat
Example:
# true if weather is artic water
is_fighting_in_weather = artic_water
# true if weather is either artic_water or snow
is_fighting_in_weather = { artic_water snow }
```

### is_fully_controlled_by

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if state is fully controlled by specified tag
```

### is_fully_decrypted

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
checks if fully decrypted a cipher. Example is_fully_decrypted = GER
```

### is_general_captured

- Supported Scopes: CHARACTER

- Supported Targets: none

Checks if the scoped unit leader (general) is captured (by any country)

#### Examples

```pdx
my_character = {
	is_general_captured = yes
}
```

### is_government_in_exile

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Checks if scope country an exiled government. is_government_in_exile = yes
```

### is_guaranteed_by

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if guaranteed by specified country
```

### is_high_command

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
_is_high_command_ = yes/no - Checks if the character in scope is hired as high command
```

### is_hired_as_advisor

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
is_hired_as_advisor = yes/no - Checks if the current character has at least one advisor role for which they are hired
```

### is_historical_focus_on

- Supported Scopes: any

- Supported Targets: none

```pdx
check if the historical focus is active
```

### is_hosting_exile

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if scope country is hosting target tag as an exile. is_hosting_exile = FRA
```

### is_in_array

- Supported Scopes: any

- Supported Targets: none

```pdx
Checks if an element is in array
Example: is_in_array = {
	array = array_name
	value = 42
}
#shorter usage: is_in_array = { array_name = 42 }
```

### is_in_faction

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if member of any faction
```

### is_in_faction_with

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if member of same faction as specified country
```

### is_in_home_area

- Supported Scopes: STATE

- Supported Targets: any

```pdx
Checks if the first province in the state is connected to the capital of its owner
```

### is_in_peace_conference

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if the country is currently in a peaceconference
```

### is_in_state

- Supported Scopes: CHARACTER

- Supported Targets: THIS, ROOT, PREV, FROM, CAPITAL

Checks if the character is in a specific state.
Works for deployed generals (HQ location), scientists (facility location including faction programs), and operatives (mission location).

#### Example

```pdx
# Check if a general is in a specific state
any_unit_leader = {
	is_in_state = 64 # Brandenburg
}

# Check if any scientist is in the capital
every_character = {
	limit = { is_active_scientist = yes }
	is_in_state = root.capital
}
```

### is_in_tech_sharing_group

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if country is member specified technology sharing group.
Example: is_in_technology_sharing_group = commonwealth_research
```

### is_ironman

- Supported Scopes: any

- Supported Targets: none

```pdx
Check if current game is ironman.
```

### is_island_state

- Supported Scopes: STATE

- Supported Targets: any

```pdx
return true if the state is composed exclusively of one-province-islands.
More precisly, all provinces in the state have no land neighbor.
Or if they do they are connected by a strait.
(cf. is_one_state_island for checking if the state itself is an island)
ex: 145 = {
	is_island_state = yes
	is_island_state = no
}
```

### is_justifying_wargoal_against

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if country is justifying a wargoal against the target.
Example: ENG = { is_justifying_wargoal_against = GER }
```

### is_leader_visible

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Checks if the leader is visible to its owner (is_visible trigger in the leader's script)
```

### is_leading_army

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
is_leading_army = yes/no - Checks if the current unit leader is leading a single army (not army group)
```

### is_leading_army_group

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
is_leading_army_group = yes/no - Checks if the current unit leader is leading an army group (not single army)
```

### is_leading_army_in_province

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
is_leading_army_in_province = province_id # checks if the current unit leader is leading an army that has any division in a specific province. Block form { province = X include_field_marshal = yes } also counts a field marshal whose subordinate generals have a division in the province
```

### is_leading_volunteer_group

- Supported Scopes: CHARACTER, COMBATANT

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
is_leading_volunteer_group = FRA
```

### is_leading_volunteer_group_with_original_country

- Supported Scopes: CHARACTER, COMBATANT

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
is_leading_volunteer_group_with_original_country = FRA
```

### is_lend_leasing

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

### is_licensing_any_to

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Current country is licensing something to target country
Example: is_licensing_any_to = ENG
```

### is_licensing_to

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Country is licensing specific equipment to target. License is active
Example: is_licensing_to = {
	target = TAG # licensing to this country
	 #if archetype is specified equipment should not be specified
	archetype = light_tank_chassis #any light tank chassis license
	equipment = { # classical equipment reference
		type = light_tank_equipment_2
		version = 0 # optional: omit to match any version of the type
	}
}
```

### is_major

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if country is a major
```

### is_military_industrial_organization

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Checks if the Military Industrial Organisation in scope matches the input token
ex:
var:my_mio_var = {
  is_military_industrial_organization = my_mio_token
}
```

### is_mio_assigned_to_task

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Checks if the Military Industrial Organisation in scope is assigned to at least 1 task.
ex:
mio:my_mio = {
	is_mio_assigned_to_task = yes
	is_mio_assigned_to_task = no
}
```

### is_mio_available

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Checks if the available AND visible triggers in the Military Industrial Organisation in scope return true.
ex:
mio:my_mio = {
	is_mio_available = yes
	is_mio_available = no
}
```

### is_mio_trait_available

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Checks if the Military Industrial Organisation in scope has a trait matching the input token, which is also available.
ex:
mio:my_mio = {
	is_mio_trait_available = my_trait_token
	is_mio_trait_available = {
		trait = my_trait_token
		check_mio_parent_completed = no # Optional, yes by default
        check_mio_mutually_exclusive = no # Optional, yes by default
	}
}
```

### is_mio_trait_completed

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Checks if the Military Industrial Organisation in scope has a trait matching the input token, which is also completed.
ex:
mio:my_mio = {
	is_mio_trait_completed = my_trait_token
	is_mio_trait_completed = {
		trait = my_trait_token
	}
}
```

### is_mio_visible

- Supported Scopes: INDUSTRIAL_ORG

- Supported Targets: none

```pdx
Checks if the visible trigger in the Military Industrial Organisation in scope returns true.
ex:
mio:my_mio = {
	is_mio_visible = yes
	is_mio_visible = no
}
```

### is_navy_chief

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
_is_navy_chief_ = yes/no - Checks if the character in scope is hired as a navy chief
```

### is_navy_leader

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
is_navy_leader = yes/no - Checks if the current character is a navy leader
```

### is_neighbor_of

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if neighbor ( controlled territory ) with specified country
```

### is_on_continent

- Supported Scopes: STATE

- Supported Targets: none

```pdx
is state located on continent
```

### is_on_same_continent_as

- Supported Scopes: STATE, COUNTRY

- Supported Targets: any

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

### is_one_state_island

- Supported Scopes: STATE

- Supported Targets: any

```pdx
return true if the state is a one-state-island.
More precisely, all provinces in the state have no land neighbor.
Or if they do they are connected by a strait or the neighbor is inside the state.
ex: 145 = {
	is_one_state_island = yes
	is_one_state_island = no
}
```

### is_operation_type

- Supported Scopes: OPERATION

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
checks the type of operation
```

### is_operative

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
is_operative = yes/no - Checks if the current character is an operative
```

### is_operative_captured

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Checks whether the operative has the matching captured status
```

### is_owned_and_controlled_by

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if state is owned by
```

### is_owned_by

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if state is owned by
```

### is_owner_neighbor_of

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if neighbor ( owned territory ) with specified country
```

### is_political_advisor

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
is_political_advisor = yes/no - Checks if the character in scope is hired as a political advisor
```

### is_power_balance_in_range

- Supported Scopes: any

- Supported Targets: none

```pdx
checks if current value power balance is within a certain range

Example:
is_power_balance_in_range = {
	id = power_balance_id
	range = power_balance_range_id
}
```

### is_power_balance_side_active

- Supported Scopes: any

- Supported Targets: none

```pdx
checks if specified side is currently active

Example:
is_power_balance_side_active = {
	id = power_balance_id
	side = side_id
}
```

### is_preparing_operation

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
checks if preparing a specific operation.
Example:
is_preparing_operation = {
 target = ITA
 operation = operation_infiltrate_armed_forces_navy}
```

### is_promoted_from_unit

- Supported Scopes: CHARACTER

- Supported Targets: none

Checks if a unit leader was promoted from a unit (division or ship).

#### Example

```pdx
any_unit_leader = {
	is_promoted_from_unit = yes
}
```

### is_puppet

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Checks if the country is puppet of any other country
```

### is_puppet_of

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if the country is puppet of specified country
```

### is_researching_technology

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if the country is currently researching a specific technology.
Example: is_researching_technology = mechanised_infantry
```

### is_running_operation

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
checks if running a specific operation. operation can be ommitted to check for any operation
Example:
is_running_operation = {
 target = ITA
 operation = operation_infiltrate_armed_forces_navy}
```

### is_scientist_injured

- Supported Scopes: CHARACTER

- Supported Targets: any

```pdx
Checks if the scientist of the character in scope is injured
is_scientist_injured = <bool>
ex: my_character = {
        is_scientist_active = yes
	}
```

### is_special_project_being_researched

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if the country in scope is currently researching the special project in input.
ex:
SOV = {
	is_special_project_being_researched = sp:my_project
	is_special_project_being_researched = var:my_project_var
	is_special_project_being_researched = PREV # accepts variables and keywords
}
```

### is_special_project_completed

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if the country in scope has completed the special project in input.
ex:
SOV = {
	is_special_project_completed = sp:my_project
	is_special_project_completed = var:my_project_var
	is_special_project_completed = PREV # accepts variables and keywords
}
```

### is_spymaster

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check if country is Spy Master
```

### is_staging_coup

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
is_staging_coup = yes - Returns true if current country is staging a coup in another any country.
```

### is_subject

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Checks if the country is subject of any other country
```

### is_subject_of

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if the country is subject of specified country
```

### is_target_of_coup

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
is_target_of_coup = yes - Returns true if current country is being targeted by a coup from any country.
```

### is_theorist

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
is_theorist = yes/no - Checks if the character in scope is hired as a theorist
```

### is_tutorial

- Supported Scopes: any

- Supported Targets: none

```pdx
check if the tutorial is active
```

### is_unit_leader

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
is_unit_leader = yes/no - Checks if the current character is a unit leader
```

### is_unit_template_reserves

- Supported Scopes:

- Supported Targets: any

```pdx
returns true if this unit's template has the reserves priority
```

### is_winning

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check if defender side in combat
```

### land_doctrine_level

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks researched land doctrine level
```

### less_combat_width_than_opponent

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check if side has more combat width than their opponent
```

### log

- Supported Scopes: any

- Supported Targets: none

```pdx
Print message to game.log - Can be localized
```

### logistics_skill_level

- Supported Scopes: CHARACTER, COMBATANT

- Supported Targets: none

```pdx
Compares logistics skill level of a unit leader.
Example: logistics_skill_level > 5
```

### longest_war_length

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Check number of months the country has been at war
```

### manpower_per_military_factory

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Number of available manpower per factory the country has. Excluding dockyards.
manpower_per_military_factory < 1000
```

### meta_trigger

- Supported Scopes: STATE, COUNTRY, CHARACTER, COMBATANT, ACE, STRATEGIC_REGION, OPERATION, INDUSTRIAL_ORG, PURCHASE_CONTRACT, RAID_INSTANCE, SPECIAL_PROJECT, FACTION

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
meta triggers can be used for building triggers from strings and running them. following example will test if Germany has 42 pp:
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

### min_planning

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check if side has maximal planning bonus
```

### mine_threat

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
A trigger to check how dangerous enemy mines are for a country. Controlled by NAVAL_MINE_DANGER defines. Returns a value between 0 and 1. Example mine_threat > 0.5
```

### modulo_temp_variable

- Supported Scopes: any

- Supported Targets: none

```pdx
modulos a temp variable with another. Example:
modulo_temp_variable = {
  var = variable_to_modulo
  value = divisior
}
```

### multiply_temp_variable

- Supported Scopes: any

- Supported Targets: none

Multiplies a temporary variable by a value, another variable, or a math expression .

#### Examples

```pdx
multiply_temp_variable = { num_dogs = 2 }
multiply_temp_variable = {
	num_dogs = { value = num_cats  add = 1 }
}
```

### naval_strength_comparison

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Compares navies of two sides.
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

### naval_strength_ratio

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Compares the estimated navy strength between the scope country and the one set with 'tag'
naval_strength_ratio = {
  tag = GER
  ratio > 0.5
}
```

### network_national_coverage

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks network national coverage you have over a country. Example:
network_national_coverage = {
 target = GER
 value > 0.5
}
```

### network_strength

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks network strength you have in a country. Examples:
# country has a network strength greater than 50% over germany
network_strength = {
 target = GER
 value > 50
}

# country has a network strength greater than 50% over germany in state 53
network_strength = {
 target = GER
 state = 53 value > 50
}

# country has a network strength greater than 50% in state 53, regardless of the target
network_strength = {
 state = 53
 value > 50
}
```

### night

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check if combat is at night
```

### non_damaged_building_level

- Supported Scopes: STATE

- Supported Targets: none

```pdx
check if a state has enough non damaged buildings

Example:
non_damaged_building_level = {
	building = arms_factory
	level = 5
}
```

### not

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
negates content of trigger
```

### not_already_hired_except_as

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
not_already_hired_except_as = <slot> - For characters with several advisor roles, checks if the current character is already assigned in another advisor slot.
example: let's say a character can be a political advisor and a theorist. But they should only be hired in one role, never both at the same time.
then you may set in the advisor available trigger :
	advisor = {
		slot = political_advisor
		available = { not_already_hired_except_as = political_advisor }
		...
	}
	advisor = {
		slot = theorist
		available = { not_already_hired_except_as = theorist }
		...
	}
```

### num_battalions_in_states

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Checks number of battalions in states (optionally filtering on battalion types). Using a custom tooltip is highly recommended since the default tooltip leaves out some information for the sake of readability.
Example:
num_battalions_in_states = {
	count > 5 (or <, =)
	states = { 550 559 }
	types = { infantry cavalry } [optional - will count all except excluded if not specified]
	exclude = { light_armor } [optional - will count all (included) if not specified]
}
```

### num_divisions

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Will compare towards the amount of divisions a country has control over, if strength matters use has_army_size.
```

### num_divisions_in_states

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Checks number of divisions in states (optionally filtering on majority division types). Using a custom tooltip is highly recommended since the default tooltip leaves out some information for the sake of readability.
Example:
num_divisions_in_states = {
	count > 5 (or <, =)
	states = { 550 559 }
	types = { infantry cavalry } [optional - will count all except excluded if not specified]
	exclude = { light_armor } [optional - will count all (included) if not specified]
}
```

### num_faction_members

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Compares the number of members in the faction for the current country.
 Example: num_faction_members > 10
```

### num_fake_intel_divisions

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Will compare towards the amount of fake intel divisions a country has control over. .
```

### num_finished_operations

- Supported Scopes: COUNTRY

- Supported Targets: any

```pdx
Compares number of completed operations.
Example:
num_finished_operations = {
 target = ITA
 operation = operation_infiltrate_armed_forces_navy value > 35
}
```

### num_free_operative_slots

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks the number of operative a country can recruit right now.
Note that this is not necessarily greater than zero if num_operative_slots returned a number greater than the number of operative.
```

### num_nukes_being_dropped

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
total number of nukes that are currently ready to be dropped
```

### num_nukes_left_to_drop

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
number of nukes left to drop during this game tick (only useful in-between nuke drops, like in on_nuke_drop on-action, for example)
```

### num_occupied_states

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check the number of states occupied by nation
```

### num_of_available_civilian_factories

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check amount of available civilian factories
```

### num_of_available_military_factories

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check amount of available military factories
```

### num_of_available_naval_factories

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check amount of available naval factories
```

### num_of_career_profile_points

- Supported Scopes: any

- Supported Targets: any

```pdx
check amount of gained career points
```

### num_of_civilian_factories

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check amount of civilian factories
```

### num_of_civilian_factories_available_for_projects

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check amount of civilian factories available for a new project to use
```

### num_of_controlled_factories

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check the number of factories in controlled states excluding any gained or lost through trade, relations, modifiers etc.
```

### num_of_controlled_states

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check amount of controlled stats
```

### num_of_factories

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Check amount of available factories (excluding temporary sources like trade and lend-lease)
Example:
GER = { num_of_factories < 50 }
```

### num_of_military_factories

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check amount of military factories
```

### num_of_naval_factories

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check amount of naval factories
```

### num_of_nukes

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check amount of nukes
```

### num_of_operatives

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks the number of operatives the country controls
```

### num_of_owned_factories

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check the number of factories in owned states excluding any gained or lost through trade, relations, modifiers etc.
```

### num_of_supply_nodes

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check amount of supply nodes
```

### num_operative_slots

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks the number of available operative slots a country has.
If this differs from the number of operative, this does not mean the country can recruit an operative, but that it will eventually be able to.
```

### num_owned_neighbour_states

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if a country owns the amount of states neighbouring the scoped state
```

### num_planes_stationed_in_regions

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Will compare the number of planes which have bases in the specified regions. Supports < > =
Example: num_planes_stationed_in_regions = {
value < 100
regions = { 18 47 }
}
```

### num_researched_technologies

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Number of researched technologies
```

### num_subjects

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check the number of subjects of nation
```

### num_tech_sharing_groups

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks how many groups a nation is a member of
```

### num_units

### occupation_law

- Supported Scopes: STATE, COUNTRY

- Supported Targets: any

```pdx
Checks the occupation law for an occupied country, occupied state, or the default occupation law of an occupying country.

- If THIS is a country and it's the same as the PREV country, then THIS's default law is checked.
- If THIS is a country and it's different from the PREV country, then PREV's country law for THIS is checked.
- If THIS is a state, then the occupier's state law is checked.

Example:
GER = { occupation_law = autonomous_occupation }
GER = { POL = { occupation_law = foreign_civilian_oversight } }
123 = { occupation_law = local_police_force_garrison }
```

### occupied_country_tag

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
compares occupied country that creates resistance to a tag. Example: occupied_country_tag = ITA
```

### operative_leader_mission

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Checks whether the operative is performing the given mission:
operative_leader_mission = build_intel_network
```

### operative_leader_operation

- Supported Scopes: CHARACTER

- Supported Targets: none

```pdx
Checks whether the operative is performing the given operation:
operative_leader_operation = operation_rescue_operative
```

### or

- Supported Scopes: any

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
at least one entry inside trigger must be true
```

### original_research_slots

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check number of research slots at start of game
```

### original_tag

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
original tag is ( for civil wars checks )
```

### owns_any_state_of

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Check if the country owns any of the states in the list.
```

### owns_state

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, CAPITAL

```pdx
check owner for state(s)
```

### pc_current_score

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks country's total peace conference score. Only usable if the country is on the winning side.
Example:
CZE = { pc_current_score > 400 }
```

### pc_does_state_stack_demilitarized

- Supported Scopes: STATE

- Supported Targets: none

```pdx
Checks if state got demilitarized stacked on it in the peace conference.
Example:
FROM.FROM.FROM = { pc_does_state_stack_demilitarized = yes }
```

### pc_does_state_stack_dismantled

- Supported Scopes: STATE

- Supported Targets: none

```pdx
Checks if state got dismantled stacked on it in the peace conference.
Example:
FROM.FROM.FROM = { pc_does_state_stack_dismantled = yes }
```

### pc_is_forced_government

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if country has had their government force-changed in the peace conference.
Example:
CZE = { pc_is_forced_government = yes }
```

### pc_is_forced_government_by

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if country has had their government force-changed by a certain country in the peace conference.
Example:
CZE = { pc_is_forced_government_by = GER }
```

### pc_is_forced_government_to

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if country has had their government force-changed to a certain ideology in the peace conference.
Example:
CZE = { pc_is_forced_government_to = communism }
```

### pc_is_liberated

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if country has been liberated in the peace conference.
Example:
CZE = { pc_is_liberated = yes }
```

### pc_is_loser

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if country is a loser in the peace conference.
Example:
ENG = { pc_is_loser = yes }
```

### pc_is_on_same_side_as

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if country is on same side (winning or losing side) as another country in the peace conference.
Example:
POL = { pc_is_on_same_side_as = ENG }
```

### pc_is_on_winning_side

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if country is on the winning side in the peace conference.
Example:
CZE = { pc_is_on_winning_side = yes }
```

### pc_is_puppeted

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if country is a puppet, or has been released as a puppet in the peace conference.
Example:
CZE = { pc_is_puppeted = yes }
```

### pc_is_puppeted_by

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks if country is a puppet of a certain country, or has been released as a puppet by a certain country in the peace conference.
Example:
CZE = { pc_is_puppeted_by = GER }
```

### pc_is_state_claimed

- Supported Scopes: STATE

- Supported Targets: none

```pdx
Check if state is claimed (and uncontested) in conferenceExample:
pc_is_state_claimed = yes/no
```

### pc_is_state_claimed_and_taken_by

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Check if state is claimed with a take_states action in conference for TAG
Example:
pc_is_state_claimed_and_taken_by = SOV/ROOT/ROOT.FROM
```

### pc_is_state_claimed_by

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Check if state is claimed in conference by TAG
Example:
pc_is_state_claimed_by = SOV/ROOT/ROOT.FROM
```

### pc_is_state_outside_influence_for_winner

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Check if state is outside valid influence range for winner TAG in the current peace conference
Example:
pc_is_state_outside_influence_for_winner = SOV/ROOT/ROOT.FROM
```

### pc_is_winner

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if country is a winner in the peace conference.
Example:
ENG = { pc_is_winner = yes }
```

### pc_total_score

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks country's total peace conference score. Only usable if the country is on the winning side.
Example:
CZE = { pc_total_score > 400 }
```

### pc_turn

- Supported Scopes: any

- Supported Targets: none

```pdx
Checks turn number in PC.
Example:
pc_turn > 20
```

### phase

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check if we are in this combat phase
```

### planning_skill_level

- Supported Scopes: CHARACTER, COMBATANT

- Supported Targets: none

```pdx
Compares planning skill level of a unit leader.
Example: planning_skill_level > 5
```

### political_power_daily

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks if daily political power increase is more or less that specified value
 political_power_daily > 1.5
```

### political_power_growth

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Check the value of political power daily growth.Exacmple: political_power_growth > 0
```

### power_balance_daily_change

- Supported Scopes: any

- Supported Targets: none

```pdx
compares current total daily change of a power balance

Example:
power_balance_daily_change = {
	id = power_balance_id
	value > 0.5 # supported operators are: >, < and =
}
```

### power_balance_value

- Supported Scopes: any

- Supported Targets: none

```pdx
compares current value of a power balance

Example:
power_balance_value = {
	id = power_balance_id
	value > 0.5 # supported operators are: >, < and =
}
```

### power_balance_weekly_change

- Supported Scopes: any

- Supported Targets: none

```pdx
compares current total weekly change of a power balance

Example:
power_balance_weekly_change = {
	id = power_balance_id
	value > 0.5 # supported operators are: >, < and =
}
```

### print_variables

- Supported Scopes: any

- Supported Targets: none

```pdx
prints all variables in scope and temp variables to a file
Example: print_variables = {
file = log_file
text = header_text
append = yes
print_global = yes
var_list = { a b c } #optional
}
```

### province_vp

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
Check if the victory points of the combatants province is larger or less than the provinded amount.
For example:
province_vp > 2
province_vp < 3
```

### received_expeditionary_forces

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Checks that the country in scope has received the specified amount of expeditionary forces from the specified country
E.g. true if Germany is commaning more than 100 expeditionary forces from Poland:
GER = {
  received_expeditionary_forces = {
    sender = POL
    value > 100
  }
}
```

### recon_advantage

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
checks if side has an advantage in recon level
```

### region

- Supported Scopes: STATE

- Supported Targets: none

```pdx
check state's strategic area id
```

### remove_from_temp_array

- Supported Scopes: any

- Supported Targets: none

```pdx
Removes an element from a temporary array using value or index
Example: remove_from_temp_array = {
	array = array_name
	value = 42 #optional, use index or this. if neither it removes last element
	index = 3 #optional, use value or this. if neither it removes last element
}
#shorter usage: remove_from_temp_array = { array_name = 42 }
```

### reserves

- Supported Scopes: COMBATANT

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
check amount of reserves
```

### resistance

- Supported Scopes: STATE

- Supported Targets: any

```pdx
Compares the current resistance level of a state to a value. Example: resistance > 50
```

### resistance_speed

- Supported Scopes: STATE

- Supported Targets: any

```pdx
Compares the current resistance speed of a state to a value. Example: resistance_speed > 50
```

### resistance_target

- Supported Scopes: STATE

- Supported Targets: any

```pdx
Compares the target resistance level of a state to a value. Example: resistance_target > 50
```

### resize_temp_array

- Supported Scopes: any

- Supported Targets: none

```pdx
Resizes a temp array
Example: resize_temp_array = {
	array = array_name
	value = 42 #optional, if not specified and array grows the new elements are set to this (default 0)
	size = 3 #if higher than old size, new elements are added to end. otherwise last elements are removed to match to new size
}
#shorter usage: resize_temp_array = { array_name = 3 }
```

### resource_count_trigger

- Supported Scopes: STATE, COUNTRY

- Supported Targets: none

```pdx
Checks if the current scope has the specified amount of the specified resource.
Usage: <Resource> < <int>
Supported Resources: oil, aluminium, rubber, tungsten, steel, chromium, coal.
```

### round_temp_variable

- Supported Scopes: any

- Supported Targets: none

```pdx
Rounds a temporary variable
Example: round_temp_variable = num_dogs
```

### scope_exists

- Supported Scopes: any

- Supported Targets: none

```pdx
Check if the current scope exist.
This differ from for example exists that checks if the country of the scope exists.
This checks if the scope for the country exists and the other if the country itself exists in the game.
Note that variable scopes are always valid scopes.
Example:
DEN = { exists = yes } # Should always be true since DEN is always a valid scope
sp:sp_land_flamethrower_tank = {
	character = {
		scope_exists = yes
	}
} # True if the project has an assigned scientist.
var:my_var = {
	scope_exists = yes # Always true since variables are always valid scopes
}
```

### seller

- Supported Scopes: PURCHASE_CONTRACT

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Check the seller country. Example: seller = GER
```

### set_temp_variable

- Supported Scopes: any

- Supported Targets: none

Sets a temporary variable to a value, another variable, or a math expression .

#### Examples

```pdx
set_temp_variable = { num_dogs = 42 }
set_temp_variable = {
	var = num_dogs
	value = 42
	tooltip = loc_str_id_with_LEFT_and_RIGHT
}
set_temp_variable = {
	num_dogs = { value = num_cats  multiply = 2  add = 1 }
}
```

### set_temp_variable_to_random

- Supported Scopes: any

- Supported Targets: none

```pdx
sets a temp variable to a random value. example
set_temp_variable_to_random = num_dogs #sets num_dogs a random value between [0, 1)
set_temp_variable_to_random = {
	var = num_dogs #variable to set
	min = 5 #default 0. value will be set in between [min, max)
	max = 10 #default 1. value will be set in between [min, max)
	integer = yes #default no. if yes the number value will be an integer
}
```

### ships_in_area

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks for amount of ships in specified area
```

### ships_in_state_ports

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
checks for amount of ships in specified state's ports.
ships_in_state_ports = {
  type = ship_category
  state = state_id (or scopped variable)
  size = 42
}
```

### skill

- Supported Scopes: CHARACTER, COMBATANT

- Supported Targets: none

```pdx
compare leader skill levels
```

### skill_advantage

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
compare leader skill levels
```

### state

- Supported Scopes: STATE

- Supported Targets: THIS, ROOT, PREV, FROM, CAPITAL

```pdx
check state id
```

### state_and_terrain_strategic_value

- Supported Scopes: STATE

- Supported Targets: none

```pdx
Checks for state strategic value
```

### state_population

- Supported Scopes: STATE

- Supported Targets: none

```pdx
check the population in the state
```

### state_population_k

- Supported Scopes: STATE

- Supported Targets: none

```pdx
check the population in the state in thousands (use to avoid variable overflows)
```

### state_strategic_value

- Supported Scopes: STATE

- Supported Targets: none

```pdx
Checks for state strategic value
```

### stockpile_ratio

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Compares the ratio of equipment archetype in stockpile vs used. a value of 2 means we have double in stockpile of what is fielded or in training.
```

### strength_ratio

- Supported Scopes: COUNTRY

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Compares the estimated army strength between the scope country and the one set with 'tag'
```

### subtract_from_temp_variable

- Supported Scopes: any

- Supported Targets: none

Subtracts a value, a variable, or a math expression from a temporary variable.

#### Examples

```pdx
subtract_from_temp_variable = { num_dogs = 5 }
subtract_from_temp_variable = {
	num_dogs = { value = num_cats  multiply = 2 }
}
```

### surrender_progress

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
check if a country is close to surrendering
```

### tag

- Supported Scopes: COUNTRY, CHARACTER, COMBATANT

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
country tag trigger
```

### target_conscription_amount

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Checks the target conscription amount of the country.
```

### temperature

- Supported Scopes: COMBATANT

- Supported Targets: none

```pdx
check combat province temperature
```

### threat

- Supported Scopes: any

- Supported Targets: none

```pdx
check the global threat value (world tension). 0-1 value
```

### unit_organization

- Supported Scopes:

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Check scope unit organization status 0-1: Example unit_organization < 1
```

### unit_strength

- Supported Scopes:

- Supported Targets: THIS, ROOT, PREV, FROM, OWNER, CONTROLLER, OCCUPIED, CAPITAL

```pdx
Check scope unit strength status 0-1: Example unit_strength < 1
```

### war_length_with

- Supported Scopes: COUNTRY

- Supported Targets: none

```pdx
Check number of months the country has been at war with X for Y months.
 war_length_with = { tag = X months > Y }
```

---
