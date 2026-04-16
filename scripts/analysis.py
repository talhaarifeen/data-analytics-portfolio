import pandas as pd
import sqlite3
import os

# Set dynamic path (portable)
base_dir = os.path.dirname(os.path.dirname(__file__))
file_path = os.path.join(base_dir, "gaming-analysis/data", "cod.csv")

# Load data
df = pd.read_csv(file_path)

print("Dataset Preview:")
print(df.head())

# Create SQLite database
conn = sqlite3.connect(":memory:")
df.to_sql("cod_data", conn, index=False, if_exists="replace")

# Most Active Players
query1 = """
SELECT name, gamesPlayed
FROM cod_data
ORDER BY gamesPlayed DESC
LIMIT 10;
"""

# Most Skilled Players based on K/D Ratio
query2 = """
SELECT name, kdRatio
FROM cod_data
ORDER BY kdRatio DESC
LIMIT 10;
"""

# Players With the Highest Kill Games
query3 = """
SELECT name, kills
FROM cod_data
ORDER BY kills DESC
LIMIT 10;
"""

# Win Rate
query4 = """
SELECT name,
       wins,
       losses,
       ROUND(CAST(wins AS FLOAT) / (wins + losses), 2) AS win_rate
FROM cod_data
WHERE (wins + losses) > 0
ORDER BY win_rate DESC
LIMIT 10;
"""

# Most Engaged Players
query5 = """
SELECT name, timePlayed
FROM cod_data
ORDER BY timePlayed DESC
LIMIT 10;
"""

# Shot Accuracy
query6 = """
SELECT name,
       ROUND(CAST(hits AS FLOAT) / shots, 2) AS accuracy
FROM cod_data
WHERE shots > 0
ORDER BY accuracy DESC
LIMIT 10;
"""

# Aggressive Play Style
query7 = """
SELECT name,
       ROUND(CAST(kills AS FLOAT) / gamesPlayed, 2) AS kills_per_game
FROM cod_data
WHERE gamesPlayed > 0
ORDER BY kills_per_game DESC
LIMIT 10;
"""

result1 = pd.read_sql(query1, conn)
print("Most Active Players:")
print(result1)

result2 = pd.read_sql(query2, conn)
print("\nTop K/D Players:")
print(result2)

result3 = pd.read_sql(query1, conn)
print("\nMost Kills:")
print(result3)

result4 = pd.read_sql(query2, conn)
print("\nBest Win Rate:")
print(result4)

result5 = pd.read_sql(query1, conn)
print("\nMost Engaged:")
print(result5)

result6 = pd.read_sql(query2, conn)
print("\nMost Accurate:")
print(result6)

result7 = pd.read_sql(query1, conn)
print("\nMost Aggressive Players:")
print(result7)

