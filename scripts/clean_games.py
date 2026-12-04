import random
from datetime import date, timedelta
from pathlib import Path

import pandas as pd


# 1. Current file and separate file for result
folder = Path(__file__).resolve().parent.parent

file_path = folder / "data" / "Games.csv"
output_path = folder / "data" / "Games_clean.csv"

# 2. Process of reading CSV. Don't count code of platform NA that automatically miss.
df = pd.read_csv(file_path, keep_default_na=False)
initial_rows = len(df)

# 3. Renamed colones. Still support already renamed colones.
df = df.rename(columns={
    "Console": "console",
    "GameName": "game_name",
    "Review": "review",
    "Score": "game_rating"
})
required = {"console", "game_name", "game_rating"}
if not required.issubset(df.columns):
    raise ValueError(f"Отсутствуют колонки: {sorted(required - set(df.columns))}")

# 4. Transform rating into number. Not correct values become NaN.
df["game_rating"] = pd.to_numeric(df["game_rating"], errors="coerce")

# 5. Divide platforms: one platform - one string.
df["console"] = df["console"].str.split(",")
df = df.explode("console")
expanded_rows = len(df)

# 6. Remove unnesassary spaces and normalyse registr of platforms.
df["console"] = df["console"].str.strip().str.upper()
df["game_name"] = df["game_name"].str.strip()

# 7. Transform empty strokes and explicit designations in pd.NA.
df["console"] = df["console"].replace(["", "NULL", "NAN", "NONE", "N/A"], pd.NA)
df["game_name"] = df["game_name"].replace(r"(?i)^(?:null|nan|none|n/a)?$", pd.NA, regex=True)

# 8. Remove strings without platform, names or rating.
df = df.dropna(subset=["console", "game_name", "game_rating"])

# 9. Leave only ratings from 1 to 10 inclusive.
df = df[df["game_rating"].between(1, 10)].copy()
invalid_rows = expanded_rows - len(df)

# 10. Define new category of review.
def get_review(rating):
    if rating < 5:
        return "bad"
    elif rating <= 7:
        return "good"
    else:
        return "great"


# 11. Recount review, also in case if original review was missed.
df["review"] = df["game_rating"].apply(get_review)

# 12. Remove precise repeats of platform, review tittles and rating.
# Different platforms and different assesments save.
before_duplicates = len(df)
df = df.drop_duplicates(subset=["console", "game_name", "game_rating"]).copy()
removed_duplicates = before_duplicates - len(df)

# 13. Generate random dates for 2025 year

# for each string pf table separately.

random.seed(42)

start_date = date(2025, 1, 1)

dates = []

for _ in range(len(df)):
    random_days = random.randint(0, 364)

    review_date = start_date + timedelta(
        days=random_days
    )

    dates.append(review_date)

df["date"] = dates

# 14. Set order of colonies and update indexes.
df = df[["console", "game_name", "review", "game_rating", "date"]]
df = df.reset_index(drop=True)

# 15. Write only new CSV. Games.csv will not be changed.
df.to_csv(output_path, index=False, encoding="utf-8")

