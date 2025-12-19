# Lead Generation Data Pipeline

## Overview
End-to-end data pipeline that ingests raw lead data, cleans and normalizes it,
computes key funnel metrics, and stores results in MySQL for downstream analytics
and ML modeling.

## Architecture
**CSV** -> **Pandas Cleaning** -> **Analytics** -> **MySQL**

## Data Flow
1. Ingest raw CSV leads
2. Normalize and clean fields (email, handle, source)
3. Remove duplicates
4. Compute funnel metrics (contact, booking, conversion)
5. Persist cleaned leads to MySQL

## Tech Stack
- **Languages:** python
- **Data Processing:** Pandas
- **Database:** MySQL
- **DevOps:** Docker

## How to Run (Local) 
```bash
python main.py raw_leads_dump.csv
```

## How to Run (Docker)
```bash
docker-compose up --build
```

## Outputs
- Console analytics: contact rate, booking rate, conversion by source
- Cleaned leads stored in MySQL