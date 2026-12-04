# Show Top 10 Games

## 1. Screenshot of measure

Screenshot of graph will be presented
in section graphs_on_dashboard.

## 2. Description of measure

Measure defines 10 videogames with highest
average rating using current filters.

Measure returns:
- 1 — if game is included in Top 10.
- 0 — if game is not included in Top 10.

## 3. Realization on DAX

```dax
Show Top 10 Games =
VAR TopGames =
    TOPN(
        10,
        FILTER(
            ALLSELECTED(Games_clean[game_name]),
            NOT ISBLANK([Average Rating])
        ),
        [Average Rating], DESC,
        Games_clean[game_name], ASC
    )

RETURN
    IF(
        CONTAINS(
            TopGames,
            Games_clean[game_name],
            SELECTEDVALUE(Games_clean[game_name])
        ),
        1,
        0
    )
```

### Description of used functions

- VAR — create variable TopGames, in which
  stores table of selected games.

- ALLSELECTED() — allows compare games between
  each other, saving external filters, including choice of
  gaming platforms.

- FILTER() — filters table of games.

- NOT ISBLANK() — exclude games, which
  doesn't has average rating.

- TOPN() — takes up to 10 games with the most
  highest average rating.

- DESC — defines sorting of rating
  in descending order.

- ASC — defines logic of sorting by name of the game,
  if ratings of several games are matched.

- SELECTEDVALUE() — gets name of current game.

- CONTAINS() — checksпроверяет, if current game
  in table TopGames.

- IF() — returns 1, if game includes
  in Top 10, otherway returns 0.

Мера используется как фильтр визуализации
со значением 1.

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
ORDER BY average_rating DESC, game_name ASC
LIMIT 10;
```

### Principle of working SQL-query

1. Group entries by game name.
2. Calculate average rating of each game.
3. Not include game without rating.
4. Sort games in descending order of average rating.
5. When ratings are the same sorting goes by name.
6. Select first 10 games.

SQL-query reproduces group of the games for graph,
and doesn't return values 1 и 0.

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