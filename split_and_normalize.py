import pandas as pd

output_file = 'normalized_gifts.csv'

df = pd.read_csv(r'C:\Users\natal\Documents\VS Code\project1\data\testing_csv_files\gifts_cleaned.csv')

def explode_sentiment(df, preference):
    exploded = df[['Villager', 'Birthday', preference]].copy() 
    exploded[preference] = exploded[preference].astype(str).str.split(r',\s*')
    exploded = exploded.explode(preference)
    exploded['Preference'] = preference
    exploded.rename(columns={preference: 'Item'}, inplace=True)
    return exploded.dropna()

preference_columns = ['Loves', 'Likes', 'Neutral', 'Dislikes', 'Hates']
result = pd.concat([explode_sentiment(df, preference) for preference in preference_columns])
result = result[['Villager', 'Birthday', 'Item', 'Preference']]

result.to_csv(r'C:\Users\natal\Documents\VS Code\project1\data\csv_files\gifts_preferences.csv', index=False)
