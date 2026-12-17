---
name: hoi4-haizaoyi-doc
description: HOI4 海藻怡官方脚本语法库（HOI4DOC，2774 条）：查效果 effect、触发器 trigger、修正 modifier、动态变量、控制台命令 console、本地化对象 [XXX.GetXxx]、本地化格式化器、集合输入(game:all_countries)/集合操作符的英文原文、支持作用域(Scope)/目标(Target)、参数写法和可直接抄的代码示例。写 HOI4 脚本代码前、报 Invalid Scope / Invalid effect / Malformed token、参数不知道怎么写、不确定命令能在哪个作用域用时使用。配套 scripts/hoi4doc_query.py 一键按命令名查询完整条目。
---

# HOI4 haizaoyi doc 官方脚本语法库（HOI4DOC 代码模板）

> 数据整理自 <https://hoi4doc.dev>（HOI4 官方脚本语法文档站），抓取整理时间 2026-10-21，共 **2774 个条目**，by 海藻怡。
> 本技能只放**英文原文 + 完整代码示例 + 作用域/目标 + 相关条目**（"怎么写、能在哪用"）；中文一句话速查在 `hoi4-haizaoyi-formulas` 技能，两者分工不同。

- **作者**：海藻怡
- **QQ**：1297517540

---

## 1. 强制工作流（写代码前必须走，不要凭记忆写）

**只要接下来要写/改任何 HOI4 脚本代码（effect、trigger、modifier、console、动态变量、本地化对象、集合），先查本库确认，再落代码：**

1. **先定位命令名**：知道英文 key（如 `add_political_power`、`has_idea`、`consumer_goods_factor`）→ 直接走第 2 步脚本查询；只知道中文含义 → 先在 `hoi4-haizaoyi-formulas` 的中文简表反查英文 key，再回本技能查详情。
2. **脚本查完整条目**（首选，一次拿到作用域/目标/示例，避免 grep 截断）：

```bash
# 跨库自动识别（精确命中直接输出；同名跨库会全部列出）
python3 scripts/hoi4doc_query.py add_political_power

# 限定库（命令名不确定在哪个库时，加 --type 更快更准）
python3 scripts/hoi4doc_query.py has_idea --type triggers
python3 scripts/hoi4doc_query.py consumer_goods_factor --type modifiers
python3 scripts/hoi4doc_query.py reloadoob --type console
python3 scripts/hoi4doc_query.py num_units --type variables
python3 scripts/hoi4doc_query.py Ace --type objects
python3 scripts/hoi4doc_query.py game:all_countries --type inputs

# 只记得一部分：前缀/包含模糊匹配，多候选会列出（退出码 2）
python3 scripts/hoi4doc_query.py add_pol

# 不知道命令名、只记得英文描述：正文搜索
python3 scripts/hoi4doc_query.py "political power" --search

# 浏览某库全部标题
python3 scripts/hoi4doc_query.py --list effects
```

3. **读条目里的三个关键字段再写**：
   - `> **支持作用域**`（Country / State / Character / Unit Leader / …）——**写错作用域会报 Invalid Scope，必须以这里为准**；
   - `> **支持目标**`（none / state / country / …）——决定能不能用 `PREV`/`FROM`/`every_state` 指向别的对象；
   - 代码块（```` ```pdx ````）——参数格式、`var:xxx` 写法、是否需要 `{}` 直接照抄。
4. **查不到或条目只有一句话**（如 `country_event`、`start_civil_war`、`start_border_war` 等事件类）：用 `grep -n -A200 "^## <命令名>" references/documentation.md` 看 11 篇官方长文档，或结合 `hoi4-haizaoyi-formulas` 的专题模板（如 `border-war-template.md`）。
5. **最终裁决仍是游戏内 `logs/error.log`**：本库是官方文档整理，实际版本（1.19/1.20.x）若有差异，以游戏报错和原版 `documentation/` 为准。

> 脚本路径按脚本自身位置解析，**在任意工作目录都能运行**；若提示找不到 python3，改用 `python`。

---

## 2. 文件索引（references/）

| 文件 | 内容 | 条目数 | 查询类型名 `--type` |
|---|---|---:|---|
| `effects.md` | 效果（英文原文 + 代码示例 + 作用域/目标 + 相关条目） | 553 | `effects` |
| `triggers.md` | 触发器（同上） | 596 | `triggers` |
| `modifiers.md` | 修正（含修正类型 Percentual/Additive、所属分类、数值示例、是否动态） | 760 | `modifiers` |
| `dynamic-variables.md` | 动态变量（`[xxx.GetXxx]` 取值、变量作用域） | 384 | `variables` |
| `console-commands.md` | 控制台命令（含别名 alias、参数 Arguments） | 430 | `console` |
| `localisation-objects.md` | 本地化对象 `[XXX.GetXxx]` 的全部取值属性（如 Ace 的 GetCallsign） | 15 | `objects` |
| `localisation-formatters.md` | 本地化格式化器（如 `idea_name`、`idea_desc`） | 8 | `formatters` |
| `collection-inputs.md` | 脚本集合输入（如 `game:all_countries`、`game:all_states`） | 6 | `inputs` |
| `collection-operators.md` | 脚本集合操作符（如 `controlled_states`） | 5 | `operators` |
| `script-concepts.md` | 脚本概念（Collections、数学表达式、本地化类型等） | 6 | `concepts` |
| `documentation.md` | 官方 11 篇完整长文档（按作用域系统罗列全部命令，块很大，建议 grep） | 11 篇 | `docs` |
| `README.md` | 原始抓取索引与检索示例 | — | — |

---

## 3. 条目格式说明（怎么读一条）

每个条目统一为：

```markdown
## add_political_power                          ← 命令名（脚本按 ## 标题定位）

> 路径: Effects
> **支持作用域**: Country                       ← 能在哪个 scope 用（Invalid Scope 先看这行）
> **支持目标**: none                            ← 能否指向别的对象

add political power to country                 ← 英文说明

```pdx                                        ← 可直接抄的代码模板
add_political_power = 100
add_political_power = var:my_var
```

Sources: Effects Documentation HOI4 Wiki (...)  ← 官方来源

**相关条目**: set_political_power（Effect）；...  ← 关联命令/变量/触发器/修正
```

- 控制台命令条目用 `### Arguments` 列参数（如 `<Target Country Tag>`）；
- 动态变量条目用 `> **作用域**` 标注变量所属对象（Country / State / Unit Leader 等）；
- 本地化对象条目用 `### Properties (N)` 列出全部 `GetXxx` 属性。

---

## 4. 手动 grep 用法（脚本不可用时）

```bash
# 单条完整条目（-A 行数按条目长度调整，一般 15~30 行够）
grep -n -A18 "^## add_political_power" references/effects.md
grep -n -A15 "^## has_idea" references/triggers.md
grep -n -A12 "^## consumer_goods_factor" references/modifiers.md

# 控制台命令（含别名、参数）
grep -n -A12 "^## reloadoob" references/console-commands.md

# 本地化对象的全部 GetXxx 属性
grep -n -A25 "^## Ace" references/localisation-objects.md

# 动态变量
grep -n -A12 "^## num_units" references/dynamic-variables.md

# 不确定在哪个文件：全目录跨文件 grep
grep -rn "border_war" references/

# 长文档（11 篇）按篇检索
grep -n -A200 "^## Effects Documentation" references/documentation.md
```

---

## 5. 常见使用场景速查

| 你要做的事 | 直接查 |
|---|---|
| 写一个 effect，不确定参数/作用域 | `query.py <effect名>`（默认跨库） |
| 写 limit/if 条件，不确定 trigger 写法 | `query.py <trigger名> --type triggers` |
| 写 modifier 块，确认 key 与取值方式 | `query.py <modifier名> --type modifiers` |
| 控制台调试/作弊指令/teleport | `query.py <命令名> --type console` |
| 写 `[Root.GetName]` 等动态文本，不知道对象有哪些属性 | `query.py <对象名，如 Ace/Country/State> --type objects` |
| 动态变量取值（如 `num_units`、`political_power`） | `query.py <变量名> --type variables` |
| 集合写法（`game:all_countries`、`controlled_states`） | `--type inputs` / `--type operators` |
| 报 Invalid Scope / Invalid effect 错误 | 先 `query.py <报错命令>` 看 `支持作用域/目标`，再对照 `documentation.md` |
| 只知道中文含义 | 先在 `hoi4-haizaoyi-formulas` 中文简表反查英文 key，再回本技能查模板 |

---

## 6. 维护说明（可修改性）

- 数据为 2026-10-21 抓取的静态快照；游戏大版本更新后，可从 <https://hoi4doc.dev> 重新抓取对应 md 覆盖 `references/`，文件名与 `## 标题` 格式保持不变即可，查询脚本无需改动。
- 新增条目文件时：放入 `references/`，并在 `scripts/hoi4doc_query.py` 的 `TYPE_FILES` 与 `DEFAULT_TYPES` 中登记类型别名。
- 脚本只依赖 Python 3 标准库（argparse / pathlib / re / sys），无需安装第三方包。
