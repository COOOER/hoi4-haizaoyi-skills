# HOI4 集合输入 Collection Input 速查（含代码示例，6 条）

> 来源: https://hoi4doc.dev/  （官方脚本语法库，英文原文描述 + 代码示例）
> 用法: 关键字搜索 `grep -n "关键字" 本文件`；条目含**作用域 / 目标 / 代码示例 / 相关条目**。
> 中文含义速查另见技能内同主题简表（如 effects-list.md、modifiers-list-full.md、triggers-list.md）。

---

## collection NAME

> 路径: Collection Inputs

Use a named collection as input.

### Example

```pdx
collection_size = {
    input = collection:my_named_collection
    value > 42
}
```

Source: Script Collection Input Documentation

**相关条目**: collection_size（Trigger）；collection_contains（Trigger）；count_in_collection（Trigger）；any_collection_element（Trigger）；all_collection_elements（Trigger）；every_collection_element（Effect）；has_resources_in_collection（Trigger）；constant NAME（Collection Input）

---

## constant NAME

> 路径: Collection Inputs

Use a constant as input.

### Example

```pdx
collection_size = {
	input = constant:my_constant
	value > 42
}
```

Source: Script Collection Input Documentation

**相关条目**: collection NAME（Collection Input）；idea_name（Localization Formatter）；character_name（Localization Formatter）；set_party_name（Effect）；set_state_name（Effect）；set_leader_name（Effect）；has_officer_name（Trigger）；reset_state_name（Effect）

---

## game all_countries

> 路径: Collection Inputs

All existing countries (including government in exile).

### Example

```pdx
has_resources_in_collection = {
	collection = game:all_countries
	resource = steel
	amount > 799
	extracted = yes
}
```

Source: Script Collection Input Documentation

**相关条目**: game all_possible_countries（Collection Input）；game scope（Collection Input）；game all_states（Collection Input）；has_game_rule（Trigger）；game_rules_allow_achievements（Trigger）；countries（Dynamic Variable）；core_countries（Dynamic Variable）；occupied_countries（Dynamic Variable）

---

## game all_possible_countries

> 路径: Collection Inputs

All countries (including those that doesn't exist).

### Example

```pdx
has_resources_in_collection = {
	collection = collection:all_possible_countries
	resource = steel
	amount > 799
	extracted = yes
}
```

Source: Script Collection Input Documentation

**相关条目**: game all_countries（Collection Input）；every_possible_country（Effect）；game scope（Collection Input）；game all_states（Collection Input）；has_game_rule（Trigger）；game_rules_allow_achievements（Trigger）；countries（Dynamic Variable）；core_countries（Dynamic Variable）

---

## game all_states

> 路径: Collection Inputs

All existing states.

### Example

```pdx
collection_size = {
	input = game:all_states
	value > 42
}
```

Source: Script Collection Input Documentation

**相关条目**: game scope（Collection Input）；game all_countries（Collection Input）；game all_possible_countries（Collection Input）；has_game_rule（Trigger）；game_rules_allow_achievements（Trigger）；states（Dynamic Variable）；core_states（Dynamic Variable）；owned_states（Dynamic Variable）

---

## game scope

> 路径: Collection Inputs

Current scope object.

### Example

```pdx
collection_size = {
    input = {
        input = game:scope
        operators = { faction_members }
    }
	value > 42
}
```

Source: Script Collection Input Documentation

**相关条目**: game all_states（Collection Input）；game all_countries（Collection Input）；game all_possible_countries（Collection Input）；Scope（Localization Object）；scope_exists（Trigger）；for_each_scope_loop（Effect）；random_scope_in_array（Effect）；has_game_rule（Trigger）

---
