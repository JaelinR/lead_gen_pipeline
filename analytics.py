# analytics.py

def total_leads(df):
    leads = len(df)
    return leads

 
def contact_rate(df):
    contacted = df['Contacted'].mean()
    return contacted


def booking_rate(df):
    booking = df['Booked'].mean()
    return booking
 
# conversion by source: instagram, website, referral, linkedin
def conversion_by_source(df):
    source_conv = df.groupby('Lead_Source')['Booked'].mean()
    return source_conv
