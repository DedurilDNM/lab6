"""Загрузка набора данных по варианту лабораторной работы №6.

Запуск из корня репозитория:
    python src/download_data.py --variant V9
"""
import argparse
from pathlib import Path

import openml

VARIANTS = {
    "V9": {"openml_id": 1489, "file": "phoneme.csv"},  # Phoneme (OpenML)
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--variant", default="V9")
    args = parser.parse_args()

    info = VARIANTS[args.variant]
    dataset = openml.datasets.get_dataset(info["openml_id"], download_data=True)
    df, *_ = dataset.get_data(dataset_format="dataframe")

    out = Path(__file__).resolve().parents[1] / "data" / info["file"]
    out.parent.mkdir(exist_ok=True)
    df.to_csv(out, index=False)
    print(f"Сохранено: {out} ({df.shape[0]} строк, {df.shape[1]} столбцов)")


if __name__ == "__main__":
    main()
