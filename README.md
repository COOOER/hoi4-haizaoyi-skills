<p align="right">
<strong>简体中文</strong> | <a href="README.en.md">English</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a>
</p>

# hoi4-haizaoyi-skills · 海藻怡的 HOI4 模组开发技能合集

> 面向带 `SKILL.md` 技能机制的 AI 编程助手（豆包、Claude Code 等）的《钢铁雄心 4》（Hearts of Iron IV）模组开发技能包，由 **海藻怡** 整理维护。
> 三个技能各自独立，可单独使用，也可整体作为合集安装。

## 技能列表

| 技能目录 | 用途 | 规模 |
|---|---|---|
| [`hoi4-haizaoyi-formulas/`](./hoi4-haizaoyi-formulas/) | 中文速查：Defines 常量与公式、Modifier / Effect / Trigger 中文含义、装备与营级编制代码、AI 策略、阵营系统、On_Actions 钩子、傀儡自治等级、边境战争模板，以及部件字段映射 field-maps 与制作教程 cookbook | 112 文件 / 约 3.3 MB |
| [`hoi4-haizaoy-localisation/`](./hoi4-haizaoy-localisation/) | 原版中文本地化 key ↔ 文本互查（国策 / 事件 / 民族精神 / 科技 / 建筑 / 将领 / 特质 / 阵营 / 决议），附 453 个原版 `.gui` 空模板的文件名与目录结构清单 | 456 文件 / 约 21 MB |
| [`hoi4-haizaoyi-doc/`](./hoi4-haizaoyi-doc/) | HOI4DOC 官方脚本语法库（2774 条英文原文 + 支持作用域 / 目标 / 可抄代码示例），配纯 Python 标准库查询脚本，写代码前先查作用域，避免 Invalid Scope / Malformed token | 14 文件 / 约 2.3 MB |

> 说明：`hoi4-haizaoy-localisation` 目录名中的 `haizaoy` 为历史拼写（少一个 `i`），技能内 `name` 字段与目录保持一致；后续版本可能统一为 `hoi4-haizaoyi-localisation`。

## 安装方法

### 方式一：克隆整个合集

```bash
git clone https://github.com/COOOER/hoi4-haizaoyi-skills.git
```

把需要的子目录复制（或软链）到 AI 助手的用户技能目录。以豆包为例：

```bash
mkdir -p ~/.doubao/agent_mode/workspace/.user_skills
cp -r hoi4-haizaoyi-skills/hoi4-haizaoyi-formulas      ~/.doubao/agent_mode/workspace/.user_skills/
cp -r hoi4-haizaoyi-skills/hoi4-haizaoy-localisation  ~/.doubao/agent_mode/workspace/.user_skills/
cp -r hoi4-haizaoyi-skills/hoi4-haizaoyi-doc           ~/.doubao/agent_mode/workspace/.user_skills/
```

### 方式二：只安装单个技能

```bash
git clone --depth 1 https://github.com/COOOER/hoi4-haizaoyi-skills.git /tmp/haizaoyi-skills
cp -r /tmp/haizaoyi-skills/hoi4-haizaoyi-doc ~/.doubao/agent_mode/workspace/.user_skills/
```

安装后新开会话即可被识别。每个技能的详细用法、查询命令与维护说明见各自目录下的 `SKILL.md`。

## 目录结构

```text
hoi4-haizaoyi-skills/
├── README.md                      # 本文件（中文，默认）
├── README.en.md                   # English README
├── README.ja.md                   # 日本語 README
├── README.ko.md                   # 한국어 README
├── NOTICE.md                      # 第三方来源与版权声明（使用前请阅读）
├── LICENSE                        # MIT License（脚本 / 代码）
├── LICENSE-CC-BY-SA-4.0.txt       # CC BY-SA 4.0 法律文本（原创数据 / 文档）
├── hoi4-haizaoyi-formulas/        # 中文速查技能
│   ├── SKILL.md
│   ├── scripts/
│   ├── references/
│   └── NOTICE.md
├── hoi4-haizaoy-localisation/     # 本地化互查技能
│   ├── SKILL.md
│   ├── scripts/
│   ├── references/
│   └── NOTICE.md
└── hoi4-haizaoyi-doc/             # HOI4DOC 语法模板技能
    ├── SKILL.md
    ├── scripts/
    ├── references/
    └── NOTICE.md
```

## 许可说明

- **脚本与代码**（各技能 `scripts/` 下的 Python 等）：[MIT License](./LICENSE)
- **海藻怡原创整理的数据、教程与文档**（`SKILL.md`、速查表、模板、教程等）：[CC BY-SA 4.0](./LICENSE-CC-BY-SA-4.0.txt)，署名「海藻怡」，衍生作品须以相同方式共享
- **第三方来源内容**（hoi4doc.dev 抓取数据、hagane.works / 钢之工坊教程与抄录表、Paradox 游戏文件摘录、知乎及其他作者文章等）：**不随本仓库许可转授**，版权归原权利人所有，详见 [NOTICE.md](./NOTICE.md)

## 免责声明

《Hearts of Iron IV》（钢铁雄心 4）及相关名称、标志、游戏文本、脚本与素材的版权和商标均归 **Paradox Interactive** 所有。本仓库为玩家社区自制的模组开发参考资料，**属于非官方作品，与 Paradox Interactive 无隶属、背书或关联关系**。

## 作者与反馈

海藻怡（Haizaoyi） · QQ：1297517540 · GitHub：[@COOOER](https://github.com/COOOER)

欢迎提交 Issue / PR 补充条目、勘误与版本更新。
