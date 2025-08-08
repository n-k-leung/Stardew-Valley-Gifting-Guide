import sqlite3
import pandas as pd

dbname= 'db/giftables_data.db'
conn = sqlite3.connect(dbname)
cursor = conn.cursor()

qry_alex_likes = """
    SELECT villager, v.item, g.source, g.season
    FROM villagerInfo as v
    LEFT JOIN gifts as g
        ON v.item = g.item
    WHERE villager = 'Alex' AND Preference = 'Likes'
    """
df = pd.read_sql(qry_alex_likes, conn)
df.to_csv(r'C:\Users\natal\Documents\VS Code\project1\data\query_outputs\q1_alex_liked.csv', index=False)

qry_fall_bday_loved_gifts = """
    SELECT Villager, Birthday, Item
    FROM villagerInfo
    WHERE Preference = 'Loves' AND Birthday LIKE '%Fall%'
    ORDER BY Birthday, Villager, Item
        
    """
df = pd.read_sql(qry_fall_bday_loved_gifts, conn)
df.to_csv(r'C:\Users\natal\Documents\VS Code\project1\data\query_outputs\q2_fall_bday_villager_loved_gifts.csv', index=False)

qry_jodi_love_cooking = """
    SELECT villager, v.item, g.ingredient, g.recipe_source
    FROM villagerInfo as v
    JOIN gifts as g 
        ON v.item = g.item
    WHERE v.preference = 'Loves'
        AND g.recipe_source IS NOT NULL
        AND g.ingredient IS NOT NULL
        AND villager = 'Jodi'
            """
df = pd.read_sql(qry_jodi_love_cooking, conn)
df.to_csv(r'C:\Users\natal\Documents\VS Code\project1\data\query_outputs\q3_jodi_love_cooking.csv', index=False)

qry_top_5_most_loved = """
    SELECT v.item, count(distinct villager) as num_villagers, source
    FROM villagerInfo as v
    JOIN gifts as g 
        ON v.item = g.item
    WHERE preference = 'Loves'
    GROUP BY v.item, source
    ORDER BY num_villagers DESC
    LIMIT 5
            """
df = pd.read_sql(qry_top_5_most_loved, conn)
df.to_csv(r'C:\Users\natal\Documents\VS Code\project1\data\query_outputs\q4_top_5_most_loved.csv', index=False)

qry_all_foraged_loved_gifts_on_ginger_island = """
    WITH LovedItemsWithSeason AS (
        SELECT v.item, villager, season, location, source
        FROM villagerInfo v
        JOIN gifts g 
            ON g.Item = g.item
        WHERE preference = 'Loves'
            AND source LIKE '%Foraging%'
            AND purchase_price = 0
    ),
    LocationCoords AS (
        SELECT location, x, y
        FROM map
        WHERE location LIKE '%Ginger%' OR location LIKE '%Dig%'
    )
    SELECT lws.Villager, lws.Item, lws.Season, lws.source, lc.X, lc.Y
    FROM LovedItemsWithSeason lws
    JOIN LocationCoords lc 
        ON lws.Location = lc.Location
    ORDER BY lws.Season, lws.Villager
            """
df = pd.read_sql(qry_all_foraged_loved_gifts_on_ginger_island, conn)
df.to_csv(r'C:\Users\natal\Documents\VS Code\project1\data\query_outputs\q5_all_foraged_loved_gifts_on_ginger_island.csv', index=False)

qry_loved_spring_items = """
    SELECT villager, v.item, g.location, m.x, m.y
    FROM villagerInfo v
    JOIN gifts g 
        ON v.item = g.item
    JOIN map m 
        ON g.location = m.location
    WHERE v.preference = 'Loves'
        AND g.Season = 'Spring'
            """
df = pd.read_sql(qry_loved_spring_items, conn)
df.to_csv(r'C:\Users\natal\Documents\VS Code\project1\data\query_outputs\q6_loved_spring_items.csv', index=False)

qry_top_10_profit_loved_items = """
    SELECT DISTINCT v.item, purchase_price, sell_price, (sell_price - purchase_price) AS profit, location
    FROM villagerInfo as v
    JOIN gifts as g
        ON v.item = g.item
    WHERE preference = 'Loves'
        AND purchase_price IS NOT 0
    ORDER BY profit DESC, v.item ASC
    limit 10
            """
df = pd.read_sql(qry_top_10_profit_loved_items, conn)
df.to_csv(r'C:\Users\natal\Documents\VS Code\project1\data\query_outputs\q7_top_10_profit_loved_items.csv', index=False)

qry_loved_gifts_highest_sell_price = """
    WITH LovedGiftPrices AS (
        SELECT DISTINCT villager, v.item, sell_price,
        RANK() OVER (PARTITION BY villager ORDER BY sell_price DESC) AS Rank
        FROM villagerInfo v
        JOIN gifts g
            ON v.item = g.item
        WHERE preference = 'Loves'
    )   
    SELECT villager, item, sell_price
    FROM LovedGiftPrices
    WHERE Rank = 1 
            """
df = pd.read_sql(qry_loved_gifts_highest_sell_price, conn)
df.to_csv(r'C:\Users\natal\Documents\VS Code\project1\data\query_outputs\q8_loved_gifts_highest_sell_price.csv', index=False)

qry_most_profitable_loved_items_per_villager = """
    SELECT villager, SUM(sell_price - purchase_price) AS total_profit
    FROM villagerInfo v
    JOIN gifts g
        ON v.item = g.item
    WHERE preference = 'Loves'
        AND sell_price IS NOT NULL
        AND purchase_price IS NOT NULL
    GROUP BY villager
    ORDER BY total_profit DESC
            """
df = pd.read_sql(qry_most_profitable_loved_items_per_villager, conn)
df.to_csv(r'C:\Users\natal\Documents\VS Code\project1\data\query_outputs\q9_most_profitable_loved_items_per_villager.csv', index=False)

qry_loved_gifts_per_season = """
    SELECT season, COUNT(*) AS Loved_Gifts
    FROM villagerInfo v
    JOIN gifts g 
        ON v.item = g.item
    WHERE preference = 'Loves'
    GROUP BY season
    ORDER BY Loved_Gifts DESC
            """
df = pd.read_sql(qry_loved_gifts_per_season, conn)
df.to_csv(r'C:\Users\natal\Documents\VS Code\project1\data\query_outputs\q10_loved_gifts_per_season.csv', index=False)

qry_most_common_loved_gift_by_weather = """
    SELECT weather, v.item, COUNT(*) AS num_of_villagers
    FROM villagerInfo v
    JOIN gifts g 
        ON v.item = g.item
    WHERE preference = 'Loves'
        AND weather != ''
    GROUP BY weather, v.item
    HAVING COUNT(*) >= 3
    ORDER BY num_of_villagers DESC, weather ASC
            """
df = pd.read_sql(qry_most_common_loved_gift_by_weather, conn)
df.to_csv(r'C:\Users\natal\Documents\VS Code\project1\data\query_outputs\q11_most_common_loved_gift_by_weather.csv', index=False)

qry_avg_sell_price_loved_gifts_per_villager = """
    SELECT villager, v.item, sell_price,
        ROUND(AVG(sell_price) OVER (PARTITION BY villager),2) AS avg_sell_price
    FROM villagerInfo v
    JOIN gifts g 
        ON v.item = g.item
    WHERE preference = 'Loves'
            """
df = pd.read_sql(qry_avg_sell_price_loved_gifts_per_villager, conn)
df.to_csv(r'C:\Users\natal\Documents\VS Code\project1\data\query_outputs\q12_avg_sell_price_loved_gifts_per_villager.csv', index=False)

qry_loved_gifts_percentile_rating_of_all_loved_gifts = """
    SELECT villager, v.item, sell_price,
       ROUND(CUME_DIST() OVER (PARTITION BY villager ORDER BY sell_price DESC),2) AS sell_price_percentile
    FROM villagerInfo v
    JOIN gifts g 
        ON v.item = g.item
    WHERE preference = 'Loves'
            """
df = pd.read_sql(qry_loved_gifts_percentile_rating_of_all_loved_gifts, conn)
df.to_csv(r'C:\Users\natal\Documents\VS Code\project1\data\query_outputs\q13_loved_gifts_percentile_rating_of_all_loved_gifts.csv', index=False)

conn.close()
print("Data has been successfully exported to output.csv")



# query #2: find all ppl who like eggs

# query #3: find top 5 most common hated gifts excluding universal hates

# query #4: find top 5 fish to get during summer that people like and report number of people who like said fish

# query #5: what crops to grow in spring that people like

# query #6: 