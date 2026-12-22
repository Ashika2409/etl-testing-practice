import sqlite3

COUNTRY_CODES = {"India": "IN", "USA":"US", "UK":"GB"}

def create_tables(conn):
    cursor = conn.cursor()
    cursor.execute ("CREATE TABLE src_orders(order_id INTEGER, customer TEXT, amount INTEGER, country TEXT)")
    cursor.execute ("CREATE TABLE tgt_orders(order_id INTEGER, customer TEXT, amount INTEGER, country_code TEXT)")
    conn.commit()

def load_sample_source(conn):
    rows = [
        (1,"abc",100,'India'),
        (2,"def",200,'India'),
        (3,"ghi",300,'USA'),
        (4,"jkl",400,"UK")
    ]
    cursor = conn.cursor()
    cursor.executemany("INSERT INTO src_orders VALUES (?, ?, ?, ?)",rows)
    conn.commit()

def run_etl(conn):
    cursor = conn.cursor()
    #Full load so delete the existing data from trgt orders

    cursor.execute("DELETE FROM tgt_orders")

    #Extract the data
    cursor.execute("SELECT order_id,customer,amount,country from src_orders")
    rows = cursor.fetchall()

    #Transform the extracted data
    for row in rows:
        order_id=row[0]
        customer=row[1].upper()
        amount=row[2]
        country=row[3]
        if country in COUNTRY_CODES:
            code=COUNTRY_CODES[country]
        else:
            code = "XX"
    
    #Load the transformed data
        cursor.execute("INSERT INTO tgt_orders VALUES (?,?,?,?)",(order_id,customer,amount,code))
    conn.commit()

