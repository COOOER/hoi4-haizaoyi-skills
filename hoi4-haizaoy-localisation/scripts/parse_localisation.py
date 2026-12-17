#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
解析 HOI4 原版本地化 yml 文件，生成 localisation-metadata.json。

用法：
    把原版 simp_chinese 文件夹里所有 .yml 放到 references/localisation_raw/ 下，
    然后运行：python3 scripts/parse_localisation.py

输出：
    references/localisation-metadata.json
    结构：{ "key_name": {"text": "中文文本", "file": "来源文件名"} }
"""
import os
import re
import json
import glob

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(SKILL_DIR, "references", "localisation_raw")
OUTPUT = os.path.join(SKILL_DIR, "references", "localisation-metadata.json")


def parse_yml(filepath: str):
    """解析一个 yml 文件，返回 [(key, text), ...]"""
    results = []
    # 尝试 utf-8-sig 自动去BOM
    with open(filepath, "r", encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            # 跳过空行、注释、语言声明
            if not line or line.startswith("#") or line.endswith(":"):
                continue
            # 匹配 key:0 "value" 或 key: "value"
            m = re.match(r'^([A-Za-z0-9_\.\-\[\]]+)\s*:\d*\s*"(.*)"\s*$', line)
            if m:
                key = m.group(1).strip()
                text = m.group(2).strip()
                results.append((key, text))
    return results


def main():
    if not os.path.isdir(RAW_DIR):
        print(f"错误：找不到目录 {RAW_DIR}")
        return

    yml_files = []
    for root, dirs, files in os.walk(RAW_DIR):
        for fn in files:
            if fn.endswith(".yml") or fn.endswith(".yaml"):
                yml_files.append(os.path.join(root, fn))

    print(f"找到 {len(yml_files)} 个 yml 文件")

    metadata = {}
    for fp in yml_files:
        fname = os.path.basename(fp)
        pairs = parse_yml(fp)
        for key, text in pairs:
            metadata[key] = {
                "text": text,
                "file": fname,
            }

    with open(OUTPUT, "w", encoding="utf-8") as f:
        json.dump(metadata, f, ensure_ascii=False, indent=1)

    print(f"共解析 {len(metadata)} 条本地化键")
    print(f"输出 -> {OUTPUT}")

    # 按文件统计一下
    from collections import Counter
    file_counts = Counter(v["file"] for v in metadata.values())
    print(f"\nTop 10 文件（按key数量）：")
    for fn, cnt in file_counts.most_common(10):
        print(f"  {cnt:5d}  {fn}")


if __name__ == "__main__":
    main()
