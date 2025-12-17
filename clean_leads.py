# clean_leads.py

# mormalize data
def normalize(df):
    drop_cols = ['Platform', 'Niche', 'Followers', 'EngagementRate', 'PostsPerWeek', 'ContactedAt', 'Notes']
    df.drop(columns = [c for c in drop_cols if c in df.columns], inplace=True, errors='ignore')
    return df

# standardize text fields
def standardize_text(df):
    df["source"] = df["Lead_Source"].str.lower().str.strip() 
    df["email"] = df["Email"].str.strip()
    df["handle"] = df["Handle"].str.strip()
    return df

# handle missing values
def handle_missing(df):
    df["email"] = df["email"].fillna("Unknown")
    df["handle"] = df["handle"].fillna("Unknown")
    return df

# remove duplicates
def dedupe(df):
    df = df.drop_duplicates(subset=["email", "handle"])
    return df


