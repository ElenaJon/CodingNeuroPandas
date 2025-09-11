import pandas as pd

df = pd.read_csv('08 - pandas DataFrames/data/gapminder_gdp_europe.csv')
df = df.set_index('country')
scand_countries = ['Denmark', 'Finland', 'Iceland', 'Norway', 'Sweden']
years = ['gdpPercap_1992', 'gdpPercap_2002']
scand_data = df.loc[scand_countries, years]

northern = ['Denmark', 'Finland', 'Iceland', 'Norway', 'Sweden']
southern = ['Greece', 'Italy', 'Portugal', 'Spain']
eastern = ['Albania', 'Bosnia and Herzegovina', 'Bulgaria', 'Croatia', 
            'Czech Republic', 'Hungary', 'Montenegro', 'Poland', 'Romania', 
            'Serbia', 'Slovak Republic', 'Slovenia']
western = ['Austria',  'Belgium', 'France', 'Germany', 'Ireland', 
            'Netherlands', 'Switzerland', 'United Kingdom']
df.loc[northern, 'region'] = 'northern'
df.loc[southern, 'region'] = 'southern'
df.loc[eastern, 'region'] = 'eastern'
df.loc[western, 'region'] = 'western'
grouped_countries = df.groupby('region')
mean_gdp_by_region = grouped_countries.mean()
data = pd.read_csv('08 - pandas DataFrames/data/gapminder_gdp_europe.csv', index_col='country')
print(data.loc[:, 'gdpPercap_1985':])