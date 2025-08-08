# Stardew-Valley-Gifting-Guide
This project goes over the analysis of gifting preferences in the game, Stardew Valley. It helps shows players which are the best gifts for each villager based on profitability, location, and in game conditions: season, time, weather.

## Project Overview
Data is scrapped from Stardew Valley Wiki. The goal is to optimize what gifts to retrieve and who to give them too based on the various game conditions. The following is done:

- Data scrapping from the Stardew Valley Wiki
- Data cleaning using Pandas, Python, and Excel
- Structured SQL Database with normalized tables
- SQL queries using window functions, CTEs, and aggreate functions
- Interactive Tableau Dashboard for visualization

## Database Table Structure

### VillagerInfo
| Column Name | Description                  |
|-------------|------------------------------|
| Villager    | Name of the villager         |
| Item        | Name of the gifted item      |
| Preference  | Love, Like, Neutral, etc.    |

### Gifts
| Column         | Description                                     |
|----------------|-------------------------------------------------|
| Item           | Name of the item                                |
| Source         | How the item is obtained (e.g.cooking, foraging |
| Location       | Primary location where the item is found        |
| Other_Locations| Alternate locations where it can be found       |
| Season         | Season when the item is available               |
| Weather        | Weather condition required to obtain the item   |
| Time           | Time of day when the item is available          |
| Ingredients    | Materials required to craft the item            |
| Recipe_Source  | Where the recipe comes from (e.g villager, TV)  |
| Purchase_Price | Price to buy the item (if available)            |
| Sell_Price     | Price the item can be sold for                  |

### Map
| Column   | Description                        |
|----------|------------------------------------|
| Location | Area in Town or Island             |
| X        | X-coordinate on the map            |
| Y        | Y-coordinate on the map            |

## SQL Highlights
- showed useful results:
	- top loved gifts per villager by sell price
	- gift profitability 
- used window functions (RANK(), AVG() OVER, ROW_NUMBER())

## Tableau Dashboard
- link to Tableau dashboard:

## Data Cleaning Notes
- normalized villagers and their preference for each item
- removed duplicates and fixed wording for standarization
- replaced empty row data in purchase price to be 0
- standarized locations to match items to locations

## Tools
- Beautiful Soup (web scraping)
- Excel (data cleaning)
- Pandas (data cleaning)
- Python (web scraping and data cleaning)
- SQLite (database)
- SQL (writing queries)
- Tableau (visualizations)

