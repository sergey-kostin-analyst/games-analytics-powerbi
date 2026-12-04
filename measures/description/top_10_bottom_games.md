# Show Bottom 10 Games

## 1. Screenshot of measure

Screenshot of graph will be demostrated
in section graphs_on_dashboard.

## 2. Description of measure

Measure defines 10 videogames with the lowest
average rating using current filters.

Measure returns:
- 1 — if game in Bottom 10.
- 0 — if game not in Bottom 10.

## 3. Realization on Dax

```dax
Show Bottom 10 Games =
VAR BottomGames =
    TOPN(
        10,
        FILTER(
            ALLSELECTED(Games_clean[game_name]),
            NOT ISBLANK([Average Rating])
        ),
        [Average Rating], ASC,
        Games_clean[game_name], ASC
    )

RETURN
    IF(
        CONTAINS(
            BottomGames,
            Games_clean[game_name],
            SELECTEDVALUE(Games_clean[game_name])
        ),
        1,
        0
    )
```

### Description of used functions

- VAR — creates variable BottomGames, in which
  stores table of selected games.

- ALLSELECTED() — allows to compare games between each other
  saving other filters, including selection of
  gaming platforms.

- FILTER() — filters table games.

- NOT ISBLANK() — not include games, which
  don't have average rating.

- TOPN() — selects approximately to 10 games with
  lowest average rating because of sorting ASC.

- ASC for Average Rating — defines sorting
  of rating in ascending order.

- ASC for game_name — defines selection of games
  by game name, if ratings are matched.

- SELECTEDVALUE() — gets name of current game.

- CONTAINS() — checks, if current game is in
  in table BottomGames.

- IF() — returns 1, if game includes
  in Bottom 10, otherwise returns 0.

Measure is used like filter vizualization
with value 1.

## 4. Analogic realization on SQL

```sql
WITH game_ratings AS (
    SELECT game_name,
           AVG(game_rating) AS average_rating
    FROM games_clean
    GROUP BY game_name
    HAVING AVG(game_rating) IS NOT NULL
)

SELECT game_name,
       average_rating
FROM game_ratings
ORDER BY average_rating ASC, game_name ASC
LIMIT 10;
```

### Principle of working SQL-query

1. Group entries by game name.
2. Calculates average rating each game.
3. Not include game without rating.
4. Sorting games in ascending order of average rating.
5. In similar rating is going process of sorting by game name.
6. Selecting first 10 games.

SQL-query reproduces group of games for graph,
and not return values like 1 and 0 maded by DAX-measure.

## 5. Interaction with selector

In choice between one or several game platforms
list of Top 10 automatically recalculates
using chosen platfroms.

If suitable games are less then 10, showsотображаются
only available games.

In SQL for analogical filtration it's nessasary
to add condition WHERE on column console
before GROUP BY.

## 6. Result without filtration

On graph illustrates 10 videogames
with the most highest average rating.

When ratings are the same selections goes
by game names in ascending order.