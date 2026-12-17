# 第三方来源与版权声明（NOTICE）

本仓库由海藻怡整理发布。仓库内同时包含**原创内容**与**第三方来源内容**，二者许可不同，请分别遵守。

## 1. 原创内容（海藻怡）

- 三个技能的 `SKILL.md` 编排、工作流、速查整理、模板（如边境战争模板）、`scripts/` 下的查询 / 生成脚本；
- 许可：脚本代码采用 MIT License（见 [LICENSE](./LICENSE)）；原创数据与文档采用 CC BY-SA 4.0（见 [LICENSE-CC-BY-SA-4.0.txt](./LICENSE-CC-BY-SA-4.0.txt)），署名「海藻怡」，相同方式共享。

## 2. 第三方来源内容（版权归原权利人，不随本仓库许可转授）

### 2.1 `hoi4-haizaoyi-doc/references/`（HOI4DOC 数据）

- 来源：<https://hoi4doc.dev>，2026-10-21 抓取整理的静态快照，共 **2774 条**；
- 该站内容汇编自 HOI4 官方脚本文档与 Paradox Wiki（<https://hoi4.paradoxwikis.com/>，Paradox Wiki 内容通常以 CC BY-SA 许可发布），每个条目末尾保留原始 `Sources` 链接；
- 数据为静态快照，游戏大版本更新后可从 hoi4doc.dev 重新抓取覆盖。

### 2.2 `hoi4-haizaoyi-formulas/references/`

- `field-maps/`、`cookbook/`：整理自 **hagane.works（钢之工坊）** 技能包 / 教程（剥离在线平台连接层后并入）。其中提到的 `POST/API`、workbench 表单字段（如 `name_en` / `name_zh`）、`export/validate`、`hoi4-build-api` 等均为原在线工作台语境，手写 `.txt` 时应忽略，只取其中的 HOI4 脚本规则、字段含义、作用域、布局坐标与常见陷阱；版权归 hagane.works 原权利人所有；
- `effects-list.md`（553 条）、`triggers-list.md`（596 条）、`modifiers-list-vanilla.md`（760 条）：**钢之工坊（hagane.works）抄录 / 整理**的速查表；
- `modifiers-list-full.md`（截止 1.19.*）、`equipment-codes.md`、`division-unit-codes.md`、`border-war-template.md`、`code-reference.md`、`on_actions-reference.md`、`faction-system.md`、`puppet-autonomy-tutorial.md` 等：海藻怡在游戏版本资料基础上整理编写；
- `00_defines.md`、`00_graphics.md`、`01_career_profile.md`、`defines/`、`defines_index.md`：《Hearts of Iron IV》原版 `defines.lua` 等游戏文件的摘录 / 索引，游戏版权归 Paradox Interactive；
- `meta-effects-list.md`：来源 <https://zhuanlan.zhihu.com/p/43883819>（知乎专栏）；
- `array-iterate-template.md`：来源「黑白平行制作 - 灵钢协奏曲组」；
- 其余文件为海藻怡原创整理，其中引用的原版游戏常量、名称与文本版权归 Paradox Interactive。

### 2.3 `hoi4-haizaoy-localisation/references/`

- `localisation-metadata.json`（约 21 MB）：由《Hearts of Iron IV》原版 `localisation/simp_chinese/` 本地化 yml 文件解析生成的 key → 中文文本索引，**游戏本地化文本版权归 Paradox Interactive**；
- `gui_blank/`（453 个 0 字节 `.gui` 文件）：仅为原版 `interface/` 目录的文件名与子目录结构清单，**不含任何游戏文件内容**；
- `scripts/parse_localisation.py`：海藻怡原创解析脚本（MIT）。

## 3. 商标与游戏版权

《Hearts of Iron IV》、HOI4、钢铁雄心 4 及相关名称、标志、游戏内容的版权与商标均归 **Paradox Interactive** 所有。本仓库为非官方玩家社区资料，不代表 Paradox Interactive 立场，亦未获得其背书或授权。

## 4. 下架与联系

如任何内容的权利人认为本仓库侵犯了你的合法权益，请通过 QQ **1297517540** 联系海藻怡，并提供权属证明；核实后将第一时间删除相关内容。
