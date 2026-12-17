#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
hoi4doc_query.py —— HOI4DOC 官方脚本语法库单条查询工具（hoi4-haizaoyi-doc 技能配套）

作用：
    从 references/ 下 10 个条目库（共 2763 条）中按命令名提取完整条目，
    一次拿到「支持作用域 / 支持目标 / 英文说明 / 代码示例 / 相关条目」，
    避免 AI 自己 grep 时算错 -A 行数、被大文件截断或停在中文简表。

用法（在任意目录均可，路径按脚本自身位置解析）：
    python3 scripts/hoi4doc_query.py add_political_power            # 跨库精确查
    python3 scripts/hoi4doc_query.py has_idea --type triggers       # 限定触发器库
    python3 scripts/hoi4doc_query.py reloadoob --type console       # 控制台命令
    python3 scripts/hoi4doc_query.py num_units --type variables     # 动态变量
    python3 scripts/hoi4doc_query.py Ace --type objects             # 本地化对象
    python3 scripts/hoi4doc_query.py add_pol                         # 前缀/模糊匹配，多候选会列出
    python3 scripts/hoi4doc_query.py political --search             # 正文关键词搜索（不知道命令名时）
    python3 scripts/hoi4doc_query.py --list effects                  # 列出某库全部标题

类型别名（--type）：
    effects/effect          效果（553）
    triggers/trigger        触发器（596）
    modifiers/modifier      修正（760）
    console/commands        控制台命令（430）
    variables/variable      动态变量（384）
    objects/loc-objects     本地化对象（15）
    formatters/formatter    本地化格式化器（8）
    inputs/collections      集合输入（6）
    operators               集合操作符（5）
    concepts                脚本概念（6）
    docs/documentation      官方 11 篇长文档（按篇分块，块很大，建议直接 grep）

退出码：0=找到并输出；1=未找到；2=命中多个候选（需用更精确的词或 --type）
"""

import argparse
import re
import sys
from pathlib import Path

# 让 Windows / 管道场景下中文输出也不炸（Linux 默认为 utf-8，这行是双保险）
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# 脚本位于 <技能根>/scripts/ 下，根目录 = 上一级；参考库在 <根>/references/
ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "references"

# 类型别名 -> 数据文件名（顺序即跨库查询时的优先级，高频库在前）
TYPE_FILES = {
    "effects": "effects.md",
    "effect": "effects.md",
    "triggers": "triggers.md",
    "trigger": "triggers.md",
    "modifiers": "modifiers.md",
    "modifier": "modifiers.md",
    "console": "console-commands.md",
    "commands": "console-commands.md",
    "variables": "dynamic-variables.md",
    "variable": "dynamic-variables.md",
    "objects": "localisation-objects.md",
    "loc-objects": "localisation-objects.md",
    "formatters": "localisation-formatters.md",
    "formatter": "localisation-formatters.md",
    "inputs": "collection-inputs.md",
    "collections": "collection-inputs.md",
    "operators": "collection-operators.md",
    "concepts": "script-concepts.md",
    "docs": "documentation.md",
    "documentation": "documentation.md",
}

# 默认跨库查询时排除长文档（documentation.md 单块可达数千行，需要时用 --type docs）
DEFAULT_TYPES = [
    "effects", "triggers", "modifiers", "console", "variables",
    "objects", "formatters", "inputs", "operators", "concepts",
]

# 正文搜索时每个文件最多输出的命中块数，防止刷屏
SEARCH_LIMIT_PER_FILE = 5
# 长文档块输出行数上限（超出提示用 grep 看原文）
DOC_BLOCK_MAX_LINES = 120


def parse_blocks(path: Path):
    """把一个 md 按二级标题 `## ` 切成 (标题, 正文) 列表。

    条目文件统一格式：`## 命令名` 开头，到下一个 `## ` 之前都是该条目内容；
    `### 子标题`（如 Arguments）保留在块内，不切分。
    """
    if not path.exists():
        return []
    blocks = []
    title = None
    buf = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        if raw.startswith("## "):
            if title is not None:
                blocks.append((title, "\n".join(buf).strip()))
            title = raw[3:].strip()
            buf = []
        elif title is not None:
            buf.append(raw)
    if title is not None:
        blocks.append((title, "\n".join(buf).strip()))
    return blocks


def load_type(type_name: str):
    """按类型名加载 (文件名, 块列表)；类型名非法时返回 None。"""
    fname = TYPE_FILES.get(type_name.lower())
    if not fname:
        return None, []
    return fname, parse_blocks(REF / fname)


def norm_key(s: str) -> str:
    """归一化命令名：小写 + 把冒号/空白/下划线统一成单个下划线。

    集合输入在源文件标题里写作 `game all_states`（空格），
    而代码里写作 `game:all_states`（冒号），归一化后两种写法都能命中。
    """
    return re.sub(r"[\s:]+", "_", s.strip().lower())


def rank_match(title: str, query: str):
    """返回匹配等级：0=精确(忽略大小写/冒号空格归一) 1=前缀 2=包含 3=不匹配。"""
    t = title.strip()
    q = query.strip()
    if t.lower() == q.lower() or norm_key(t) == norm_key(q):
        return 0
    if t.lower().startswith(q.lower()) or norm_key(t).startswith(norm_key(q)):
        return 1
    if q.lower() in t.lower() or norm_key(q) in norm_key(t):
        return 2
    return 3


def print_block(fname: str, title: str, body: str, index: int = 1, total: int = 1):
    """输出一个完整条目块。"""
    if total > 1:
        print(f"\n{'=' * 70}\n[{index}/{total}] 来源：references/{fname}")
    else:
        print(f"\n{'=' * 70}\n来源：references/{fname}")
    print(f"## {title}")
    print("-" * 70)
    lines = body.splitlines()
    # documentation.md 长文档保护：超长块截断并提示
    if fname == "documentation.md" and len(lines) > DOC_BLOCK_MAX_LINES:
        print("\n".join(lines[:DOC_BLOCK_MAX_LINES]))
        print(f"\n...（该篇共 {len(lines)} 行，已截断；完整内容请直接 grep：")
        print(f"    grep -n -A200 \"^## {title}\" references/documentation.md）")
    else:
        print(body)
    print()


def cmd_list(type_name: str):
    """列出某类型库的全部标题。"""
    fname, blocks = load_type(type_name)
    if not fname:
        print(f"[错误] 未知类型：{type_name}")
        print("可选：" + "、".join(sorted(set(TYPE_FILES))))
        return 1
    print(f"# references/{fname} 共 {len(blocks)} 条")
    for i, (title, _) in enumerate(blocks, 1):
        print(f"{i:>4}. {title}")
    return 0


def cmd_query(query: str, type_name: str | None, search_body: bool):
    """主查询：标题匹配（默认）或正文搜索。"""
    # 确定要搜哪些文件
    if type_name:
        fname, blocks = load_type(type_name)
        if not fname:
            print(f"[错误] 未知类型：{type_name}")
            print("可选：" + "、".join(sorted(set(TYPE_FILES))))
            return 1
        targets = [(fname, blocks)]
    else:
        targets = []
        for t in DEFAULT_TYPES:
            fname, blocks = load_type(t)
            targets.append((fname, blocks))

    # —— 正文搜索模式：不知道命令名时，在条目正文里找关键词 ——
    if search_body:
        hits = []
        for fname, blocks in targets:
            n = 0
            for title, body in blocks:
                if query.lower() in (title + "\n" + body).lower():
                    hits.append((fname, title, body))
                    n += 1
                    if n >= SEARCH_LIMIT_PER_FILE:
                        break
        if not hits:
            print(f"[未找到] 正文里没有包含 “{query}” 的条目。")
            return 1
        print(f"# 正文搜索 “{query}” 命中 {len(hits)} 个条目（每库最多 {SEARCH_LIMIT_PER_FILE} 个）：")
        for i, (fname, title, body) in enumerate(hits, 1):
            # 正文搜索只给标题 + 前 12 行预览，避免刷屏；要看全文再用标题精确查
            preview = "\n".join(body.splitlines()[:12])
            print(f"\n[{i}] references/{fname} :: {title}")
            print(preview)
            if len(body.splitlines()) > 12:
                print("    …（用精确查询查看完整条目）")
        return 0

    # —— 标题匹配模式：收集所有候选并按等级排序 ——
    candidates = []  # (等级, 文件, 标题, 正文)
    for fname, blocks in targets:
        for title, body in blocks:
            level = rank_match(title, query)
            if level < 3:
                candidates.append((level, fname, title, body))

    if not candidates:
        print(f"[未找到] 没有标题匹配 “{query}” 的条目。")
        print("提示：① 检查拼写（HOI4 key 多为小写蛇形）；")
        print("      ② 加 --type 限定库，或用 --search 做正文搜索；")
        print("      ③ 用 --list effects 浏览全部标题。")
        return 1

    # 排序：匹配等级优先（精确>前缀>包含），同级按库优先级（effects/triggers/modifiers 等高频库在前），再按标题
    fname_priority = {TYPE_FILES[t]: i for i, t in enumerate(DEFAULT_TYPES)}
    candidates.sort(key=lambda c: (c[0], fname_priority.get(c[1], 99), c[2].lower()))

    exact = [c for c in candidates if c[0] == 0]
    # 唯一精确命中：直接输出完整条目
    if len(exact) == 1:
        _, fname, title, body = exact[0]
        print_block(fname, title, body)
        return 0

    # 多个精确命中（跨库同名）：全部输出
    if len(exact) > 1:
        for i, (_, fname, title, body) in enumerate(exact, 1):
            print_block(fname, title, body, i, len(exact))
        return 0

    # 没有精确命中：若前缀/包含候选只有 1 个，直接输出；否则列候选让 AI 收窄
    if len(candidates) == 1:
        _, fname, title, body = candidates[0]
        print_block(fname, title, body)
        return 0

    print(f"[多候选] “{query}” 匹配到 {len(candidates)} 个条目，请用更精确的名称或 --type 收窄：")
    for i, (level, fname, title, body) in enumerate(candidates[:30], 1):
        tag = {1: "前缀", 2: "包含"}[level]
        # 取正文第一行非空描述做预览
        desc = next((ln.strip() for ln in body.splitlines()
                     if ln.strip() and not ln.startswith(">")
                     and not ln.startswith("```") and not ln.startswith("#")), "")
        print(f"  {i:>2}. [{tag}] {title}  ({fname})  {desc[:70]}")
    if len(candidates) > 30:
        print(f"  …另有 {len(candidates) - 30} 个，请加 --type 限定。")
    return 2


def main():
    parser = argparse.ArgumentParser(
        description="HOI4DOC 官方语法库查询：按命令名提取完整代码模板（作用域/目标/示例）",
        add_help=True,
    )
    parser.add_argument("query", nargs="?", help="命令名/关键词，如 add_political_power")
    parser.add_argument("--type", "-t", dest="type_name", help="限定类型：effects/triggers/modifiers/console/variables/objects/formatters/inputs/operators/concepts/docs")
    parser.add_argument("--search", "-s", action="store_true", help="正文关键词搜索（默认只匹配标题）")
    parser.add_argument("--list", "-l", dest="list_type", metavar="TYPE", help="列出某类型库的全部标题后退出")
    args = parser.parse_args()

    if args.list_type:
        return cmd_list(args.list_type)
    if not args.query:
        parser.print_help()
        return 1
    return cmd_query(args.query, args.type_name, args.search)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        # 下游管道提前关闭（如 head/less 截断输出）时静默退出，避免打印 traceback
        try:
            sys.stdout.close()
        except Exception:
            pass
        sys.exit(0)
