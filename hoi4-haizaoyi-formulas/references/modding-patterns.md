# HOI4 Mod 常见模式与避坑指南

本文件记录莉维妮娅Mod开发过程中踩过的坑和验证过的正确写法。

---

## 1. 军官团精神（NSB DLC）

### 三种精神槽位

| category | 说明 | 需要DLC |
|----------|------|---------|
| `academy_spirit` | 军官学院精神 | NSB |
| `division_command_spirit` | 师司令部精神 | NSB |
| `army_spirit` | 陆军精神 | NSB |

### 标准模板

```pdx
ideas = {
    academy_spirit = {
        MY_academy_spirit = {
            picture = generic_army_war_college
            ledger = army
            visible = {
                original_tag = TAG
                power_balance_value = { id = MY_bop value > 0.5 }
            }
            available = {
                has_military_academy = yes
            }
            modifier = {
                custom_modifier_tooltip = my_spirit_tt
                hidden_modifier = {
                    # 效果生效但不在tooltip显示数字
                    army_leader_start_level = 1
                    army_leader_start_attack_level = 1
                }
                # 可见效果
                wounded_chance_factor = -0.15
            }
            ai_will_do = { factor = 10 }
        }
    }
}
```

### 关键规则

- `custom_modifier_tooltip` 和 `hidden_modifier` **必须写在 `modifier = {}` 块内部**，不能写在idea顶层
- `hidden_modifier` 里的效果生效但不显示数字
- `ledger = army` 把精神挂在陆军页下
- `army` 不是合法category！陆军精神用 `army_spirit`

### 常见错误

| 错误写法 | 正确写法 | 说明 |
|---------|---------|------|
| `army_defense_factor` | `army_defence_factor` | 英式拼写defence |
| `entrenchment_speed` | `dig_in_speed_factor` | 堑壕速度 |
| `army` (category) | `army_spirit` | category名不对 |

---

## 2. 权力平衡（BOP）

### 文件位置

`common/bop/xxx.txt`

### 标准结构（参考原版CZE）

```pdx
MY_bop = {
    initial_value = 0
    left_side = left_side_name
    right_side = right_side_name
    decision_category = my_bop_category

    # 中间中立区（顶层range）
    range = {
        id = MY_bop_middle
        min = -0.10
        max = 0.10
        modifier = { }
    }

    # 右侧side（先写右边）
    side = {
        id = MY_bop_right_side
        icon = GFX_bop_right_side

        # 从内到外排列：先写靠近middle的，再写最外的
        range = {
            id = MY_bop_right_1
            min = 0.10
            max = 0.33
            modifier = { }
        }
        range = {
            id = MY_bop_right_2
            min = 0.33
            max = 0.66
            on_activate = { set_power_balance_gfx = { ... } }
            on_deactivate = { set_power_balance_gfx = { ... } }
            modifier = { }
        }
        range = {
            id = MY_bop_right_3
            min = 0.66
            max = 1
            modifier = { }
        }
    }

    # 左侧side（后写左边）
    side = {
        id = MY_bop_left_side
        icon = GFX_bop_left_side

        # 同样从内到外
        range = {
            id = MY_bop_left_1
            min = -0.33
            max = -0.10
            modifier = { }
        }
        range = {
            id = MY_bop_left_2
            min = -0.66
            max = -0.33
            modifier = { }
        }
        range = {
            id = MY_bop_left_3
            min = -1
            max = -0.66
            modifier = { }
        }
    }
}
```

### 关键规则（血泪经验）

1. **side里range必须从内到外排列**：先写靠近middle的range，再写最外的range
2. **右边side先写，左边side后写**（和原版CZE一致）
3. **middle边界用 -0.10 / 0.10**，不要用-0.12这种容易精度出问题的数
4. **range之间必须无缝衔接**：前一个range的max = 后一个range的min
5. **检查BOP值**：`power_balance_value = { id = MY_bop value > 0.5 }`

### 切换图标

```pdx
on_activate = {
    set_power_balance_gfx = {
        id = MY_bop
        side = MY_bop_right_side
        gfx = GFX_bop_right_improved_side
    }
}
on_deactivate = {
    set_power_balance_gfx = {
        id = MY_bop
        side = MY_bop_right_side
        gfx = GFX_bop_right_side
    }
}
```

---

## 3. 占领区法案（Occupation Laws）

### 文件位置

`common/occupation_laws/xxx.txt`

### 关键规则

- **文件不需要外层 `occupation_laws = {}` 包裹**，直接写法案定义
- **icon直接写数字**：`icon = 1`，不用写 "GFX_xxx:1"
- **visible里用 `tag = TAG` 限制只有特定国家可见**

### 标准模板

```pdx
MY_occupation_law = {
    icon = 1
    sound_effect = "Martial_Law_Interface_Occupation"

    visible = {
        tag = MY_TAG
    }

    fallback_law = foreign_civilian_oversight

    state_modifier = {
        resistance_target = -0.20
        resistance_decay = 0.30
        compliance_gain = 0.02
        local_factories = 0.15
        local_resources = 0.10
        local_manpower = 0.03
        required_garrison_factor = -0.20
        resistance_damage_to_garrison = -0.30
    }

    suppressed_state_modifier = {
        compliance_gain = 0.03
        local_factories = 0.05
    }

    gui_order = 1

    ai_will_do = {
        base = 100
    }
}
```

### 合法modifier key速查

| key | 说明 | 示例值 |
|-----|------|--------|
| `resistance_target` | 抵抗目标值 | -0.20 = -20% |
| `resistance_decay` | 抵抗下降速度 | 0.30 = +30% |
| `compliance_gain` | 每日顺从度增长 | 0.02 = 每日+0.02 |
| `local_factories` | 当地工厂产出比例 | 0.15 = +15% |
| `local_resources` | 当地资源产出比例 | 0.10 = +10% |
| `local_manpower` | 当地人力比例 | 0.03 = +3% |
| `required_garrison_factor` | 驻军需求 | -0.20 = -20% |
| `resistance_damage_to_garrison` | 驻军所受游击队伤害 | -0.30 = -30% |
| `no_compliance_gain` | 禁止顺从度增长 | 1 = 是 |

### 常见错误

| 错误写法 | 正确写法 | 说明 |
|---------|---------|------|
| `compliance_growth` | `compliance_gain` | 不是growth |
| `resistance_damage_to_garrisons` | `resistance_damage_to_garrison` | 没有s |
| `resistance_growth` | `resistance_decay` | 用decay不是growth |
| `icon = "GFX_...:1"` | `icon = 1` | 直接写数字 |
| 外层 `occupation_laws = {}` | 不需要 | 和decisions一样不要外层包裹 |

---

## 4. 通用避坑

### 编码

| 文件类型 | 编码 | 换行 |
|---------|------|------|
| .txt 脚本文件 | UTF-8 无BOM | LF |
| .yml 本地化 | UTF-8 带BOM | LF |

### 决议文件

- **不需要外层 `decisions = {}` 包裹**，直接写决议组和决议

### modifier拼写

- 英式拼写：`defence` 不是 `defense`
- 堑壕速度：`dig_in_speed_factor` 不是 `entrenchment_speed`
- 查key名：grep `references/modifiers_l_simp_chinese.yml`
