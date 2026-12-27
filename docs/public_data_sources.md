# Public market data: sources and downloads

- Source: Agmarknet (Government of India), Price and Arrival report
- Website: https://agmarknet.gov.in/daily-price-and-arrival-report
- Filters: Price/Arrivals Both; Commodity group Fruits; Commodity Apple; Variety All; Grade All
- Period requested: 01-12-2025 to 30-11-2026 (the same twelve months as the transaction files)
- Units: prices in Rs per quintal; arrivals in metric tonnes

The files are kept exactly as downloaded in data/public_raw/ on the project machines. They are not committed to Git (team rule 5). Public data is never edited by hand. Files were renamed only to add the download date.

## Files

| File | State and markets | Rows | Downloaded on | SHA-256 |
|---|---|---|---|---|
| Daily Price Arrival Report-01-12-2025 to 30-11-2026 for NCT of Delhi_downloaded-2026-12-16.xlsx | NCT of Delhi: APMC Azadpur, APMC Keshopur | 1,069 | 16-12-2026 | e8aacdc939e836faa7f776a9a7d5a2b195f6375a0eb25dc6dadbd2da4e666efe |
| Daily Price Arrival Report-01-12-2025 to 30-11-2026 for Himachal Pradesh_downloaded-2026-12-26.xlsx | Himachal Pradesh, Shimla district only (9 markets, including SMY Parala and SMY Bhattakufar) | 367 | 26-12-2026 | d9f519cc00bf6c98808f6879f8ef3cfd7cd0e1a7b6b6db29f9ff5ce029af2f35 |
| Daily Price Arrival Report-01-12-2025 to 30-11-2026 for Chandigarh_downloaded-2026-12-26.xlsx | Chandigarh (Grain/F&V) APMC | 136 | 26-12-2026 | 8db8d09b3fbd3e9bc2a190a20fa8866940651e182598ab6e863b9145777c2eb2 |

An all-districts Himachal Pradesh file (5,822 rows, 42 markets) was also downloaded. Its Shimla rows are identical to the Shimla file, so it is not used.

## Coverage of the client's markets

| Market (name in file) | Rows | Days with data | First and last day |
|---|---|---|---|
| APMC Azadpur | 863 | 287 | 01-12-2025 to 30-11-2026 |
| SMY Parala | 101 | 100 | 28-06-2026 to 17-10-2026 |
| SMY Bhattakufar | 85 | 85 | 28-06-2026 to 22-10-2026 |
| Chandigarh (Grain/F&V) APMC | 136 | 136 | 12-12-2025 to 28-11-2026 |

## Limits to remember

- Azadpur has prices in all twelve months. It has no Sunday data (52 Sundays) and 26 other missing days; the longest gap is 12 to 16 Nov 2026.
- Parala and Bhattakufar report only from late June to October. Sales to these markets outside that period have no public price, and the benchmark is marked Unmatched. Bhattakufar has only 14 days in September 2026.
- Chandigarh has 136 days, none in March or April 2026, and mostly the grade Medium. Days without a price are Unmatched. No other city is used as a substitute.
- Parala and Bhattakufar report the grade Grade A only, and the varieties Royal Delicious (both), Red June and Rich Red (Parala only). Azadpur reports Grade A and several varieties. Client varieties with no public match are listed as unmatched or compared with the closest variety agreed with the client.
- APMC Keshopur is in the Delhi file but is not a client market; it is filtered out in code.
- Possible typing errors are reported and not changed. In markets that are not the client's: Kharapather modal Rs 60,000 per quintal on 14 and 15 Sep 2026, and Parwanoo arrivals of 3,000 tonnes on 2 Aug 2026.
