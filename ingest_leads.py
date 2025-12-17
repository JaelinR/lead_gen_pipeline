# ingest_leads.py
import pandas as pd
# pull leads from csv
def get_csv_leads(filepath):
    df = pd.read_csv(filepath)
    new_df = df.copy() 
    return new_df