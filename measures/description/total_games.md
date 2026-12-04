# Total Games

## 1. Screenshot of measure

![Total Games](../images/Total_Games.png)

## 2. Description of measure

This measure illustrates total number of different unique videogames
in table Games_clean not including
duplicate names.

## 3. Realization on DAX

```dax
Total Games = DISTINCTCOUNT('Games_clean'[game_name])
```

Function DISTINCTCOUNT() calculates number
unique values in column game_name
using current filters.

## 4. The same realization on SQL

```sql
SELECT COUNT(DISTINCT game_name) AS total_games
FROM games_clean;
```

Function COUNT(DISTINCT ...) calculates number
of unique values in column game_name,
not including duplicate games and NULL.

## 5. Interaction with selector

Using choice bentween one or several game platforms
measure automatically recalculates and shows
number of unique games on chosen platforms.

If one game present on several chosen platforms,
it can be used only one time.

## 6. Result without filtration

11 221 unique games.