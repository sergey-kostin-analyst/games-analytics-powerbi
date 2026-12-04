# TOP 10 Popular Games

## 1. Screenshot of graph

![Top 10 Popular Games](../images/Top_10_popular_games.png)

## 2. Description of graph

Graph illustrates 10 videogames with highest
average rating.

Each horizontal row illustrates separate
videogame, and his length matches average rating.

Graph allows define games with the most highest
ratings and conparw their together

## 3. Type of vizualization

Bar Chart — horizontal bar chart.

## 4. Used columns

| Element of graph | Column or measure | Description |
|---|---|---|
| X-axis | Average Rating | Average rating of game |
| Y-axis | game_name | Name of the game | 
| Visual filter | Show Top 10 Games | Selection of the 10 best games |

## 5. Used DAX-measures

### Average Rating

```dax
Average Rating = AVERAGE('Games_clean'[game_rating])
```

Using for calculating average rating of each game
using current context of filtration.

[Detailed description of measure](../../measures/description/average_rating.md)

### Show Top 10 Games

Using for defining 10 games with highest
average rating.

Measure returns:

- 1 — if game includes in TOP 10.
- 0 — if game not include in TOP 10.

[Detailde description of measure](../../measures/description/top_10_games.md)

## 6. Filtration and sorting

In section Filters on this visual set filter:

- Field: Show Top 10 Games.
- Condition: is.
- Value: 1.

On graph illustrates only games, for them
measure Show Top 10 Games returns value 1.

Selection games goes for next criterias:

1. Average rating — descending order (DESC).
2. Game name — ascending order (ASC).

Additional sorting by name is used
in selection games with similar average rating.

Order of showing columns on graph
configure separately in Power BI.

## 7. Interaction with selector

Graph connects with selector console.

In choice between one or several gaming platforms
average rating automatically recalculates
using chosen platforms.

After that creates again list of 10 games
with the most highest average rating.

if one game presents on several chosen
platforms, it's average rating calculates
on all corresponding entries.

if availbale less then 10 games with rating,
graph illustrates only available games.

## 8. Result without filtration

Without filtration on gaming platfroms graph
shows 10 games with the most highest average
rating on all set of data.

On current graph all 10 selected games
have displayed average rating 9.0.

## 9. Bussiness-goal of graph

Graph allows:

- Define videogames with highest ratings.
- Compare average ratings of videogames.
- Analyse best games on separated platforms.
- Identify differences in ratings of games between platforms.
- Define highest-rated games
  in the selected dataset.