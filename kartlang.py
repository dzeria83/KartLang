#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KartLang v0.4.2 — ქართული პროგრამირების ენა
Author: Dimitri Dzeria
License: SPDX-License-Identifier: MIT
"""

import sys, io, tokenize
from pathlib import Path

KW = {
    "იმპორტი": "import",
    "როგორც": "as",
    "კლასი": "class",
    "შეიყვანე": "input",
    "თუ": "if",
    "სხვანაირად": "else",
    "სხვა შემთხვევაში": "elif",
    "სხვა": "elif",
    "როცა": "while",
    "სია": "list",
    "მართალია": "True",
    "მცდარია": "False",
    "და": "and",
    "ან": "or",
    "არა": "not",
    "შესვლა": "in",
    "დაიწყე": "def",
    "დააბრუნე": "return",
    "გავიმეოროთ": "for",
    "შეასრულე": "exec"
}

def transpile(src_text: str):
    src_lines = src_text.splitlines()
    out_lines = []
    for line in src_lines:
        for geo, eng in KW.items():
            line = line.replace(geo, eng)
        # სპეციალური დამუშავება დაბეჭდეზე
        if line.strip().startswith("დაბეჭდე"):
            arg = line.split("დაბეჭდე", 1)[1].strip()
            line = f"print({arg})"
        out_lines.append(line)
    return "\n".join(out_lines)

def main():
    if len(sys.argv) < 3 or sys.argv[1] != "run":
        print("გამოყენება:\n  kart run <ფაილი.krt>")
        sys.exit(1)

    src_file = Path(sys.argv[2])
    if not src_file.exists():
        print(f"[შეცდომა] ფაილი ვერ მოიძებნა: {src_file}")
        sys.exit(1)

    src_text = src_file.read_text(encoding='utf-8')
    py_code = transpile(src_text)
    tmp_path = src_file.with_suffix(".py")
    tmp_path.write_text(py_code, encoding='utf-8')

    print(f"[ok] transpiled -> {tmp_path.name}")
    print(f"[run] executing {tmp_path.name} ...\n")
    exec(py_code, globals())

if __name__ == "__main__":
    main()
