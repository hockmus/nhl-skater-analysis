# NHL Skater Analysis (2025-26)

## Overview
This project analyzes NHL skater data from the 2025-26 season, looking at how ice time relates
to total points and points per 60 minutes, and how forwards compare to defensemen. I did this 
to analyze which top players in the NHL were most efficient in their point production, as well 
as to see the gap in scoring between forwards and defensemen. 

## Data
Skater statistics for the 2025-26 season from [MoneyPuck](https://moneypuck.com/data.htm).
The file has one row per player per game situation, so I filtered to "all" situations. 
I kept only players who played at least 41 games so that the data isn't skewed significantly
by skaters who played a small number of games. I combined all Centers, Left Wings, and Right Wings 
into one category, F (Forwards), for easier comparison with defensemen. 

## Questions and findings
1. **Top scorers per 60:** Nikita Kucherov (TBL) led all skaters with at least 41 games with 5.05 points per 60 minutes, which was 0.66 more points per 60 than Connor McDavid (EDM), the next highest leader.

| name              | team   | position   |   games_played |   points_per_60 |   icetime |
|:------------------|:-------|:-----------|---------------:|----------------:|----------:|
| Nikita Kucherov   | TBL    | R          |             76 |            5.05 |     92728 |
| Connor McDavid    | EDM    | C          |             82 |            4.39 |    113127 |
| Nathan MacKinnon  | COL    | C          |             80 |            4.28 |    106857 |
| Leon Draisaitl    | EDM    | C          |             65 |            4.15 |     84143 |
| Macklin Celebrini | SJS    | C          |             82 |            3.95 |    104874 |
| Mark Stone        | VGK    | R          |             60 |            3.8  |     69174 |
| David Pastrnak    | BOS    | R          |             77 |            3.77 |     95429 |
| William Nylander  | TOR    | R          |             65 |            3.76 |     75721 |
| Evgeni Malkin     | PIT    | C          |             56 |            3.71 |     59115 |
| Cole Caufield     | MTL    | R          |             81 |            3.58 |     88372 |

2. **Ice time vs. points:** The correlation of ice time vs. points per 60 is about 0.26, whereas for total points it is 0.61. The stronger correlation for total points makes sense as total points rise with more ice time, whereas as points per 60 divides that out.
   ![Ice time vs. total points](figures/q2_icetime_vs_total_points.png) ![Ice time vs. points per 60](figures/q2_icetime_vs_points_per_60.png)
3. **Forwards vs. defensemen:** The median for defensemen under points per 60 was about 0.94, as opposed to 1.83 for forwards. Both box plots were slightly right skewed with a few large outliers, all reasonable to the NHL season.
   ![Points per 60 by position](figures/q3_points_per_60_vs._position.png)

## Limitations / next steps
Per-60 includes power play time; a 5-on-5 comparison; a regression line; an R version.
Points per 60 uses all situations, so players who score a lot on the powerplay may look better
than their even-strength play deserves. In the future, a 5-on-5 specific comparison would help us address this. 

## How to run
1. Download the skater data from MoneyPuck into `data/` and name it `skaters_2025_26.csv`.
2. `pip install -r requirements.txt`
3. `python analysis.py`

Data: MoneyPuck.com
