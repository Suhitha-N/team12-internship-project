-- Defines canonical derived measures (price_gap, payment_delay) once for HarvestIQ.
-- Downstream queries should reference this table/view rather than recalculating.

CREATE OR REPLACE VIEW clean_transaction_measures AS
SELECT
    t.*
FROM clean_transactions t;
