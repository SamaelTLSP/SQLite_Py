import sqlite3
import pandas as pd
from faker import Faker

fake = Faker(['en_IN'])

with sqlite3.connect("data.db") as conn:
   cursor = conn.cursor()
   select_table = 'SELECT * FROM Partners;'
   df = pd.read_sql_query(select_table, conn)
   print('Lista de Partners:')
   print(df)    