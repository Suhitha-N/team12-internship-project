-- Placeholder/staging SQL for Agmarknet market prices in DuckDB.
-- Keeps the Week 3 SQL build order deterministic until market CSVs are merged.

CREATE OR REPLACE TABLE clean_market_prices AS
SELECT
    CAST(NULL AS VARCHAR) AS market_name,
    CAST(NULL AS DATE) AS price_date,
    CAST(NULL AS DOUBLE) AS modal_price
WHERE FALSE;
