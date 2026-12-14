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
    
