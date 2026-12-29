-- Builds clean_transactions from the Week 2 KHAGS patti CSV files.
-- Reads source CSVs without modifying them and records the source filename.

CREATE OR REPLACE TABLE clean_transactions AS
SELECT
    *,
    filename AS source_file
FROM read_csv_auto('C:/Users/prate/Downloads/KHAGS_apple_pattis_Dec25_Nov26/KHAGS_pattis_*.csv', header=true, union_by_name=true, filename=true);
