# db.py
import mysql.connector

# create a connection
def connect(host, port, user, password, database):
    conn = mysql.connector.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        database=database
    )
    cur = conn.cursor(dictionary=True)
    return conn, cur
    
# execute a query 
def execute_select(cur, query, params=None):
    cur.execute(query, params)
    return cur.fetchall()

# insert lead records
def execute_insert(conn, cur, query, params):
    cur.execute(query, params)
    conn.commit()

def close_conn(conn):
    conn.close()