import pandas as pd

# データの読み込み
pos_df = pd.read_csv('pos_data_1m.csv')
web_df = pd.read_csv('web_access_1m.csv')

# データの確認
print(pos_df.head()) 
print(web_df.head()) 

# データの前処理
pos_df['日付'] = pd.to_datetime(pos_df['日付'])
web_df['アクセス日時'] = pd.to_datetime(web_df['アクセス日時'])

# データの分析例
# POSデータの分析例: 商品ごとの売上合計 
sales_by_product = pos_df.groupby('商品ID')['金額'].sum().reset_index()
print(sales_by_product.head()) 

# Webアクセスログの分析例: ブラウザごとの平均滞在時間
avg_time_by_browser = web_df.groupby('ブラウザ')['滞在時間(秒)'].mean().reset_index()
print(avg_time_by_browser.head()) 