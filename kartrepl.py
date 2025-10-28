#!/usr/bin/env python3
# ==========================================
# 💛 KartLang REPL – Interactive Georgian Terminal
# Author: Dimitri Dzeria
# Version: 0.2
# ==========================================

import re

# ქართული → Python შესაბამისობა
mapping = {
    "დაბეჭდე": "print",
    "თუ": "if",
    "სხვა": "else",
    "სანამ": "while",
    "შეასრულე": "def",
    "დააბრუნე": "return",
    "მართალია": "True",
    "მცდარია": "False"
}

def translate_line(line):
    for ka, en in mapping.items():
        line = re.sub(rf"\b{ka}\b", en, line)
    return line

def kart_repl():
    print("💛 KartLang ინტერპრეტერი v0.2")
    print("დაიწყე აკრეფა ქართულად — ან შეიყვანე 'გასვლა' გასვლისთვის.\n")

    buffer = ""
    while True:
        try:
            line = input("🟡 > " if not buffer else "🟢 ... ")
            if line.strip() in ("გასვლა", "exit", "quit"):
                print("👋 ნახვამდის, დიმიტრი.")
                break
            if not buffer and (line.startswith("თუ") or line.startswith("სანამ") or line.startswith("შეასრულე")):
                buffer = line + "\n"
                continue
            elif buffer:
                buffer += line + "\n"
                if line.strip() == "":
                    py_code = translate_line(buffer)
                    exec(py_code)
                    buffer = ""
                continue

            py_line = translate_line(line)
            exec(py_line)
        except Exception as e:
            print(f"🚨 შეცდომა: {str(e)}")

if __name__ == "__main__":
    kart_repl()
