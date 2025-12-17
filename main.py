from ingest_leads import get_csv_leads
from clean_leads import normalize, standardize_text, handle_missing, dedupe
from analytics import total_leads, contact_rate, booking_rate, conversion_by_source
from db import connect, execute_insert, close_conn
import uuid

def run_pipeline(filepath):
    df = get_csv_leads(filepath)
    
    # clean data
    df = normalize(df)
    df = standardize_text(df)
    df = handle_missing(df)
    df = dedupe(df)
    
    #analyze data
    total = total_leads(df)
    c_rate = contact_rate(df)
    b_rate = booking_rate(df)
    c_by_source = conversion_by_source(df)
    
    print(f"total number of leads: {total}\n  contact rate: {c_rate:.2f}\n booking rate: {b_rate:.2f}\n conversion by source: {c_by_source}")
    
    conn, cur = connect(
        host='localhost',
        port='3306',
        user='root',
        password='',
        database='lead_gen'
    )
    
    insert_query = """
        INSERT INTO clean_leads
        (lead_id, handle, email, source, contacted, responded, booked)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    
    for _, row in df.iterrows():
        params = (
            str(uuid.uuid4()),
            row["handle"],
            row["email"],
            row["source"],
            bool(row["Contacted"]),
            bool(row["Responded"]),
            bool(row["Booked"])
        )
        execute_insert(conn, cur, insert_query, params)
        
    close_conn(conn)
    
    
if __name__ == "__main__":
    run_pipeline("raw_leads_dump.csv")