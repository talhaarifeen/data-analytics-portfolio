'''
import pandas as pd

import sqlite3
df = pd.read_csv("C:/Users/Talha/Documents/GitHub/data-analytics-portfolio/gaming-analysis/data/cod.csv")
'''

import pandas as pd
import sqlite3

df = pd.read_csv("gaming-analysis/data/cod.csv")

conn = sqlite3.connect(":memory:")

df.to_sql("my_table", conn, index=False, if_exists="replace")

query = """
SELECT *
FROM my_table
LIMIT 5
"""

result = pd.read_sql(query, conn)
print(result)