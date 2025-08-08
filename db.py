import csv
import sqlite3

# Filenames
villagerInfo = "data/csv_files/gifts_preferences.csv"
gifts = "data/csv_files/giftables.csv"
map = "data/csv_files/Map_coordinates.csv"

# Connecting to database
conn = sqlite3.connect("db/giftables_data.db")
cursor = conn.cursor()

# Creating tables from csv files and dropping if updating
cursor.execute("DROP TABLE IF EXISTS villagerInfo")
cursor.execute('''
    CREATE TABLE IF NOT EXISTS villagerInfo (
        villager TEXT,
        birthday TEXT,
        item TEXT,
        preference TEXT
    )
''')
conn.commit()
cursor.execute("DROP TABLE IF EXISTS gifts")
cursor.execute('''
    CREATE TABLE IF NOT EXISTS gifts (
        item TEXT,
        source TEXT,
        location TEXT,
        other_location TEXT,
        season TEXT,
        weather TEXT,
        time TEXT,
        ingredient TEXT,
        recipe_source TEXT,
        purchase_price INTEGER,
        sell_price INTEGER,
        calculation TEXT
    )
''')
conn.commit()
cursor.execute("DROP TABLE IF EXISTS map")
cursor.execute('''
    CREATE TABLE IF NOT EXISTS map (
        location TEXT,
        x TEXT,
        y TEXT
    )
''')
conn.commit()

# Inserting data into database tables
with open(villagerInfo, newline='', encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        cursor.execute('''
            INSERT INTO villagerInfo
            (villager, birthday, item, preference)
            VALUES (?, ?, ?, ?)
        ''', (
            row['Villager'],
            row['Birthday'],
            row['Item'],
            row['Preference']    
        ))

with open(gifts, newline='', encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        cursor.execute('''
            INSERT INTO gifts
            (item, source, location, other_location, season, weather, time, ingredient, recipe_source, purchase_price, sell_price, calculation)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            row['Item'],
            row['Source'],
            row['Location'],
            row['Other Locations'],
            row['Season'],
            row['Weather'],
            row['Time'],
            row['Ingredients'],
            row['Recipe Source'],
            int(row['Purchase Price']),
            int(row['Sell Price']),
            row['Calculation']
        ))

with open(map, newline='', encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        cursor.execute('''
            INSERT INTO map
            (location, x, y)
            VALUES (?, ?, ?)
        ''', (
            row['Location'],
            row['X'],
            row['Y']     
        ))

conn.commit()
conn.close()
print("CSV Data Successfully Imported")