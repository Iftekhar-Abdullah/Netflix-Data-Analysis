# 🎬 Netflix Data Analysis

Automated Netflix dataset cleaner and analyzer with visualization, logging, and a Jupyter notebook for exploratory data analysis.

---

## 📖 Overview

This project processes and analyzes a Netflix dataset to uncover trends in content type, country distribution, release frequency, and genres.

It features:
- **Automated cleaning** (missing data handling, date parsing, duplicates removal)
- **Extensive logging**
- **Matplotlib-based visualizations**
- **Structured output saving**
- **Jupyter notebook** for presentation-ready analysis

---

## 📁 Folder Structure
```
Netflix Data Analysis/
│
├── main.py # Main automation script
├── data/
│ ├── netflix1_raw.csv # Raw dataset
│ └── netflix1_cleaned.csv # Cleaned dataset
│
├── notebooks/
│ └── netflix_eda.ipynb # Jupyter notebook for EDA
│
├── outputs/
│ ├── charts/ # All saved matplotlib plots
│ ├── log/ # log.log with full execution trail
│ └── summary.txt # Text summary of insights
│
└── README.md
```

---

## 🧰 Requirements

Install dependencies with:
```bash
pip install pandas matplotlib
🚀 Usage
Run the main analysis:

python main.py
Or explore visually in the notebook:

jupyter notebook notebooks/netflix_eda.ipynb
📊 Visual Outputs
The script automatically generates charts such as:

Content type distribution

Content added per year

Top contributing countries

Most common ratings and genres

Yearly content growth

Top directors by volume

All plots are saved under /outputs/charts.

🧩 Logging
Every major step (data loading, cleaning, analysis) is recorded in:

outputs/log.log
Useful for debugging and tracking workflow.

🧠 Insights (Examples)
Movies dominate Netflix’s catalog.

“TV-MA” and “TV-14” ratings are most prevalent.

The number of releases has sharply increased since 2015.

The U.S. leads in content production, followed by India and the U.K.

Drama and International genres are the most frequent.

(Full text summary available in outputs/summary.txt.)

📓 Notebook
For interactive visualizations and markdown-based commentary, open:

notebooks/netflix_eda.ipynb
🧾 License
MIT License — free to use, modify, and share with attribution.

✨ Author
Developed by [Iftekhar Abdullah]
📧 Feel free to connect on GitHub