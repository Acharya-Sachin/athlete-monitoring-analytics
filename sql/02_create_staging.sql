-- Staging table for cleaned athlete wellness data
-- Grain: one record per athlete per date

CREATE TABLE IF NOT EXISTS staging.wellness (
    date DATE NOT NULL,
    player_name TEXT NOT NULL,
    readiness NUMERIC,
    sleep_duration NUMERIC,
    sleep_quality NUMERIC,
    fatigue NUMERIC,
    mood NUMERIC,
    soreness NUMERIC,
    stress NUMERIC,

    CONSTRAINT unique_athlete_day
        UNIQUE (player_name, date)
);

-- -- Bulk load cleaned wellness data into staging

-- COPY staging.wellness (
--     date,
--     player_name,
--     readiness,
--     sleep_duration,
--     sleep_quality,
--     fatigue,
--     mood,
--     soreness,
--     stress
-- )
-- FROM 'C:\Users\hp\DataAnalysis\athlete-monitoring-analytics\subjective\wellness\wellness_clean.csv'
-- WITH (
--     FORMAT CSV,
--     HEADER TRUE
-- );