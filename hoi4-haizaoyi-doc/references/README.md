# HOI4DOC 官方脚本语法库（含代码示例）

> 来源 https://hoi4doc.dev ，抓取整理时间 2026-10-21。
> 共 2774 个条目，本目录按类型拆分为 Markdown，便于 `grep` 检索。

## 与技能已有简表的关系

- 本目录文件 = **英文原文说明 + 完整代码示例 + 作用域/目标 + 相关条目**（用法细节）。
- 技能根目录的 `*-list.md` / `*-list-full.md` = 中文一句话速查（快速反查中文含义）。
- 二者互补：先看中文速查，再到本目录同名文件看代码示例与适用作用域。

## 文件索引

| 类型 | 文件 | 条目数 |
|---|---|---|
| 脚本概念 Script Concept | [`script-concepts.md`](./script-concepts.md) | 6 |
| 集合输入 Collection Input | [`collection-inputs.md`](./collection-inputs.md) | 6 |
| 集合操作符 Collection Operator | [`collection-operators.md`](./collection-operators.md) | 5 |
| 效果 Effect | [`effects.md`](./effects.md) | 553 |
| 触发器 Trigger | [`triggers.md`](./triggers.md) | 596 |
| 修正 Modifier | [`modifiers.md`](./modifiers.md) | 760 |
| 动态变量 Dynamic Variable | [`dynamic-variables.md`](./dynamic-variables.md) | 384 |
| 控制台命令 Console Command | [`console-commands.md`](./console-commands.md) | 430 |
| 本地化对象 Localization Object | [`localisation-objects.md`](./localisation-objects.md) | 15 |
| 本地化格式化器 Localization Formatter | [`localisation-formatters.md`](./localisation-formatters.md) | 8 |
| 官方完整文档 Documentation | [`documentation.md`](./documentation.md) | 11 篇 |

## 检索示例
```bash
grep -n "add_ace" references/hoi4doc/effects.md
grep -n "has_idea" references/hoi4doc/triggers.md
grep -n "consumer_goods" references/hoi4doc/modifiers.md
grep -rn "border_war" references/hoi4doc/   # 全目录跨文件检索
```