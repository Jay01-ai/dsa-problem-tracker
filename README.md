# 📊 DSA Problem Tracker Dashboard

A personal analytics dashboard for competitive coding practice. Tracks problems by **category**, **difficulty**, and **time taken** — then visualises weekly trends to identify weak areas.

## 📌 Project Overview

Consistency is key in DSA prep. This tool logs 6 months of LeetCode & GeeksForGeeks practice and generates a 4-panel dashboard showing weekly velocity, category breakdown, average solve time, and platform distribution.

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| Pandas | Data aggregation, groupby, weekly rollups |
| NumPy | Data simulation |
| Matplotlib | 4-panel dashboard, bar/pie/stacked charts |

## 🚀 How to Run

```bash
git clone https://github.com/Jay01-ai/dsa-problem-tracker
cd dsa-problem-tracker
pip install numpy pandas matplotlib
python dsa_tracker.py
```

## 📈 Dashboard Panels

1. **Weekly Problems by Difficulty** — stacked bar chart over 6 months
2. **Category Breakdown** — horizontal bar of topics covered
3. **Avg Time per Problem** — Easy / Medium / Hard comparison
4. **Platform Split** — LeetCode vs GeeksForGeeks pie chart

## 💡 Key Feature

Automatically detects **weak topics** by finding categories with the highest average solve time on Hard problems — tells you exactly where to focus next.

## 👤 Author

**Jay Taleja** — B.Tech CSE, KIIT University  
📧 jaytaleja2005@gmail.com
