CREATE TABLE settings(
    id SERIAL PRIMARY KEY,
    global_timer INT NULL
);

INSERT INTO settings(global_timer) VALUES (NULL);

CREATE TABLE users(
    id BIGINT PRIMARY KEY,
    username TEXT,
    nickname TEXT,
    total_points INT DEFAULT 0
);

CREATE TABLE questions(
    id SERIAL PRIMARY KEY,
    text TEXT NOT NULL,
    options JSONB NOT NULL,
    correct_option INT NOT NULL,
    specific_timer INT NULL
);

CREATE TABLE logs(
    id SERIAL PRIMARY KEY,
    user_id BIGINT REFERENCES users(id),
    question_id INT REFERENCES questions(id),
    is_correct BOOLEAN,
    time_taken INT,
    timestamp TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_users_points ON users(total_points DESC);
CREATE INDEX idx_logs_user ON logs(user_id);
CREATE INDEX idx_logs_user_time ON logs(user_id,timestamp DESC);