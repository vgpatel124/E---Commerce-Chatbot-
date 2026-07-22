import pandas as pd
import sqlite3

db_path = '/Users/vrajpatel/Downloads/GenAI_Project2_resources/app/db.sqlite'
csv_path = '/Users/vrajpatel/Downloads/GenAI_Project2_resources/web-scrapping/flipkart_product_data.csv'

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS product (
    product_link TEXT,
    title TEXT,
    brand TEXT,
    price INTEGER,
    discount FLOAT,
    avg_rating FLOAT,
    total_ratings INTEGER
);
''')

conn.commit()

df = pd.read_csv(csv_path)

df.to_sql('product', conn, if_exists='append', index=False)

conn.close()

print("Data inserted successfully!")
