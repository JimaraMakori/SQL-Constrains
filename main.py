import sqlite3
database="code.sqlite"
conn = sqlite3.connect(database)

print ("database connected succssfully")
conn.execute("""
CREATE TABLE class_10
(SNO INT PRIMARY KEY NOT NULL,
NAME TEXT NOT NULL,
AGE INT DEFULT (15),
GENDER TEXT NOT NULL,
EMAIL_ID TEXT UNIQUE);

""")
print ("table created successfully")

import pandas as pd
tables = pd.read_sql("""
SELECT *
FROM sqlite_master
WHERE type = "table";
""",conn)

print (tables)