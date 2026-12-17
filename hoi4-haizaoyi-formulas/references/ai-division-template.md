# 钢铁雄心 4 AI 编制模板编写完全指南

版本： 2024-08 (基于最新 AI 模板系统重构)  
适用文件路径： `common/ai_templates/*.txt`  
作者： aphazero 辅助生成  

---

## 第一章节：AI 编制系统机制全览

### 一、背景与重构说明
AI 编制系统（AI Templates）历史上行为复杂且难以预测。2023-10 版本后 underwent 了大规模修复与重构，使其行为更符合逻辑。
- 旧参数： 部分旧参数已被弃用或重命名，后续将被清理。
- 核心逻辑： 脚本作者指定“目标模板”（Target Templates），AI 在升级编制时试图达成这些目标。
- 文件位置： 定义于 `common/ai_templates/` 目录下的 `.txt` 文件中。

### 二、核心工作机制
#### 1. 角色与目标模板 (Role & Target Templates)
- 角色 (Role)： 模板定义在“角色”层级（如 `infantry`, `armor`, `cavalry`）。这些 token 由脚本定义，并被 `role_ratio` AI 策略 targeting。
- 目标模板 (Target Template)： 每个角色下可定义多个目标模板。AI 根据优先级选择其中一个作为“当前目标模板”。
- 最佳匹配 (Best Match)： AI 会比较现有编制，找到与“当前目标模板”最匹配的一个。匹配度（Match Score）范围为 0.0 到 1.0（1.0 = 100% 匹配）。

#### 2. 升级逻辑 (Upgrade Logic)
- 非原地修改： AI 永远不会原地修改模板。当决定升级时，它会复制“最佳匹配”模板，并修改副本以提高匹配度。
- XP 花费： 陆军经验花费优先级由 `land_xp_spend_priority` 策略控制，模板升级是主要消耗途径之一。
- 数量控制： AI 想要多少个特定角色的师，由 `role_ratio` AI 策略决定。

#### 3. 调试命令
在控制台输入以下命令以查看 AI 编制行为：
```hoi4
imgui show ai_templates
# 显示哪些模板被 targeting，以及哪些现有模板是 best matches

imgui show ai_division_production
# 显示 AI 想要每个角色的师团数量
```

---

## 第二章节：模板结构与参数详解

### 一、角色级模板条目 (Role-Level Template Entry)
这是最外层的代码块，定义了一个角色下的所有可能性。

```hoi4
infantry_generic = {

    # 1. 国家限制 (二选一，不可混用)
    # 确定哪些国家使用此条目。若都不写或都写，行为未定义。
    # 建议：确保每个国家针对某角色最多只有一个条目。
    blocked_for = {
        GER
        JAP
    }
    # 或
    available_for = {
        ENG
        FRA
    }

    # 2. 角色 Token
    # 必须与 AI 策略 role_ratio 中使用的 token 一致
    role = infantry

    # 3. 角色级升级优先级
    # 用于加权随机选择 AI 升级哪个角色的模板。
    # 设为 0 可防止 AI 花费 XP 升级此角色。
    upgrade_prio = {
        factor = 1
        modifier = {
            factor = 5
            # 触发器示例：有战争时优先级更高
            has_war = yes
        }
    }

    ## 下方属于该角色的具体目标模板 ##
    # 见第二节第二部分
}
```

### 二、目标模板 (Target Template)
定义在角色级条目内部，是 AI 实际试图达成的具体编制结构。

```hoi4
    infantry_1 = {

        # 1. 增援优先级 (可选)
        # 0=低 (如驻军), 1=正常 (默认), 2=高 (如精英部队)
        reinforce_prio = 0

        # 2. 自定义图标 (可选)
        # 决定生成模板的图标 ID
        custom_icon = 7

        # 3. 师团命名组 (可选)
        # 默认使用分支来源模板的命名组
        division_names_group = GER_MEC_01

        # 4. 目标模板优先级
        # 确定性选择哪个模板为“当前目标”。若优先级相同，顺序靠前的优先。
        upgrade_prio = {
            factor = 1
            modifier = {
                factor = 1.5
                has_tech = support_weapons
            }
        }

        # 5. 启用条件 (可选)
        # 国家_scope_触发器。若为 false，AI 假装此模板不存在。
        enable = {
            date < 1940.3.14
        }

        # 6. 允许战场升级 (可选)
        # 国家_scope_触发器。若为 true，AI 会考虑将前线部队升级为此模板。
        can_upgrade_in_field = {
            has_equipment = { infantry_equipment > 3000 }
        }

        # 7. 目标编制内容 (核心)
        target_template = {
            # 期望的支援连。若科研允许，AI 会尝试添加。
            support = {
                engineer = 1
                anti_air = 1
                artillery = 1
            }
            # 期望的线列兵团。若科研允许，AI 会尝试添加。
            regiments = {
                infantry = 6
            }
        }

        # 8. 替换链 (可选)
        # 当匹配度达到 replace_at_match 时，切换到 replace_with 定义的下一个模板。
        replace_at_match = 0.9
        replace_with = infantry_2
        target_min_match = 0.9
    }
```

### 三、参数详细说明表

| 参数名 | 层级 | 类型 | 说明 |
| :--- | :--- | :--- | :--- |
| `blocked_for` | 角色级 | Tag 列表 | 禁止使用此模板的国家列表 |
| `available_for` | 角色级 | Tag 列表 | 允许使用此模板的国家列表 |
| `role` | 角色级 | Token | 兵种角色 (infantry, armor, etc.) |
| `upgrade_prio` | 角色/目标 | 数值块 | 权重因子，决定被选中的概率 |
| `reinforce_prio` | 目标级 | 整数 (0-2) | 增援优先级，影响补给和替换顺序 |
| `custom_icon` | 目标级 | 整数 | 模板图标 ID |
| `division_names_group` | 目标级 | 字符串 | 师团命名组 ID |
| `enable` | 目标级 | 触发器 | 启用此目标模板的条件 |
| `can_upgrade_in_field` | 目标级 | 触发器 | 允许前线部队升级的条件 |
| `target_template` | 目标级 | 结构块 | 具体的支援连和兵团配置 |
| `replace_at_match` | 目标级 | 浮点数 | 匹配度达到此值时触发替换链 |
| `replace_with` | 目标级 | 模板名 | 替换链的下一个目标模板名 |
| `target_min_match` | 目标级 | 浮点数 | 下一个模板的最小匹配度要求 |

---

## 第三章节：升级链与 gated  progression

### 一、基础升级链 (Replace-With Chain)
AI 不会一次性跳到最终模板，而是通过 `replace_with` 链式升级。

```hoi4
# 模板 A -> 模板 B -> 模板 C
infantry_1 = {
    upgrade_prio = { factor = 1 }
    target_template = { regiments = { infantry = 6 } }
    
    # 当 AI 编制与 infantry_1 匹配度达到 0.9 时
    replace_at_match = 0.9
    # 切换到 infantry_2 作为新目标
    replace_with = infantry_2
    # 且现有编制与 infantry_2 的匹配度至少为 0.9
    target_min_match = 0.9
}

infantry_2 = {
    upgrade_prio = { factor = 1 }
    target_template = { regiments = { infantry = 9 } }
    # 继续链式升级...
    replace_with = infantry_3
}
```

### 二、 gated  Progression (科技/时间 gating)
通过 `upgrade_prio` 的 modifier 控制不同阶段的优先级，实现科技解锁后的自动过渡。

```hoi4
armor_ENG = {
    available_for = { ENG }
    role = armor

    # 角色级优先级：研究坦克科技后，优先升级装甲模板
    upgrade_prio = {
        factor = 2
        modifier = {
            factor = 7
            OR = {
                has_tech = basic_medium_tank
                has_tech = basic_medium_tank_chassis
            }
        }
    }

    # 阶段 1: 初始轻型装甲
    light_armor_default_ENG = {
        upgrade_prio = {
            factor = 1
            modifier = {
                factor = 3
                date < 1938.1.1  # 仅在早期优先
            }
        }
        target_template = {
            regiments = { light_armor = 3 motorized = 2 }
        }
        replace_with = light_armor_2_ENG
        replace_at_match = 0.9
    }

    # 阶段 2: 改进型轻型装甲
    light_armor_2_ENG = {
        upgrade_prio = {
            factor = 1
            modifier = {
                factor = 1.5
                OR = {
                    has_tech = basic_light_tank
                    has_tech = improved_light_tank
                }
            }
        }
        target_template = {
            regiments = { light_armor = 4 motorized = 5 }
        }
        # 防止过早切换到中型坦克，除非匹配度足够高
        replace_with = medium_armor_default_ENG
        target_min_match = 0.5
    }
}
```

### 三、匹配度控制技巧
- `target_min_match` 的作用： 防止 AI 在现有编制与下一个目标差异过大时强行切换。
    - 若设置过低（如 0.1），AI 可能会跳过中间步骤，导致编制混乱。
    - 若设置过高（如 0.9），AI 会等待现有编制慢慢进化到接近下一个目标。
- `upgrade_prio` 的权重：
    - 若两个模板优先级相同，顺序靠前的优先。
    - 利用 `modifier` 动态调整优先级，确保科技解锁后新模板优先级最高。

---

## 第四章节：触发器与条件编写

### 一、常用触发器 (Triggers)
AI 模板中的 `enable`, `blocked_for`, `upgrade_prio modifier` 使用标准的 HOI4 触发器。

#### 1. 时间与状态
```hoi4
enable = {
    date > 1939.1.1
    has_war = yes
}
```

#### 2. 科技检查
```hoi4
upgrade_prio = {
    factor = 1
    modifier = {
        factor = 5
        has_tech = basic_medium_tank
    }
}
```

#### 3. 国家与意识形态
```hoi4
available_for = {
    GER
    ITA
}
# 或在 enable 中检查
enable = {
    has_government = fascism
}
```

#### 4. 装备库存
```hoi4
can_upgrade_in_field = {
    has_equipment = { 
        infantry_equipment > 3000 
        artillery_equipment > 500
    }
}
```

### 二、逻辑运算符
与 AI 策略一致，支持嵌套逻辑。

```hoi4
enable = {
    OR = {
        has_war_with = SOV
        AND = {
            has_war_with = USA
            NOT = { has_war_with = ENG }
        }
    }
}
```

### 三、作用域 (Scope)
- 默认 Scope： Country Scope (本国)。
- 注意： `blocked_for` 和 `available_for` 内部直接写 Tag 列表，不使用触发器语法。
- 触发器内： 可以使用 `TAG = { ... }` 切换作用域检查他国状态。

---

## 第五章节：实战示例代码

### 一、通用步兵 progression (6 步 -> 9 步 2 炮)
```hoi4
infantry_generic = {
    blocked_for = { GER JAP } # 排除有特殊模板的国家
    role = infantry

    upgrade_prio = {
        factor = 1
        modifier = {
            factor = 2
            has_war = yes
        }
    }

    # 早期 6 步
    infantry_1 = {
        reinforce_prio = 1
        upgrade_prio = {
            factor = 1
            modifier = {
                factor = 1.5
                date < 1940.1.1
            }
        }
        enable = {
            always = yes
        }
        target_template = {
            support = {
                engineer = 1
                artillery = 1
            }
            regiments = {
                infantry = 6
            }
        }
        replace_at_match = 0.9
        replace_with = infantry_2
        target_min_match = 0.8
    }

    # 后期 9 步 2 炮
    infantry_2 = {
        reinforce_prio = 1
        upgrade_prio = {
            factor = 1
            modifier = {
                factor = 2
                date > 1940.1.1
            }
        }
        target_template = {
            support = {
                engineer = 1
                recon = 1
                artillery = 1
                anti_air = 1
            }
            regiments = {
                infantry = 9
                artillery_brigade = 2
            }
        }
    }
}
```

### 二、特定国家装甲 progression (带工厂数检查)
```hoi4
armor_USA = {
    available_for = { USA }
    role = armor

    upgrade_prio = {
        factor = 2
        modifier = {
            factor = 5
            has_tech = basic_medium_tank
        }
    }

    medium_armor_default_USA = {
        upgrade_prio = {
            factor = 1
            modifier = {
                factor = 3
                has_tech = basic_medium_tank
            }
            modifier = {
                factor = 0.1
                num_of_military_factories < 50 # 工厂太少时不优先升级
            }
        }
        target_template = {
            support = {
                engineer = 1
                maintenance_company = 1
                anti_air = 1
            }
            regiments = {
                medium_armor = 4
                motorized = 5
            }
        }
        replace_with = medium_armor_2_USA
        replace_at_match = 0.9
        target_min_match = 0.8
    }

    medium_armor_2_USA = {
        upgrade_prio = {
            factor = 1
            modifier = {
                factor = 4
                has_tech = improved_medium_tank
            }
        }
        target_template = {
            support = {
                engineer = 1
                maintenance_company = 1
                logistics_company = 1
                anti_air = 1
            }
            regiments = {
                medium_armor = 8
                motorized = 8
            }
        }
    }
}
```

---

## 第六章节：编写规范与注意事项

### 一、格式规范
1.  括号匹配： 确保每个 `{` 都有对应的 `}`，嵌套层级清晰。
2.  空格使用： `key = value` 两侧建议保留空格，保持代码可读性。
3.  注释： 使用 `#` 添加注释，说明每个模板的意图（如“早期过渡”、“后期主力”）。
4.  命名 convention： 模板名建议包含角色、阶段、国家（若特定），如 `infantry_1_generic`, `armor_medium_GER`。

### 二、常见错误
```hoi4
# 错误 1：混用 blocked_for 和 available_for
infantry_test = {
    blocked_for = { GER }
    available_for = { FRA } # 错误！只能选其一
}

# 错误 2：role 定义缺失
infantry_test = {
    # role = infantry # 错误！必须定义 role
}

# 错误 3：replace_with 指向不存在的模板
infantry_1 = {
    replace_with = infantry_3 # 错误！若 infantry_3 未定义，链式断裂
}

# 错误 4：target_template 格式错误
target_template = {
    support = {
        engineer = 1
        anti_air = 2.5 # 错误！数量必须为整数
    }
}
```

### 三、性能与逻辑优化
1.  唯一性原则： 确保每个国家针对每个 `role` 最多只有一个角色级条目生效。若自定义了 `GER` 的装甲模板，务必在通用模板中 `blocked_for = { GER }`。
2.  避免死循环： `replace_with` 链不应形成闭环（A->B->A）。
3.  匹配度阈值： 合理设置 `target_min_match`。若新旧模板差异巨大（如轻坦转中坦），该值应设低（0.3-0.5），配合 `upgrade_prio` 控制切换时机。
4.  XP 消耗控制： 若不想让 AI 频繁升级模板，可降低 `upgrade_prio` 或提高 `template_xp_reserve` (在 AI 策略中设置)。

### 四、与 AI 策略的配合
AI 模板需与 `common/ai_strategy/` 中的策略配合使用：
- `role_ratio`： 决定 AI 想要多少个该角色的师。若为 0，模板定义再好也不会生产。
- `template_prio`： 影响特定训练模板的倾向。
- `land_xp_spend_priority`： 影响 AI 花费 XP 升级模板的意愿。

```hoi4
# common/ai_strategy/*.txt 示例
ai_strategy = {
    type = role_ratio
    id = infantry
    value = 100 # 想要大量步兵
}

ai_strategy = {
    type = land_xp_spend_priority
    id = division_template
    value = 200 # 优先花费 XP 更新编制
}
```

---

*本指南严格遵循钢铁雄心 4 脚本语言规范，所有代码示例均已校验标点符号与格式。参考文档版本：2024-08*