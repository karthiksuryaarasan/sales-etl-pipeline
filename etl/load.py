import psycopg2

def load_to_postgres(df):
    conn = psycopg2.connect(
        host="localhost",
        database="sales_db",
        user="postgres",
        password="postgres"
    )

    cur = conn.cursor()

    for _, row in df.iterrows():
        cur.execute("""
            INSERT INTO public.sales_data (
                order_id,
                order_date,
                product,
                category,
                quantity,
                price,
                total_amount
            ) VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, tuple(row))

    conn.commit()
    cur.close()
    conn.close()
