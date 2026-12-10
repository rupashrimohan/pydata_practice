import pandas as pd

my_df_loaded_csv = pd.read_csv("pandas/my_df.csv", index_col=0)
print("Data loaded from csv\n", my_df_loaded_csv)

# load from website
usa_cities = None

try:
    csv_curl = (
        "https://raw.githubusercontent.com/plotly/datasets/master/us-cities-top-1k.csv"
    )
    usa_cities = pd.read_csv(csv_curl, index_col=0)
    usa_cities = usa_cities.head()
except IOError as e:
    print(e)
else:
    print("\nUSA cities\n", usa_cities)
