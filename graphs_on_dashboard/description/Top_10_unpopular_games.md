# TOP 10 Unpopular Games

## 1. Screenshot of graph

![Top 10 Unpopular Games](../images/Top_10_unpopular_games.png)

## 2. Description of graph

Graph illustrates 10 videogames with the most lowest
average rating.

Each gorizontal row presents separate
videogame, and his length matches average rating.

Graph allows to define games with the most lowest
ratings and compare them between each other.

## 3. Type of vizualization

Bar Chart — horizontal bar diagramm.

## 4. Used colums

| Element of graph | Column or measure | Description |
|---|---|---|
| X-axis | Average Rating | Average rating of game |
| Y-axis | game_name | Name of the videogame |
| Visual filter | Show Bottom 10 Games | Selection 10 games with low rating |

## 5. Used DAX-measures

### Average Rating

```dax
Average Rating = AVERAGE('Games_clean'[game_rating])
```

Using for calculating average rating of every game
using current context of filtration.

[Detailed description of measure](../../measures/description/average_rating.md)

### Show Bottom 10 Games

Using for defining 10 games with the most
lowest average rating.

Measure returns:

- 1 — if game is inscluding in Bottom 10.
- 0 — if game is not including in Bottom 10.

[Detailed description of measure](../../measures/description/top_10_bottom_games.md)

## 6. Filtration and sorting

In section Filters on this visual set filter:

- Field: Show Bottom 10 Games.
- Condition: is.
- Value: 1.

On graph illustrates only games, for which
measure Show Bottom 10 Games returns value 1.

Selection of games is going for next criterias:

1. Average rating — ascending order (ASC).
2. Name of the game — ascending order (ASC).

Additional sorting by name is using
in selection games with similar average rating.

Games without average rating not include in selection.

Order of how coluns will be showed on graph
configure separately in Power BI.

## 7. Interaction with selector

Graph relates with selector console.

In choice between one or several game platforms
average rating automatically recalculates
using chosen platforms.

After that again forms list of 10 games
with the most lowest average rating.

If one game presents on several chosen
platforms, his average rating calculates
on all matched entries.

if available only less then 10 games with rating,
graph shows only available games.

## 8. Result without filtration

Without filtration on gaming platforms graph
shows 10 games with the lowest average
rating on all dataset.

On current graph all 10 selected games
have displayed average rating 1.0.

## 9. Bussiness-purpose of this graph

Graph allows:

- Define videogames with low ratings.
- Compare average ratings of videogames.
- Analyse games with low rating
  on separate game platformsна.
- Identify differences in ratings of games between platfroms.
- Define games which got the most lowest ratings
  in the selected dataset.