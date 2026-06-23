import json

with open("Stunting_2021-2024.ipynb", "r", encoding="utf-8") as f:
    nb = json.load(f)

for idx, cell in enumerate(nb["cells"]):
    if cell["cell_type"] == "code":
        print(f"\n# CELL {idx}")
        print("".join(cell["source"]))
