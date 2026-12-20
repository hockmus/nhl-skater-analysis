"""
NHL skater analysis, 2025-26 season
Data: MoneyPuck.com (free for non-commercial use, credit required).
"""
import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("figures", exist_ok=True)

# --- Settings ---
data_path = "data/skaters_2025_2026.csv"
min_games_played = 41 # half a season, so small samples are not dominating per-60 rankings

# --- Load and Prepare ---
df = pd.read_csv(data_path)
# This dataset has one row per situation per player, so this filter keeps "all" situations
all_sit = df[df["situation"] == "all"].copy()
all_sit["points_per_60"] = all_sit["I_F_points"] / (all_sit["icetime"] / 3600) # Ice time is in seconds
qualified = all_sit[all_sit["games_played"] >= min_games_played].copy() # Qualified list of players for the minimum GP
qualified["icetime_hours"] = qualified["icetime"] / 3600 # Converts ice time to hours for easier visualization

# --- Question 1: Top 10 Point Scorers Per 60 Minutes of Ice Time ---

top10 = qualified.sort_values("points_per_60", ascending = False).head(10) # points_per_60 sorted by top 10 descending
table = top10[["name", "team", "position", "games_played", "points_per_60", "icetime"]].round(2)
print(table.to_markdown(index = False))

# --- Question 2: Ice time vs. Points
# The following are the correlations values for ice time vs. points per 60 and ice time vs. total points, respectively
print("ice time vs. points per 60:", qualified["icetime"].corr(qualified["points_per_60"]))
print("ice time vs total points:", qualified["icetime"].corr(qualified["I_F_points"]))

# Scatterplot for Ice time vs. Total Points
plt.scatter(qualified["icetime_hours"], qualified["I_F_points"])
plt.title("Ice time vs. Total Points")
plt.xlabel("Ice time (hours)")
plt.ylabel("Total Points")
plt.savefig("figures/q2_icetime_vs_total_points.png", dpi = 150, bbox_inches = "tight")
plt.show()
plt.close()

# Scatterplot for Ice Time vs. Points Per 60
plt.scatter(qualified["icetime_hours"], qualified["points_per_60"])
plt.title("Ice time vs. Points Per 60")
plt.xlabel("Ice time (hours)")
plt.ylabel("Points Per 60")
plt.savefig("figures/q2_icetime_vs_points_per_60.png", dpi = 150, bbox_inches = "tight")
plt.show()
plt.close()

# --- Question 3: Forwards vs. Defensemen ---

print(qualified["position"].unique()) # Reveals the unique positions in the dataset (Center, Left Wing, Right Wing, D)

position_groups = {"C": "F", "L": "F", "R" : "F", "D": "D"} # Groups C, L, R all as one (F, Forward)
qualified["pos_group"] = qualified["position"].map(position_groups) # Creates a position group in the data frame

assert qualified["pos_group"].isna().sum() == 0 # Checks for any missing values
print(qualified["pos_group"].value_counts()) # Outputs count of each position in new position groups

# The following creates to small groupings by F and D with their average and median total points and points per 60
print(qualified.groupby("pos_group")[["I_F_points", "points_per_60"]].mean().round(2))
print(qualified.groupby("pos_group")[["I_F_points", "points_per_60"]].median().round(2))

# Boxplot
qualified.boxplot(column ="points_per_60", by ="pos_group") # Creates boxplot showing points per 60 by group (F and D)
plt.suptitle("")
plt.title("Points per 60 by Position Group")
plt.xlabel("Position group")
plt.ylabel("Points per 60 minutes")
plt.savefig("figures/q3_points_per_60_vs._position.png", dpi = 150, bbox_inches = "tight")
plt.show()
plt.close()
