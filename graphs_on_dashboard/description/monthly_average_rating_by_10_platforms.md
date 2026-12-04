# Monthly Average Game Rating by Top 10 Platforms

## Restrictions of this research

Because dates are generated randomly and they are not real, 
results of analyse ratings on platforms by months are only for demostration processes.

Using this graph we can't make realistic conclusions about gaming users activity throughout the year,
seasonality or finding patterns or trends in gaming users activity


## 1. Screenshot of this graph

![Monthly Average Rating](../images/monthly_average_rating_by_10_platforms.png)

## 2. Description of graph

Line graph shows changing of average rating
in videogames by months for 10 game platforms with the most highest
number of unique games.

Each line illustrates separate gaming platform.

This line graph allows to compare average ratings of platfroms
and identify months with highest rating and lowest rating.

## 3. Type of vizualization

Line Chart.

## 4. Used columns

| Element of graph | Column or measure | Description |
|---|---|---|
| X-axis | date (Month) | Month |
| Y-axis | Average Rating | Average rating of games |
| Legend | console | Gaming platform |

## 5. Used Dax-measures

### Average Rating

```dax
Average Rating = AVERAGE('Games_clean'[game_rating])
```

Using for calculating average rating of games
for each platform in every month.

[More detailed description of measure](../../measures/description/average_rating.md)

### Total Games

```dax
Total Games = DISTINCTCOUNT('Games_clean'[game_name])
```

Using for defining 10 platforms
with highest number of unique games.

[Detailed description of measure](../../measures/description/total_games.md)

## 6. Filtration and sorting

For column console set filter Top N.

Settings of filter:

- Filter type: Top N.
- Show items: Top 10.
- By value: Total Games.

Gaming platfroms are selected by number of unique
games, not by average_rating.

Months on horizontal axis are displayed
in chronological order — from January to December.

## 7. Interaction with selector

This graph connected with selector console.

In choice between one or several gaming platfroms
graph automatically rebuilds using
chosen values.

Average rating calculates separately
for each chosen platform and each month.

If are available less then 10 platfroms, chart shows
only accessible platforms.

Where there is not data for certain month
value of average_rating doesn't calculate.

## 8. Business-goal of graph

Graph allows:

- Compare average ratings of gaming platforms.
- Analyse changing of ratins by months.
- Define months with high and low ratigs.
- Identify seazon patterns in ratings of games.
- Analyse differences in gaming platfroms.