#!/bin/bash
echo "[⚙️] KartLang v0.4 Installer by Dimitri Dzeria"
sleep 1

if ! command -v python3 &> /dev/null; then
  echo "[📦] Python3 არ არის, ვაყენებთ..."
  pkg install python -y || apt install python3 -y || brew install python3
fi

mkdir -p $PREFIX/share/kartlang
cp kartlang.py $PREFIX/share/kartlang/kartlang.py
echo 'python3 $PREFIX/share/kartlang/kartlang.py "$@"' > $PREFIX/bin/kart
chmod +x $PREFIX/bin/kart

echo "[✅] KartLang წარმატებით დაყენდა!"
echo "მუშაობს ბრძანება: kart run <ფაილი.krt>"
