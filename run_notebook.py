"""Menjalankan seluruh sel kode notebook.ipynb dari atas ke bawah.

ipykernel tidak tersedia di lingkungan ini, jadi sel diekstrak dan dieksekusi
dalam satu namespace bersama, keluaran teksnya ditulis kembali ke notebook
sebagai outputs. Berhenti dan gagal keras bila ada sel yang error.
"""

import io
import json
import os
from contextlib import redirect_stdout

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

with open("notebook.ipynb", encoding="utf-8") as f:
    nb = json.load(f)

namespace = {"__name__": "__main__"}
for i, cell in enumerate(nb["cells"]):
    if cell["cell_type"] != "code":
        continue
    src = "".join(cell["source"])
    buf = io.StringIO()
    with redirect_stdout(buf):
        exec(compile(src, f"cell {i}", "exec"), namespace)
    out = buf.getvalue()
    cell["execution_count"] = i
    cell["outputs"] = (
        [{"output_type": "stream", "name": "stdout", "text": out}] if out else []
    )
    print(f"sel {i} OK ({len(out)} karakter keluaran)")

with open("notebook.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)
print("notebook.ipynb selesai dieksekusi ujung ke ujung tanpa error.")
