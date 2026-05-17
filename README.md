# Global Terrorism Exploratory Data Analysis

## Overview

Exploratory Data Analysis of the **Global Terrorism Database (GTD)** — a comprehensive dataset covering terrorist incidents worldwide from **1970 to 2017**. This project uncovers patterns in attack frequency, geographic hotspots, weapon preferences, target types, casualty trends, and group activity through statistical analysis and 12 detailed visualizations.

## Dataset

**Source:** [START UMD / Kaggle](https://www.kaggle.com/datasets/START-UMD/gtd)

- **Records:** 181,691 terrorist incidents
- **Columns:** 21 selected from 135 original features
- **Coverage:** 1970–2017, 205 countries, 3,537 groups
- **Total killed:** 411,868
- **Total wounded:** 523,869

### How to Download

1. Get the dataset from Kaggle: [Global Terrorism Database](https://www.kaggle.com/datasets/START-UMD/gtd)
2. Place `globalterrorismdb_0718dist.csv` in the project root
3. Run `python main.py`

## Project Structure

```
├── main.py              # Full EDA pipeline
├── outputs/             # 12 visualization PNGs
├── .gitignore           # Excludes large data files
└── README.md
```

## Key Findings

| Insight | Detail |
|---|---|
| **Peak year** | 2014 — 16,903 attacks globally |
| **Most attacked country** | Iraq (24,636+ attacks) |
| **Most affected region** | Middle East & North Africa |
| **Most common attack type** | Bombing/Explosion (~48%) |
| **Most used weapon** | Explosives |
| **Most frequent target** | Private Citizens & Property |
| **Deadliest group** | Taliban (7,000+ attacks, excluding Unknown) |
| **Success rate** | Consistently 85–95% across decades |
| **Seasonality** | Relatively uniform across months |

## Visualizations

1. **Attacks Over Time** — Sharp rise post-2010, peak in 2014
2. **Top 15 Countries** — Iraq, Pakistan, Afghanistan, India lead
3. **Attacks by Region** — MENA dominates, followed by South Asia
4. **Attack Types** — Bombing/Explosion is the dominant method
5. **Weapon Types** — Explosives and firearms are most common
6. **Target Types** — Civilians and private property are primary targets
7. **Casualties Over Time** — Parallel rise with attack frequency
8. **Top 15 Groups** — Taliban, ISIL, Shining Path, FARC
9. **Success Rate Over Time** — High and stable across decades
10. **Monthly Distribution** — No strong seasonal pattern
11. **Correlation Heatmap** — Relationships between year, casualties, success
12. **Fatal vs Wounded by Region** — MENA and South Asia lead in both

## Tech Stack

`Python` `pandas` `numpy` `matplotlib` `seaborn`

## Run

```bash
python main.py
```

Outputs are saved to `outputs/` directory.
