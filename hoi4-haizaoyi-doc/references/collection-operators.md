# HOI4 集合操作符 Collection Operator 速查（含代码示例，5 条）

> 来源: https://hoi4doc.dev/  （官方脚本语法库，英文原文描述 + 代码示例）
> 用法: 关键字搜索 `grep -n "关键字" 本文件`；条目含**作用域 / 目标 / 代码示例 / 相关条目**。
> 中文含义速查另见技能内同主题简表（如 effects-list.md、modifiers-list-full.md、triggers-list.md）。

---

## controlled_states

> 路径: Collection Operators

All states controlled by the current country.

Will be used to localize if used as first operator after an input that accepts operator localization.

### Example

```pdx
collection_size = {
    input = game:all_countries
    operators = { controlled_states }
    value > 5
}
```

Source: Script Collection Operator Documentation

**相关条目**: controlled_states（Dynamic Variable）；num_controlled_states（Dynamic Variable）；owned_controlled_states（Dynamic Variable）；num_of_controlled_states（Trigger）；num_owned_controlled_states（Dynamic Variable）；owned_states（Collection Operator）；is_controlled_by（Trigger）

---

## country_and_all_subjects

> 路径: Collection Operators

The current country and all its subjects.

If the country has no subjects, then the collection will only contain the country itself.

Will be used to localize if used as first operator after an input that accepts operator localization.

### Example

```pdx
collection_size = {
    input = game:scope
    operators = { country_and_all_subjects }
    value > 1
}
```

Source: Script Collection Operator Documentation

**相关条目**: subjects（Dynamic Variable）；num_subjects（Trigger）；subjects_autonomy_gain（Modifier）；autonomy_manpower_share_from_subjects（Modifier）；Country（Localization Object）；all_country（Trigger）；any_country（Trigger）

---

## faction_members

> 路径: Collection Operators

Gets all the faction members of the provided country (including the country itself).

The collection will be empty if there are no faction members.

Will be used to localize if used as first operator after an input that accepts operator localization.

### Example

```pdx
collection_size = {
    input = game:all_countries
    operators = { faction_members }
    value > 3
}
```

Source: Script Collection Operator Documentation

**相关条目**: faction_members（Dynamic Variable）；num_faction_members（Trigger）；Faction（Localization Object）；is_in_faction（Trigger）；leave_faction（Effect）；add_to_faction（Effect）；create_faction（Effect）

---

## limit = PAYLOAD

> 路径: Collection Operators

Filters the collection by a trigger.

### Example

```pdx
collection_size = {
    input = game:all_countries
    operators = { trigger = { has_government = democratic } }
    value > 2
}
```

Source: Script Collection Operator Documentation

**相关条目**: surrender_limit（Modifier）；forced_surrender_limit（Modifier）；max_surrender_limit_offset（Modifier）；<Building>_max_level_terrain_limit（Modifier）；state_<Building>_max_level_terrain_limit（Modifier）

---

## owned_states

> 路径: Collection Operators

All states owned states by the current country.

Will be used to localize if used as first operator after an input that accepts operator localization.

### Example

```pdx
collection_size = {
    input = game:all_countries
    operators = { owned_states }
    value > 5
}
```

Source: Script Collection Operator Documentation

**相关条目**: owned_states（Dynamic Variable）；num_owned_states（Dynamic Variable）；owned_controlled_states（Dynamic Variable）；num_owned_neighbour_states（Trigger）；num_owned_controlled_states（Dynamic Variable）；controlled_states（Collection Operator）；is_owned_by（Trigger）；all_owned_state（Trigger）

---
