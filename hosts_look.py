#!/usr/bin/env python3
"""看 hosts 里有没有把同一个域名指到两个地址。只读。"""

from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from pathlib import Path


def parse(text: str) -> list[tuple[int, str, str]]:
    rows = []
    for number, raw in enumerate(text.splitlines(), start=1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) < 2:
            continue
        ip, names = parts[0], parts[1:]
        for name in names:
            rows.append((number, ip, name.lower()))
    return rows


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="检查 hosts 里重复的域名。不修改。")
    parser.add_argument("file", type=Path, nargs="?", default=Path(r"C:\Windows\System32\drivers\etc\hosts"))
    args = parser.parse_args(argv)
    path = args.file.expanduser().resolve()
    if not path.is_file():
        print(f"读不到：{path}", file=sys.stderr)
        return 2
    rows = parse(path.read_text(encoding="utf-8", errors="replace"))
    by_name: dict[str, list[tuple[int, str]]] = defaultdict(list)
    for number, ip, name in rows:
        by_name[name].append((number, ip))
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"{path}")
    print(f"{len(rows)} 条域名记录。")
    conflicts = []
    for name, items in by_name.items():
        ips = {ip for _, ip in items}
        if len(items) > 1:
            conflicts.append((name, items, len(ips) > 1))
    if not conflicts:
        print("没有重复域名。")
        return 0
    for name, items, different in conflicts:
        kind = "指向了不同地址" if different else "重复，但地址相同"
        print(f"\n{name}  {kind}")
        for number, ip in items:
            print(f"  第 {number} 行  {ip}")
    print("\n没有改 hosts。")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
