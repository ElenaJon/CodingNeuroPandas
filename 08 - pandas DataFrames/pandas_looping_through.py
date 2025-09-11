import pandas as pd

data_files = ['09 - Looping Data Files/data/gapminder_gdp_africa.csv', '09 - Looping Data Files/data/gapminder_gdp_asia.csv']

for filename in data_files:
    data = pd.read_csv(filename, index_col='country')
    print(filename, data.idxmin(), data.min())

import glob
filenames = glob.glob('09 - Looping Data Files/data/s?.csv')
df_list = []
df_list = [pd.read_csv(f) for f in filenames]
df = pd.concat(df_list)
df = df.set_index('participantID')
# Confirm this worked by viewing a random sample of rows
print(df.sample(8))