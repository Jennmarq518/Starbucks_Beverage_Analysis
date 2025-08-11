import pandas as pd
df = pd.read_csv('BUS336_Signature_Term_Project_Starbucks_Beverage_Menu.csv')
df.head(10)

df.isnull().sum()
df.head(15)
df1 = df.dropha(how='all').copy()
df1.isnull().sum()

df1.info()
if 'Sugar_g' in df1.columns:
    df1['Sugar_g'] = df1['Sugar_g'].replace({'zero': 0}).astype(float)
    print(df1['Sugar_g'].dtype)

df2 = df1.dropna().copy()
df2.info()

df3 = df2.rename(columns={'Caffiene_milligrams':'Caffiene_mg'})
df3.head()


df3.to_csv('df4.csv', index=False)
df4 = pd.read_csv('df4.csv')
df4.head()

