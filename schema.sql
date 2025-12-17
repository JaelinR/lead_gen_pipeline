'schema.sql'
create TABLE raw_leads (
    lead_id CHAR(36) PRIMARY KEY,
    handle VARCHAR(256) NOT NULL,
    email VARCHAR(256),
    source VARCHAR(256) NOT NULL,
    niche VARCHAR(256) NOT NULL,
    platform VARCHAR(256) NOT NULL,
    contacted BOOLEAN NOT NULL,
    responded BOOLEAN NOT NULL,
    booked BOOLEAN NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

create TABLE clean_leads (
    lead_id CHAR(36) PRIMARY KEY,
    handle VARCHAR(256) NOT NULL,
    email VARCHAR(256) NOT NULL,
    source VARCHAR(256) NOT NULL,
    contacted BOOLEAN NOT NULL,
    responded BOOLEAN NOT NULL,
    booked BOOLEAN NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);