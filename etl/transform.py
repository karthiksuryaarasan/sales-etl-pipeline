def transform_data(df):
    df = df.drop_duplicates()
    df['quantity'] = df['quantity'].fillna(1)
    df['total_amount'] = df['quantity'] * df['price']
    return df
