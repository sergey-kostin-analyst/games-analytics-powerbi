# Average Rating

## 1. Screenshot of measure

![Average Rating](../images/Average_Rating.png)

## 2. Description of measure

Measure illustrates average rating of videogames
on all entries in table Games_clean.
Rating evaluates on a scale from 1 to 10.

## 3. Realization on DAX

```dax
Average Rating = AVERAGE('Games_clean'[game_rating])
```

Function AVERAGE() calculates average ariphmetic values
in column game_rating using current
filters, ignoring empty valuues (BLANK).

## 4. Analogic realization on SQL

```sql
SELECT AVG(game_rating) AS average_rating
FROM games_clean;
```

Function AVG() calculates average ariphmetic of
values in column game_rating, ignoring NULL.

## 5. Interaction with selector

In choosing one platform or several gaming platforms
measure automatically recalculates and shows
average ratingin entries of chosen platforms.

In choice several platforms average rating calculates
on all filtered entries, not like averageа 
from average ratings individual platforms.

## 6. Result without filtration

6,46 rating from 10.