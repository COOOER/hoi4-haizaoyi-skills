# HOI4 本地化格式化器 Localization Formatter 速查（含代码示例，8 条）

> 来源: https://hoi4doc.dev/  （官方脚本语法库，英文原文描述 + 代码示例）
> 用法: 关键字搜索 `grep -n "关键字" 本文件`；条目含**作用域 / 目标 / 代码示例 / 相关条目**。
> 中文含义速查另见技能内同主题简表（如 effects-list.md、modifiers-list-full.md、triggers-list.md）。

---

## advisor_desc

> 路径: Localization Formatters

The advisor_desc formatter gets the description for the advisor.

### Localization Scope Object

The formatter requires the following Localization Scope Objects to be defined:

- `Country` - The country that the idea is associated with.

### Example

```pdx
custom_effect_tooltip = advisor_desc|hjalmar_schacht
```

Source: Localization Formatters Documentation

**相关条目**: idea_desc（Localization Formatter）；country_leader_desc（Localization Formatter）；is_advisor（Trigger）；activate_advisor（Effect）；add_advisor_role（Effect）；has_advisor_role（Trigger）；political_advisor（Dynamic Variable）；deactivate_advisor（Effect）

---

## building_state_modifier

> 路径: Localization Formatters

The building_state_modifier gets the state modifiers for the provided building template and the provided scope.

The formatter takes special care of the following parameters:

- INDENT: The indent to be added to all lines of the state modifier description (including header line).

### Example:

```pdx
custom_effect_tooltip = building_state_modifier|dam
```

Source: Localization Formatters Documentation

**相关条目**: add_extra_state_shared_building_slots（Effect）；add_state_modifier（Effect）；add_state_resistance_compliance_modifier（Effect）；remove_state_resistance_compliance_modifier（Effect）；Building（Localization Object）；building_level（Dynamic Variable）；damage_building（Effect）；remove_building（Effect）

---

## character_name

> 路径: Localization Formatters

The character_name formatter gets the name of the character.

### Example:

```pdx
custom_effect_tooltip = character_name|hjalmar_schacht
```

Source: Localization Formatters Documentation

**相关条目**: set_character_name（Effect）；idea_name（Localization Formatter）；constant NAME（Collection Input）；set_party_name（Effect）；set_state_name（Effect）；collection NAME（Collection Input）；set_leader_name（Effect）；has_officer_name（Trigger）

---

## country_culture

> 路径: Localization Formatters

The country_culture formatter formats the string using the country's cultural override (`TAG_token`) if it exists,

otherwise the generic version (`token`).

### Localization Scope Object

The formatter requires the following Localization Scope Objets to be defined:

- `Country` - The country that the idea is associated with.

### Example

```pdx
custom_effect_tooltip = country_culture|generic_tank_organisation
```

Source: Localization Formatters Documentation

**相关条目**: country_leader_desc（Localization Formatter）；Country（Localization Object）；all_country（Trigger）；any_country（Trigger）；annex_country（Effect）；country_event（Effect）；every_country（Effect）；all_country_of（Trigger）

---

## country_leader_desc

> 路径: Localization Formatters

The country_leader_desc formatter gets the description for a possible country leader.

### Localization Scope Object

No scope needed - This formatter searches in the database for the character with given ideology.

### Parameters

The formatter supports two additional parameters, INDENT and IDEOLOGY

- IDEOLOGY: (Mandatory) Select the characters ideology leader role to use, use the ideology group token prefixed with 'token:'.

- INDENT: (Optional) The indent to be added to all lines of the country leader trait description (including header line).

### Example

```pdx
custom_effect_tooltip = country_leader_desc|hjalmar_schacht

custom_effect_tooltip = {
	localization_key = country_leader_desc|hjalmar_schacht
	IDEOLOGY = token:fascism
	INDENT = 2_SPACES
```

Source: Localization Formatters Documentation

**相关条目**: idea_desc（Localization Formatter）；advisor_desc（Localization Formatter）；country_leader（Dynamic Variable）；is_country_leader（Trigger）；has_country_leader（Trigger）；kill_country_leader（Effect）；can_be_country_leader（Trigger）；create_country_leader（Effect）

---

## idea_desc

> 路径: Localization Formatters

The idea_desc formatter gets the description for the idea.

### Localization Scope Object

The formatter requires the following Localization Scope Objects to be defined:

- `Country` - The country that the idea is associated with.

### Example

```pdx
custom_effect_tooltip = idea_desc|canadian_pacific_railway
```

Source: Localization Formatters Documentation

**相关条目**: advisor_desc（Localization Formatter）；country_leader_desc（Localization Formatter）；idea_name（Localization Formatter）；has_idea（Trigger）；add_timed_idea（Effect）；modify_timed_idea（Effect）；has_idea_with_trait（Trigger）；has_allowed_idea_with_traits（Trigger）

---

## idea_name

> 路径: Localization Formatters

The idea_name formatter formats gets the name for the idea.

### Localization Scope Object

The formatter requires the following Localization Scope Objects to be defined:

- `Country` - The country that the idea is associated with.

### Example

```pdx
custom_effect_tooltip = idea_name|canadian_pacific_railway
```

Source: Localization Formatters Documentation

**相关条目**: idea_desc（Localization Formatter）；has_idea（Trigger）；add_timed_idea（Effect）；modify_timed_idea（Effect）；has_idea_with_trait（Trigger）；has_allowed_idea_with_traits（Trigger）；has_available_idea_with_traits（Trigger）；character_name（Localization Formatter）

---

## tech_effect

> 路径: Localization Formatters

The tech_effect formatter gets the effect of finishing a technology.

### Localization Scope Object

The formatter requires the following Localization Scope Objects to be defined:

- `Country` - The country that the tech is associated with.

### Example

```pdx
custom_effect_tooltip = tech_effect|early_transport_plane
```

Source: Localization Formatters Documentation

**相关条目**: meta_effect（Effect）；sound_effect（Effect）；hidden_effect（Effect）；effect_tooltip（Effect）；for_loop_effect（Effect）；while_loop_effect（Effect）；scoped_sound_effect（Effect）；custom_effect_tooltip（Effect）

---
