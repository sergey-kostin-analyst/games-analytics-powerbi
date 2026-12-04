# Total Platforms

## 1. Screenshot of measure

![Total Platforms](../images/Total_Platforms.png)

## 2. Description of measure

Measure shows total number of unique
game platforms in table Games_clean without icluding
duplicate platforms.

## 3. Realization on DAX

```dax
Total Platforms = DISTINCTCOUNT('Games_clean'[console])
```

Function DISTINCTCOUNT() calculates number
of unique values in column console
not including current filters.

## 4. Similar realization on SQL

```sql
SELECT COUNT(DISTINCT console) AS total_platforms
FROM games_clean;
```

Function COUNT(DISTINCT ...) counts number
of unique values in column console,
not including duplicate platforms and NULL.

## 5. Interaction with selector

In choice in selecting one or several game platforms
measure automatically recounts and automatically shows
count of unique platforms in filtered data.

For example, in selecting choice like  PC и PS4 measure will show 2,
if both platforms present in filtered data.

## 6. Result without filtration

43 unique game platforms.