---
name: hoi4-haizaoy-localisation
description: HOI4 海藻怡本地化速查：原版中文文本与本地化 key 互查（国策名/国策ID、事件标题与描述、民族精神名、科技名、建筑名、顾问/将领名、特质、阵营、决议），附原版 interface 的 .gui 文件名目录（453 个空模板，可按子目录查找）。当用户问某个国策/事件/民族精神/科技/建筑叫什么名字、查 localisation key 或中文反查 key、想改某个界面但不知道 .gui 文件名时使用。查询入口 references/localisation-metadata.json 与 references/gui_blank/。
---

# HOI4 haizaoy localisation

> 本技能专门用来**查原版游戏的本地化键**：输入一个 key（如 `GER_military_aid_to_finland`），查到它在游戏里显示的中文文本；反过来也可以输入中文反查 key。

- **作者**：海藻怡
- **QQ**：1297517540

**文件位置速览**：

| 路径 | 内容 |
|---|---|
| `references/localisation-metadata.json` | 原版本地化 key → 中文文本 + 所属文件（主查询入口） |
| `references/gui_blank/` | 原版 interface 全部 453 个 `.gui` 空模板（保持原版子目录结构） |
| `scripts/parse_localisation.py` | 从 `references/localisation_raw/` 重新生成 metadata 的解析脚本 |

---

## 查询方式

### 第一步：查 metadata.json

**文件位置**：`references/localisation-metadata.json`

结构：
```json
"GER_military_aid_to_finland": {
  "text": "对芬兰的军事援助",
  "file": "GER_l_simp_chinese.yml"
}
```

**精确查 key 对应的中文**：
```bash
grep -A2 '"GER_military_aid_to_finland"' references/localisation-metadata.json
```

**中文反查 key**：
```bash
grep -B1 "军事援助" references/localisation-metadata.json
```

**按类别批量看**：
```bash
# 德国国策相关
grep "GER_" references/localisation-metadata.json | head -30
# 事件相关
grep "_t\"" references/localisation-metadata.json | head -20
```

### 第二步：如果 metadata.json 还没生成

如果 `references/localisation-metadata.json` 不存在，说明还没跑解析脚本：
1. 把原版 `localisation/simp_chinese/` 下所有 `.yml` 放到 `references/localisation_raw/` 目录
2. 运行 `python3 scripts/parse_localisation.py`
3. 重新查 metadata.json

---

## 常见 key 命名规律（帮助你猜 key）

| 内容类型 | key 规律 | 例子 |
|----------|----------|------|
| 国策名 | `TAG_国策ID` | `GER_rearmament` |
| 国策描述 | `TAG_国策ID_desc` | `GER_rearmament_desc` |
| 事件标题 | `事件ID.t` | `GER_military_aid_to_finland.t` |
| 事件描述 | `事件ID.d` | `GER_military_aid_to_finland.d` |
| 事件选项 | `事件ID.a` / `.b` / `.c` | `GER_military_aid_to_finland.a` |
| 民族精神名 | `idea_XXX` 或 `XXX` | `GER_anschluss` |
| 民族精神描述 | `idea_XXX_desc` | `idea_GER_anschluss_desc` |
| 科技名 | `tech_科技名` | `tech_radio` |
| 建筑名 | `building_建筑名` | `building_arms_factory` |
| 将领特质 | `traits_特质名` | `traits_desert_fox` |
| 阵营名 | `faction_XXX` | `faction_axis_name` |
| 决议名 | `决议ID` | `GER_volkssturm` |

---

## 原版 GUI 文件目录（空模板）

**目录位置**：`references/gui_blank/`

这是从原版 `interface/` 目录提取的 **所有 .gui 文件名**（共 453 个），文件内容全部为空（0 字节）。用途：

- **查文件名**：想改某个界面，但不知道对应哪个 .gui 文件时，来这里 `ls` 一下找名字
- **覆盖模板**：要 override 原版界面时，直接从这里复制空文件到 mod 的 `interface/` 目录，再往里写代码
- **目录结构**：完全保持原版 interface 的子目录结构（如 `equipmentdesigner/tanks/`、`factions/`、`career_profile/` 等）

**常用命令**：
```bash
# 列出所有 GUI 文件名
find references/gui_blank/ -name "*.gui" | sort

# 按关键词搜（比如找政治相关的）
find references/gui_blank/ -name "*.gui" | grep -i polit

# 列出所有子目录
find references/gui_blank/ -type d | sort
```

**注意**：这里只有 `.gui` 文件，没有 `.gfx` 文件（图片注册文件）。要找 GFX 文件时，去原版游戏目录的 `interface/` 下看。

---

## 使用原则

1. **查原版本地化先 grep metadata.json**：用户问"XXX国策叫什么"或"XXX事件是什么"，先在 metadata.json 里找 key。
2. **中文反查也走 metadata.json**：用户说"我想做一个类似'闪电战'的国策"，先grep"闪电战"找到原版key，再参考写法。
3. **自己 mod 的本地化不在本技能范围**：这是查原版的，自己mod的yml文件直接读就行。
