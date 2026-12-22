CREATE TABLE IF NOT EXISTS production_lines (
    id INT AUTO_INCREMENT PRIMARY KEY,
    code VARCHAR(10) UNIQUE NOT NULL
);
CREATE TABLE IF NOT EXISTS stations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    line_id INT NOT NULL,
    number INT NOT NULL,
    name VARCHAR(100) NULL,
    UNIQUE KEY uq_line_station (line_id, number),
    FOREIGN KEY (line_id) REFERENCES production_lines(id) ON DELETE CASCADE
);
    
CREATE TABLE If NOT EXISTS alarm_codes (
    id INT AUTO_INCREMENT PRIMARY KEY,

    station_id INT NOT NULL,

    code VARCHAR(64) NOT NULL,

    general_alarm_id INT NOT NULL,

    station_description TEXT NULL,

    advice TEXT NULL,

    photo_path VARCHAR(512) NULL,

    photo_uploaded_at TIMESTAMP NULL DEFAULT NULL,

    created_at TIMESTAMP NOT NULL
        DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_alarm_code
        CHECK (CHAR_LENGTH(TRIM(code)) > 0),

    CONSTRAINT uq_station_code
        UNIQUE (station_id, code),

    INDEX ix_code_lookup (code),

    FOREIGN KEY (station_id)
        REFERENCES stations(id)
        ON DELETE RESTRICT,

    FOREIGN KEY (general_alarm_id)
        REFERENCES general_alarms(id)
        ON DELETE RESTRICT

) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;