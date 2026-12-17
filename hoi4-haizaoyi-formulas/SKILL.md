---
name: hoi4-haizaoyi-formulas
description: HOI4 海藻怡速查（中文速查）：游戏定义 Defines 默认值/常量/公式、本地化写法、修饰符 Modifier 与民族精神、效果命令 Effect（553条）、触发器 Trigger（596条）中文含义，装备/舰船/坦克/飞机装备代码、陆军编制营级单位、AI 策略 ai_strategy、阵营 faction/create_faction、On_Actions 钩子触发时机、傀儡国自治等级、边境战争 Border War 模板，以及部件字段映射 field-maps 与制作教程 cookbook。当用户提到修饰符/修正/动态修正、效果/执行/add_xxx/set_xxx/set_country_flag、触发器/条件/limit/has_xxx/check_variable、装备/武器/编制/师/营、ai_will_do、on_action/on_monthly、autonomy、start_border_war 等时使用，查原版常量与数值公式时也用本技能。
---

# HOI4 haizaoyi formulas

> 本技能聚焦以下内容：**查游戏定义（Defines）**、**查本地化（Localisation）写法**、**查修饰符（Modifier）key 与含义**、**查效果命令（Effect）**、**查触发器命令（Trigger）**、**查装备（Equipment）代码**、**查陆军编制单位（Division / Battalion）代码**、**查AI策略**、**查阵营系统**、**查On_Actions钩子**、**查傀儡国自治等级**。

- **作者**：海藻怡
- **QQ**：1297517540

---

## 快速导航（需求 → 先查哪个文件）

| 你要查什么 | 先去查 |
|---|---|
| 某个 modifier / 修正 / 民族精神键的中文含义 | `references/modifiers-list-full.md` |
| 某个 effect 效果命令的中文含义（553条） | `references/effects-list.md` |
| 某个 trigger 触发器命令的中文含义（596条） | `references/triggers-list.md` |
| 原版常量默认值、数值公式 | `references/defines_index.md` 或 `references/defines/` |
| 本地化（yml）写法、颜色、变量插值 | `references/localisation-reference.md` |
| 装备 / 舰船 / 坦克 / 飞机 的 key | `references/equipment-codes.md` |
| 编制 / 营级单位 key | `references/division-unit-codes.md` |
| AI 策略 / AI 编制模板 | `references/ai-strategy-ref.md` · `references/ai-division-template.md` |
| 阵营系统 | `references/faction-system.md` |
| On_Actions 钩子触发时机 | `references/on_actions-reference.md` |
| 傀儡国自治等级 | `references/puppet-autonomy-tutorial.md` |
| 边境战争模板 | `references/border-war-template.md` |
| 某类部件由哪些字段组成 / 制作教程 | `references/field-maps/` · `references/cookbook/` |

---

## 1. 游戏定义（Defines）索引

需要确认某个游戏数值的默认值、公式上限或模块分类时，按下面顺序查。

**文件位置**：

| 文件 | 用途 |
|------|------|
| `references/defines/` | 按模块分类整理的定义（**优先查这里**，按主题 grep 最快） |
| `references/defines_index.md` | 自动索引：常量名 + 默认值 + 中文注释（不知道在哪个分类时全量 grep） |
| `references/00_defines.md` | 原版主定义 `defines.lua` 全量原文 |
| `references/00_graphics.md` | 图形 / 地图 / UI 相关定义 |
| `references/01_career_profile.md` | 生涯勋章相关定义 |

**`references/defines/` 下的分类**：

- `00.md` — 顶层总览
- `基础游戏规则（时间、速度、存档）.md`
- `国家属性（人力、稳定度、战争支持）.md`
- `市场-科技-政治-建筑.md`
- `国策-情报操作.md`
- `情报与侦查.md`
- `生产与装备.md`
- `部署-军事.md`
- `海军.md`
- `空军.md`
- `突袭.md`
- `铁路炮-贸易.md`
- `顾问-补给系统.md`

**使用方式**：

```bash
# 1) 按主题猜分类，优先 grep 分类文件
grep -n "OUT_OF_SUPPLY" "references/defines/部署-军事.md"
grep -n "CONSUMER_GOODS" "references/defines/生产与装备.md"

# 2) 不知道在哪个分类，直接 grep 全量索引
grep -n "POLITICAL_POWER" references/defines_index.md

# 3) 索引也找不到，再回原版全量 defines.lua
grep -n "OUT_OF_SUPPLY" references/00_defines.md
```

**核心公式速查**（高频数值，先看这里）：

- **消费品比例**：`基础比例 × (1+Factor1) × (1+Factor2) × …`（乘法叠加，不是加法）
  - 民用经济 30% / 早期动员 25% / 部分动员 20% / 战争经济 15% / 总动员 10%
- **超宽惩罚**：超出战斗宽度 1% → -1% 组织度伤害，上限 -33%
- **叠堆惩罚**：超过 5 师 + 每侧翼 3 师上限后，每多 1 师 -2%
- **制空权**：每 100% 制空权最多 -35% 战斗修正
- **政治力**：每日 2 × 难度修正 × (1 + 所有政治力获取修正)

---

## 2. 本地化（Localisation）索引

写本地化 key、脚本本地化、颜色/变量/图标文本时查这里。

**文件位置**：`references/localisation-reference.md`

**覆盖内容**：

- 本地化文件编码、命名空间（`l_english:` 等）
- 颜色代码（`§R` / `§G` / `§Y` / `$xxx$` 等）
- 变量插入格式 `[Root.GetName]`、`[From.GetX]` 作用域写法
- 脚本化本地化 `defined_text` / `trigger` 块
- `$嵌套变量$`、`£` 图标、`@国旗` 写法
- 常见坑（分号、引号、UTF-8 BOM）

**使用方式**：

```bash
grep -n "defined_text" references/localisation-reference.md
grep -n "§" references/localisation-reference.md
grep -n "Root.GetName" references/localisation-reference.md
```

---

## 3. 修饰符 / 修正 / 民族精神 / 动态修正速查（自动引用）

**触发场景**（出现以下任一关键词时，必须先查本节文件再写代码）：

- 中文：修饰符、修正、加成、惩罚、民族精神、国家精神、动态修正、决议奖励、国策奖励、焦点奖励、国家成立奖励、占领法案奖励、顾问加成、地形修正、季节修正
- 英文：modifier、modifiers、national spirit、dynamic modifier、idea、trait、on_add / on_removed / modifier = { … }

**主查文件**：`references/modifiers-list-full.md`

- 截止 1.19.* 版本，by 海藻怡
- 全部修饰符 key 与中文含义一一对照，按效果分为：政治与意识形态 / 战争目标与外交 / 国家属性 / 经济与工厂 / 生产与装备 / 陆军 / 海军 / 空军 / 补给 / 情报 / 地形 / 季节 / 地形与天气 / …… 等大类
- 写在 `modifier = { ... }` 块里的 key（例如 `consumer_goods_factor`、`army_org_factor`）一律以本文件为准

**使用方式**：

```bash
# 按英文 key 精确查含义
grep -n "consumer_goods_factor" references/modifiers-list-full.md
grep -n "army_org" references/modifiers-list-full.md

# 按中文反查 key
grep -n "政治点数" references/modifiers-list-full.md
grep -n "组织度" references/modifiers-list-full.md
grep -n "补给" references/modifiers-list-full.md

# 只看某一大类
grep -n "陆军" references/modifiers-list-full.md
```

**备用文件**：

- `references/modifiers-list.md` — 原版 `MODIFIER_XXX` 形式的本地化键参考（做本地化 key 时查）
- `references/modifiers-list-vanilla.md` — 钢之工坊全量 760 条 modifier 速查（按作用域分组：国家226/陆军170/海军117/空军53/将领50/地区40/情报35/其他88），格式为 `命令 = 说明`，按中文说明反查 key 最快

**常见拼写坑**（写之前先 grep 确认）：

- `defence`（不是 defense）
- `organisation`（不是 organization）
- `dig_in_speed_factor`（不是 entrenchment_speed）
- `experience_gain_army_factor` / `army_experience_gain` 注意区分获取系数与获取上限

---

## 4. 效果命令（Effect）速查（自动引用）

**触发场景**（出现以下任一关键词时，必须先查本节文件再写代码）：

- 中文：效果、执行、操作、给、加、设置、触发、执行、发装备、加政治点数、加战争支持度、给科技、给编制、建建筑、打flag、设置变量
- 英文：effect / effects / `add_` / `set_` / `give_` / `create_` / `remove_` / `clear_` / `country_event` / `add_political_power` / `set_country_flag` / `add_ideas` / `add_to_variable` / `set_variable` / `add_building_construction`

**文件位置**：`references/effects-list.md`（553条，钢之工坊抄录，按作用域分组）

**覆盖分组**：

- 国家作用域（307条）
- 任意作用域（104条）
- 地区作用域（58条）
- 人物作用域（40条）
- 军工生产（24条）
- 其他（20条）

**使用方式**：

```bash
# 按英文命令名查说明
grep -n "add_political_power" references/effects-list.md
grep -n "set_country_flag" references/effects-list.md

# 按中文说明反查命令
grep -n "政治点数" references/effects-list.md
grep -n "打旗" references/effects-list.md
grep -n "发装备" references/effects-list.md
```

---

## 5. 触发器命令（Trigger）速查（自动引用）

**触发场景**（出现以下任一关键词时，必须先查本节文件再写代码）：

- 中文：触发器、判断、条件、if、limit、是否、检查、有没有、满足、判定、has_、check_、is_
- 英文：trigger / triggers / `limit = {` / `if = {` / `else_if = {` / `has_idea` / `has_tech` / `has_country_flag` / `check_variable` / `is_at_war` / `has_war` / `is_in_faction`

**文件位置**：`references/triggers-list.md`（596条，钢之工坊抄录，按作用域分组）

**覆盖分组**：

- 国家作用域（325条）
- 任意作用域（94条）
- 地区作用域（63条）
- 人物作用域（58条）
- 战斗作用域（30条）
- 其他（28条）

**使用方式**：

```bash
# 按英文触发器名查说明
grep -n "has_idea" references/triggers-list.md
grep -n "check_variable" references/triggers-list.md

# 按中文说明反查触发器
grep -n "民族精神" references/triggers-list.md
grep -n "科技" references/triggers-list.md
grep -n "战争" references/triggers-list.md
```

---

## 6. 装备代码速查（自动引用）

**触发场景**（出现以下任一关键词时，必须先查本节文件再写代码）：

- 中文：装备、武器、枪械、坦克、飞机、舰船、船体、火炮、车辆、支援装备、装备槽位、`equipment = xxx`、`ownership = { xxx = ... }`、生产链
- 英文：equipment / weapon / tank / plane / ship / hull / gun / convoy / `EQUIPMENT_XXX`

**文件位置**：`references/equipment-codes.md`（73KB / 约 1200 行，by 海藻怡整理）

**覆盖分类**（按文件内 `#` 章节）：

- 海军装备类（潜艇 / 轻巡 / 重巡 / 驱逐 / 航母 / 战列 / 运输船 / 超重型战列 / 主力舰类别）
- 陆军装备类（基础陆军装备、装甲车、卡车、机械化、支援装备、火炮、反坦克、防空、火箭、坦克各型、自行火炮等）
- 空军装备类（战斗机 / 轰炸机 / 运输机 / 舰载机各型）
- 其他（装备类别常量 `EQUIPMENT_XXX`）

**使用方式**：

```bash
# 按英文 key 查中文
grep -n "motorized_equipment" references/equipment-codes.md
grep -n "tank" references/equipment-codes.md

# 按中文反查 key
grep -n "卡车" references/equipment-codes.md
grep -n "战斗机" references/equipment-codes.md
grep -n "潜艇" references/equipment-codes.md
```

---

## 7. 陆军编制 / 单位（营级）速查（自动引用）

**触发场景**（出现以下任一关键词时，必须先查本节文件再写代码）：

- 中文：编制、师、旅、营、单位、部队构成、步兵师、装甲师、山地师、陆战队、伞兵、骑兵、民兵、辅助营、支援连、`division = { ... }`、`brigade = xxx`、`regiment = xxx`
- 英文：division / battalion / brigade / regiment / unit template / infantry / cavalry / tank / artillery / support company

**文件位置**：`references/division-unit-codes.md`（约 145 行，截止 1.19.*，by 海藻怡整理）

**覆盖分类**（按文件内 `###` 章节）：

- 步兵师（infantry / militia / irregular_infantry / 炮兵营 / 反坦克营 / 防空营 / 火箭炮营）
- 机动步兵师（cavalry / camelry / bicycle_battalion）
- 特殊师（paratrooper / marine / ranger / marine_commando / mountaineers / penal_battalion / blackshirt_assault / mountaineers_ski）
- 特殊坦克师（amphibious_armor / amphibious_mechanized / amphibious_light_armor 等）

**相关路径提示**（文件内已注明）：

- AI 模板：`Hearts of Iron IV\common\ai_templates`
- 国家开局模板：`Hearts of Iron IV\history\units`

**使用方式**：

```bash
grep -n "mountaineers" references/division-unit-codes.md
grep -n "marines\|marine" references/division-unit-codes.md
grep -n "坦克" references/division-unit-codes.md
grep -n "炮兵" references/division-unit-codes.md
```

---

## 8. AI策略 / AI行为 速查

**触发场景**：AI策略、ai_will_do、ai_strategy、AI行为控制、AI编制模板、AIarea、AI选国策倾向

**文件位置**：

| 文件 | 用途 |
|------|------|
| `references/ai-strategy.md` | 逆向AI策略专项教程（reversed=yes详细原理） |
| `references/ai-strategy-ref.md` | AI策略大全（2061行：107种策略完整分类+使用模板+反向策略+参数说明） |
| `references/ai-division-template.md` | AI编制模板参考（527行：AI Division Template 相关语法与参数） |

**使用方式**：
```bash
grep -n "ai_will_do" references/ai-strategy-ref.md
grep -n "factor" references/ai-strategy-ref.md
```

---

## 9. 阵营系统 速查

**触发场景**：阵营、faction、create_faction、加入阵营、阵营宣言、阵营目标、成员升级

**文件位置**：

| 文件 | 用途 |
|------|------|
| `references/faction-template.md` | 阵营模板参考（289行：阵营/成员升级/AI FI 相关语法） |
| `references/faction-system.md` | 阵营系统完整文档（389行：阵营模板/宣言/规则/成员升级） |
| `references/faction-goals-manifests-template.md` | 阵营目标与宣言模板（改就能用，含本地化、ratio_progress、生命周期钩子） |
| `references/faction-goal-filters.md` | 阵营目标筛选图标 group 字段可用值全表 |

**使用方式**：
```bash
grep -n "create_faction" references/faction-system.md
grep -n "add_to_faction" references/faction-system.md
```

---

## 10. On_Actions 钩子 速查

**触发场景**：钩子、on_action、on_monthly、on_daily、on_weekly、on_declare_war、on_capitulation、on_join_faction、on_startup、on_war、on_peace、on_state_control_changed、on_puppet、on_annex、触发时机

**文件位置**：`references/on_actions-reference.md`

**覆盖内容**：所有原版钩子名 = 触发时机 = ROOT/FROM 作用域 = 怎么用

**核心要点**：
- `on_monthly_TAG` 是合法写法（TAG 替换为国家代码），自动只给这个国家跑
- 通用钩子 `on_monthly` / `on_daily` / `on_weekly` 是所有国家都跑，要限定某国必须在 effect 里写 `if = { limit = { tag = XXX } ... }`
- `on_join_faction` 不响应 `add_to_faction` 效果，脚本加人要用 `on_offer_join_faction`
- 钩子会自动合并：`common/on_actions/` 下所有同名钩子叠加执行

**使用方式**：
```bash
grep -n "on_monthly" references/on_actions-reference.md
grep -n "战争\|宣战\|投降" references/on_actions-reference.md
```

---

## 11. 傀儡国 / 自治等级 速查

**触发场景**：傀儡国、自治等级、puppet、autonomy、傀儡、附庸、自治度

**文件位置**：`references/puppet-autonomy-tutorial.md`（127行）

**覆盖内容**：傀儡国/自治等级完整教程

---

## 12. 边境战争（Border War）模板 速查

**触发场景**：边境战争、border war、start_border_war、cancel_border_war、边境冲突、局部战争、attacker、defender、on_win、on_lose、on_cancel、调停边境战争

**文件位置**：`references/border-war-template.md`（完整模板：决议类别 + 发起决议 + 调停决议 + 6个事件 + 配套本地化，改 TAG / 州ID 就能用）

**覆盖内容**：
- `start_border_war` 完整参数（combat_width / minimum_duration_in_days / change_state_after_war / dig_in_factor / terrain_factor / leader_score）
- `attacker` / `defender` 双方配置（state / num_provinces / modifier / on_win / on_lose / on_cancel）
- `cancel_border_war` 调停写法（必须指定 attacker = 州ID、defender = 州ID）
- `highlight_states` 高亮目标州
- 6个事件模板：我方胜利/失败/被调停、敌方胜利/失败/被调停
- 配套本地化（含 [STATE.XXX.GetName]、[TAG.GetName] 动态国名/州名写法）

**使用方式**：
```bash
grep -n "start_border_war" references/border-war-template.md
grep -n "cancel_border_war" references/border-war-template.md
grep -n "on_win" references/border-war-template.md
```

---

## 13. 其他辅助文件

- `references/state-ids.md` — 省份 ID 对照
- `references/state-types.md` — 省份类型说明
- `references/modding-patterns.md` — 代码模板（军官团/BOP/占领法案/通用避坑）
- `references/code-reference.md` — 代码速查（762行：作用域/逻辑控制/事件/决议/效果/触发器，含 scope 和 target 说明、常见坑）
- `references/event-targets.md` — 事件目标教程（save_event_target / event_target）
- `references/meta-effects-list.md` — 元效果/自定义修正/数组/界面列表速查
- `references/collections-tutorial.md` — Collections 编写教程
- `references/vanilla-collections-cheatsheet.md` — 原版 Collections 速查表（72个脚本集合+5个内置集合）
- `references/grand-doctrine-tutorial.md` — 主学说教程（194行）
- `references/subdoctrine-tutorial.md` — 子学说教程（189行）
- `references/dynamic-modifier-tooltips.md` — 动态修正效果自动显示方案
- `references/variables-basic-tutorial.md` — 变量基础教程
- `references/variable-tooltips.md` — 变量提示工具
- `references/mtth-variables.md` — MTTH 与变量结合应用
- `references/log-calculation.md` — 代码数值对数计算
- `references/custom-log-base.md` — 任意底对数计算
- `references/scopes-variables.md` — 作用域与变量（ROOT/FROM/PREV/THIS）
- `references/arrays-loops.md` — 数组与循环（every_/any_/循环遍历）
- `references/array-iterate-template.md` — 数组遍历打印模板（调试数组用）
- `scripts/gen_defines_index.py` — 重新生成 `defines_index.md` 的脚本（索引过期时运行）

---

## 14. 部件字段映射与制作教程（新增）

> 来源：从 hagane.works 技能包剥离在线平台连接层后并入。**其中提到的 `POST/API`、`workbench 表单字段`（如 `name_en`/`name_zh`）、`export/validate`、`hoi4-build-api` 均为原在线工作台语境，手写 `.txt` 时一律忽略；只取其中的 HOI4 脚本规则、字段含义、作用域、布局坐标与常见陷阱。** 最终裁决仍是游戏内 `logs/error.log`。

### 14.1 部件字段映射（`references/field-maps/`）

某类部件（国策/事件/决议/角色…）该有哪些字段、每个字段填什么 token、哪些是原始脚本块——和第 3~5 节的命令速查互补：命令速查查"一个命令怎么写"，这里查"一个部件由哪些字段组成"。下表路径均相对 `references/`。

| 想做什么 | 查这个文件 |
|---|---|
| 国策树/国策节点（prerequisites、互斥、completion_reward、x/y 布局） | `field-maps/focus.md` |
| 事件/事件选项/超事件 | `field-maps/events.md` · `super-events.md` |
| 决议/决议分类 | `field-maps/decisions.md` |
| 民族精神/想法 | `field-maps/ideas.md` |
| 角色/领袖/将领/顾问 | `field-maps/characters.md` · `custom-traits.md` |
| 国家/意识形态/开局书签 | `field-maps/countries.md` · `ideologies.md` · `bookmarks.md` |
| 开局历史档（政治、阵营、OOB） | `field-maps/history-files.md` |
| 动态修正/意见修正/自定义修正定义 | `field-maps/dynamic-modifiers.md` · `opinion-modifiers.md` · `modifier-definitions.md` |
| 脚本块/脚本本地化 | `field-maps/scripted-snippets.md` · `scripted-localisations.md` |
| 科技/装备/子单位/师模板/部署/OOB | `field-maps/technologies.md` · `equipment.md` · `sub-units.md` · `division-templates.md` · `division-deployments.md` · `oob-units.md` |
| 军工组织/学说/情报机构/特殊项目 | `field-maps/mios.md` · `doctrines.md` · `intelligence-agencies.md` · `special-projects.md` |
| 州/自治等级/战争目标/UI 面板 | `field-maps/states.md` · `autonomy-states.md` · `wargoals.md` · `ui-panels.md` |
| Defines / BOP / 音乐 / 和谈（无专属工作台的原始域） | `field-maps/defines.md` · `balance-of-power.md` · `music.md` · `peace-conference.md` |
| 通用 token 词汇表（效果/触发/修正/作用域） | `field-maps/tokens.md` |
| 哪些字段填的是原始 HOI4 脚本（export 会包一层 `{}`） | `field-maps/_raw-script-fields.md` |
| 非 1936 开局 / 大改 / replace_path 同名覆盖 | `field-maps/_timeline-and-replace-path.md` |
| 在已有 mod 上做增量修改 | `field-maps/_editing-existing-mods.md` |
| 校验思路（交叉引用/lint/error.log） | `field-maps/_validation-tools.md` |

### 14.2 制作教程卡（`references/cookbook/`）

"我想做一个 X，该怎么串起来、有哪些坑"——按部件查对应的 cookbook。

| 想做什么 | 查这个文件 |
|---|---|
| 国策树：前置/互斥/completion_reward/布局/连续国策 | `cookbook/build-focus.md` |
| 事件与超事件 | `cookbook/build-events.md` |
| 决议与民族精神 | `cookbook/build-decisions-ideas.md` |
| 角色/领袖继承/将领顾问二合一 | `cookbook/build-characters.md` |
| 国家/书签/开局历史/州 | `cookbook/build-scenario.md` |
| 科技/装备/师模板/开局军队/MIO | `cookbook/build-military.md` |
| 脚本块/动态修正/原始模板域 | `cookbook/build-scripting.md` |
| 本地化模型与多语言 | `cookbook/build-localisation.md` |
| **跨实体串联**：国策→事件、flag/变量传递、on_action、领袖继承、cosmetic tag、THIS/ROOT/FROM/PREV | `cookbook/cross-entity-wiring.md` |
| 出 bug 先查根因的排查纪律 | `cookbook/debugging-method.md` |
| 子 mod「叠加而非覆盖」架构 | `cookbook/submod-architecture.md` |
| 从零做一个 mod 的设计流程（设计 bible→分阶段→验证） | `cookbook/mod-design-workflow.md` |
| **模板**：作者填的构思清单（12 节） | `cookbook/CONCEPT_TEMPLATE.md` |
| **模板**：面向作者的设计文档骨架 | `cookbook/DESIGN_DOC_TEMPLATE.md` |

**使用方式**：

```bash
# 做国策前先看字段映射 + 教程卡
grep -n "prerequisites\|mutually_exclusive" references/field-maps/focus.md
grep -n "completion_reward" references/cookbook/build-focus.md
# 跨实体串联先看作用域表
grep -n "THIS\|ROOT\|FROM\|PREV" references/cookbook/cross-entity-wiring.md
```

---

## 使用原则

1. **写 modifier 块先查 modifiers-list-full.md**：出现修饰符 / 修正 / 民族精神 / 动态修正 / 决议或国策奖励等需求时，必须先 grep 确认 key 存在、含义正确，不要凭记忆写。
2. **写 effect 先查 effects-list.md**：出现效果 / 执行 / add_xxx / set_xxx / give_xxx 等需求时，先 grep 确认命令名、作用域和参数。
3. **写 trigger / limit / if 条件先查 triggers-list.md**：出现触发器 / 判断 / has_xxx / check_variable / is_xxx 等需求时，先 grep 确认触发器名、作用域和参数。
4. **写装备 / 生产 / 所有权先查 equipment-codes.md**：出现装备、武器、舰船、坦克、飞机、装备槽位等需求时，先 grep 确认 key。
5. **写编制 / 师 / 营先查 division-unit-codes.md**：出现编制、师、旅、营、单位、部队构成等需求时，先 grep 确认 key。
6. **数值问题先查 defines**：不要凭记忆写默认值，先 grep `defines_index.md` 或分类文件。
7. **文本问题先查 localisation-reference**：本地化语法、颜色、作用域一律以该文件为准。
8. **拼写按英式**：`defence` / `behaviour` / `organisation`，不要写成美式。
9. 本技能已合并原 hoi4-game-formulas 全部内容，覆盖：游戏定义、本地化、修饰符、效果、触发器、装备、编制、AI策略、阵营系统、On_Actions钩子、傀儡国自治等级等全量参考。
10. **做某类部件（国策/事件/决议/角色/军队…）前，先查 `references/field-maps/<部件>.md` 确认字段组成，再读 `references/cookbook/build-<部件>.md` 学做法与常见坑**；跨实体串联（国策触发事件、flag 传递、领袖继承）查 `cookbook/cross-entity-wiring.md`。这两个目录是 hagane.works 教程剥离平台连接层后并入的，其中 API/工作台语境忽略即可。
