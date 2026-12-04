# Total Players

## 1. Screenshot of this measure

![Total Players](../images/Total_Players.png)

## 2. Description of this measure

Measure illustrates total number of players in table Games_clean.

## 3. Realization on DAX

```dax
Total Players = COUNTROWS('Games_clean')
```

Function COUNTROWS() calculates total number of players
in table Games_clean using the current filters

## 4. Similar realization on SQL

```sql
SELECT COUNT(*) AS total_players
FROM games_clean;
```

Function COUNT(*) calculates total number of players
in table Games_clean.
## 5. Interaction with selector

In choice in one game platform or several game platforms
measure automatically recalculates
depending on chosen platforms.

## 6. Result without filtration

15 347 total_players.