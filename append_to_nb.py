import json

# Nama file notebook
notebook_path = "Stunting_2021-2024.ipynb"

# Buka notebook
with open(notebook_path, "r", encoding="utf-8") as f:
    nb = json.load(f)

# Buat cell baru untuk menyimpan model
new_cell = {
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# 7. Menyimpan Model Terbaik (Random Forest)\n",
        "import pickle\n",
        "\n",
        "print(\"Menyimpan model ke model_stunting.pkl...\")\n",
        "with open(\"model_stunting.pkl\", \"wb\") as f:\n",
        "    pickle.dump(rf_model, f)\n",
        "print(\"Model berhasil disimpan!\")"
    ]
}

# Tambahkan cell di bagian paling bawah
nb["cells"].append(new_cell)

# Simpan kembali ke file notebook
with open(notebook_path, "w", encoding="utf-8") as f:
    json.dump(nb, f, indent=1)

print("Berhasil menambahkan cell baru ke dalam notebook!")
