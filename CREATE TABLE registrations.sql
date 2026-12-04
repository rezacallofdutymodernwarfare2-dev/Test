CREATE TABLE registrations (
    id INT AUTO_INCREMENT,

    first_name VARCHAR(100) NOT NULL,

    last_name VARCHAR(100) NOT NULL,

    email VARCHAR(254) NOT NULL,

    CONSTRAINT pk_registrations
        PRIMARY KEY (id),

    CONSTRAINT uq_registrations_email
        UNIQUE (email),

    CONSTRAINT chk_first_name
        CHECK (CHAR_LENGTH(TRIM(first_name)) > 0),

    CONSTRAINT chk_last_name
        CHECK (CHAR_LENGTH(TRIM(last_name)) > 0)
);