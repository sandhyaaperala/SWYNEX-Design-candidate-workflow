
CREATE TABLE Applications (
    application_id VARCHAR(30) PRIMARY KEY,
    role VARCHAR(30) NOT NULL,
    status VARCHAR(20) NOT NULL,
    submitted_date VARCHAR(50),
    reviewer_role VARCHAR(30),

    CHECK (status IN ('pending', 'open', 'closed'))
);
