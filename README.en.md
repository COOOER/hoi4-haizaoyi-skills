<p align="right">
<a href="README.md">简体中文</a> | <strong>English</strong> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a>
</p>

# hoi4-haizaoyi-skills · Haizaoyi's HOI4 Modding Skill Collection

A *Hearts of Iron IV* modding skill pack for AI coding assistants that support the `SKILL.md` skill mechanism (Doubao, Claude Code, etc.), organized and maintained by **Haizaoyi (海藻怡)**.
The three skills are independent and can be used separately or installed together as a collection.

## Skills

| Skill folder | Purpose | Size |
|---|---|---|
| [`hoi4-haizaoyi-formulas/`](./hoi4-haizaoyi-formulas/) | Chinese quick-reference: Defines constants and formulas, Chinese meanings of Modifier / Effect / Trigger, equipment and battalion division codes, AI strategies, the faction system, On_Actions hooks, puppet autonomy levels, border-war templates, plus part field maps (`field-maps`) and build tutorials (`cookbook`) | 112 files / ~3.3 MB |
| [`hoi4-haizaoy-localisation/`](./hoi4-haizaoy-localisation/) | Vanilla Chinese localization key ↔ text lookup (focuses / events / national spirits / technologies / buildings / leaders / traits / factions / decisions), with a filename and directory-structure list for 453 vanilla `.gui` empty templates | 456 files / ~21 MB |
| [`hoi4-haizaoyi-doc/`](./hoi4-haizaoyi-doc/) | HOI4DOC official script syntax library (2774 entries of English original text + supported scopes / targets / copy-ready code examples), with a pure-Python-stdlib query script; check scopes before writing code to avoid Invalid Scope / Malformed token | 14 files / ~2.3 MB |

> Note: the `haizaoy` in the `hoi4-haizaoy-localisation` folder name is a historical spelling (missing one `i`); the `name` field inside the skill matches the folder. A future release may unify it to `hoi4-haizaoyi-localisation`.

## Installation

### Option 1: Clone the whole collection

```bash
git clone https://github.com/COOOER/hoi4-haizaoyi-skills.git
```

Copy (or symlink) the subfolders you need into the AI assistant's user-skills directory. Example for Doubao:

```bash
mkdir -p ~/.doubao/agent_mode/workspace/.user_skills
cp -r hoi4-haizaoyi-skills/hoi4-haizaoyi-formulas      ~/.doubao/agent_mode/workspace/.user_skills/
cp -r hoi4-haizaoyi-skills/hoi4-haizaoy-localisation  ~/.doubao/agent_mode/workspace/.user_skills/
cp -r hoi4-haizaoyi-skills/hoi4-haizaoyi-doc           ~/.doubao/agent_mode/workspace/.user_skills/
```

### Option 2: Install a single skill

```bash
git clone --depth 1 https://github.com/COOOER/hoi4-haizaoyi-skills.git /tmp/haizaoyi-skills
cp -r /tmp/haizaoyi-skills/hoi4-haizaoyi-doc ~/.doubao/agent_mode/workspace/.user_skills/
```

Start a new session after installation and the skills will be recognized. For detailed usage, query commands, and maintenance notes, see the `SKILL.md` in each folder.

## Directory structure

```text
hoi4-haizaoyi-skills/
├── README.md                      # This file (Chinese, default)
├── README.en.md                   # English README
├── README.ja.md                   # Japanese README
├── README.ko.md                   # Korean README
├── NOTICE.md                      # Third-party sources and copyright notice (read before use)
├── LICENSE                        # MIT License (scripts / code)
├── LICENSE-CC-BY-SA-4.0.txt       # CC BY-SA 4.0 legal text (original data / docs)
├── hoi4-haizaoyi-formulas/        # Chinese quick-reference skill
│   ├── SKILL.md
│   ├── scripts/
│   ├── references/
│   └── NOTICE.md
├── hoi4-haizaoy-localisation/     # Localization lookup skill
│   ├── SKILL.md
│   ├── scripts/
│   ├── references/
│   └── NOTICE.md
└── hoi4-haizaoyi-doc/             # HOI4DOC syntax-template skill
    ├── SKILL.md
    ├── scripts/
    ├── references/
    └── NOTICE.md
```

## License

- **Scripts and code** (Python under each skill's `scripts/`, etc.): [MIT License](./LICENSE)
- **Data, tutorials, and documentation originally compiled by Haizaoyi** (`SKILL.md`, quick-reference tables, templates, tutorials, etc.): [CC BY-SA 4.0](./LICENSE-CC-BY-SA-4.0.txt), attribution "海藻怡"; derivative works must be shared under the same terms.
- **Third-party source content** (data scraped from hoi4doc.dev, tutorials and transcribed tables from hagane.works / 钢之工坊, Paradox game-file excerpts, Zhihu and other authors' articles, etc.): **not licensed under this repository's license**; copyright belongs to the original right holders. See [NOTICE.md](./NOTICE.md).

## Disclaimer

*Hearts of Iron IV* and related names, logos, game text, scripts, and assets are copyrighted and trademarked by **Paradox Interactive**. This repository is a community-made modding reference and is **unofficial; it has no affiliation with, endorsement by, or association with Paradox Interactive**.

## Author & Feedback

Haizaoyi (海藻怡) · QQ: 1297517540 · GitHub: [@COOOER](https://github.com/COOOER)

Issues and PRs for additions, corrections, and version updates are welcome.
