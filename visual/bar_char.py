"""
* Name         : bar_char.py
* Author       : Jean Alvarez Robles
* Created      : 12/11/2025
* Module       : 16
* Topic        : Final Project
* Description  : Using the genre_stats.csv created from the genre_analysis.py to generate a visualization for that data.
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FOLDER = PROJECT_ROOT / "data"
OUTPUT_FOLDER = PROJECT_ROOT / "visual"

GENRE_STATS_CSV = DATA_FOLDER / "genre_stats.csv"
OUTPUT_PNG = OUTPUT_FOLDER / "genre_bar_chart.png"

def create_genre_bar_chart():
    OUTPUT_FOLDER.mkdir(exist_ok=True)

    df = pd.read_csv(GENRE_STATS_CSV)
    df = df.sort_values("movie_count", ascending=True)

    plt.figure(figsize=(12, 10))

    plt.barh(df["genres"], df["movie_count"], color="skyblue")

    plt.title("Number of Movies per Genre", fontsize=16)
    plt.xlabel("Movie Count", fontsize=14)
    plt.ylabel("Genre", fontsize=14)

    plt.grid(axis="x", linestyle="--", alpha=0.5)

    plt.tight_layout()

    plt.savefig(OUTPUT_PNG, dpi=300)
    plt.close()

    print(f"Saved horizontal bar chart to: {OUTPUT_PNG}")

if __name__ == "__main__":
    create_genre_bar_chart()
