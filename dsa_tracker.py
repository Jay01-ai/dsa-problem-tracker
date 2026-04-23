"""
DSA Problem Tracker Dashboard
Author: Jay Taleja
Description: Tracks competitive coding practice — logs problems by category,
             difficulty, and time taken. Visualises weekly progress trends.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta

# ── 1. Generate practice log data ─────────────────────────────────────────────
np.random.seed(21)

categories   = ["Arrays", "Strings", "Linked List", "Trees", "Recursion",
                "Sorting", "Hashing", "DP", "Graphs", "Binary Search"]
difficulties = ["Easy", "Medium", "Hard"]
platforms    = ["LeetCode", "GeeksForGeeks"]
diff_weights = [0.45, 0.40, 0.15]    # more easy & medium early on

start_date = datetime(2024, 8, 1)
dates = [start_date + timedelta(days=i) for i in range(180)]  # ~6 months

records = []
for date in dates:
    # Practice 0–4 problems per day
    n_problems = np.random.choice([0, 1, 2, 3, 4], p=[0.25, 0.30, 0.25, 0.15, 0.05])
    for _ in range(n_problems):
        category   = np.random.choice(categories)
        difficulty = np.random.choice(difficulties, p=diff_weights)
        time_taken = {"Easy": np.random.randint(8, 25),
                      "Medium": np.random.randint(20, 55),
                      "Hard": np.random.randint(45, 120)}[difficulty]
        platform   = np.random.choice(platforms, p=[0.6, 0.4])
        records.append({"date": date.date(), "category": category,
                         "difficulty": difficulty, "time_minutes": time_taken,
                         "platform": platform})

df = pd.DataFrame(records)
df["week"] = pd.to_datetime(df["date"]).dt.to_period("W").apply(lambda r: r.start_time)

print(f"Total problems solved: {len(df)}")
print(f"\nBy difficulty:\n{df['difficulty'].value_counts()}")
print(f"\nBy category:\n{df['category'].value_counts()}")
print(f"\nAverage time (mins) by difficulty:\n{df.groupby('difficulty')['time_minutes'].mean().round(1)}")

# ── 2. Visualisations ─────────────────────────────────────────────────────────
fig = plt.figure(figsize=(16, 10))
fig.suptitle("DSA Practice Tracker — Jay Taleja", fontsize=15, fontweight="bold", y=1.01)

DIFF_COLORS = {"Easy": "#4CAF50", "Medium": "#FF9800", "Hard": "#F44336"}

# Plot 1: Weekly problems solved (stacked by difficulty)
ax1 = fig.add_subplot(2, 2, 1)
weekly = df.groupby(["week", "difficulty"]).size().unstack(fill_value=0)
for diff in ["Easy", "Medium", "Hard"]:
    if diff in weekly.columns:
        ax1.bar(weekly.index, weekly[diff], label=diff,
                color=DIFF_COLORS[diff], alpha=0.85,
                bottom=weekly[["Easy"]].sum(axis=1) if diff == "Medium" else
                       weekly[["Easy", "Medium"]].sum(axis=1) if diff == "Hard" else 0)
ax1.set_title("Weekly Problems Solved by Difficulty")
ax1.set_xlabel("Week"); ax1.set_ylabel("Problems")
ax1.xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
ax1.xaxis.set_major_locator(mdates.WeekdayLocator(interval=3))
plt.setp(ax1.xaxis.get_majorticklabels(), rotation=30, ha="right")
ax1.legend()

# Plot 2: Category distribution
ax2 = fig.add_subplot(2, 2, 2)
cat_counts = df["category"].value_counts()
bars = ax2.barh(cat_counts.index, cat_counts.values,
                color=plt.cm.Blues(np.linspace(0.4, 0.85, len(cat_counts))))
ax2.set_title("Problems by Category"); ax2.set_xlabel("Count")
for bar, val in zip(bars, cat_counts.values):
    ax2.text(val + 0.5, bar.get_y() + bar.get_height() / 2,
             str(val), va="center", fontsize=9)

# Plot 3: Avg time by difficulty
ax3 = fig.add_subplot(2, 2, 3)
avg_time = df.groupby("difficulty")["time_minutes"].mean().reindex(["Easy", "Medium", "Hard"])
ax3.bar(avg_time.index, avg_time.values,
        color=[DIFF_COLORS[d] for d in avg_time.index], edgecolor="white", width=0.5)
ax3.set_title("Avg Time Spent per Problem"); ax3.set_ylabel("Minutes")
for i, (d, v) in enumerate(avg_time.items()):
    ax3.text(i, v + 0.5, f"{v:.1f} min", ha="center", fontsize=10, fontweight="bold")

# Plot 4: Platform split
ax4 = fig.add_subplot(2, 2, 4)
plat = df["platform"].value_counts()
ax4.pie(plat, labels=plat.index, autopct="%1.0f%%",
        colors=["#1565C0", "#2E7D32"], startangle=90, wedgeprops={"edgecolor": "white"})
ax4.set_title("Platform Distribution")

plt.tight_layout()
plt.savefig("dsa_dashboard.png", dpi=150, bbox_inches="tight")
plt.show()
print("Dashboard saved → dsa_dashboard.png")

# ── 3. Weak topic detection ───────────────────────────────────────────────────
hard_df = df[df["difficulty"] == "Hard"]
weak    = hard_df.groupby("category")["time_minutes"].mean().sort_values(ascending=False)
print("\nTopics taking longest on Hard problems (weakest areas):")
print(weak.round(1).to_string())
