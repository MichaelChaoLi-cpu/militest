from __future__ import annotations

import csv
import random
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_PATH = PROJECT_ROOT / "data" / "raw" / "random_numbers.csv"
ROW_COUNT = 100
COLUMN_COUNT = 5
SEED = 20260623


def generate_random_csv(output_path: Path = OUTPUT_PATH) -> None:
    rng = random.Random(SEED)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    headers = [f"value_{index}" for index in range(1, COLUMN_COUNT + 1)]
    with output_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(headers)
        for _ in range(ROW_COUNT):
            writer.writerow([f"{rng.random():.8f}" for _ in range(COLUMN_COUNT)])


if __name__ == "__main__":
    generate_random_csv()
