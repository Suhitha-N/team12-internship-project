# Quantity unit rule

Unit used for all quantities in the clean data: kilogram (kg), BRD requirement R5.

Other units found in the monthly files:
- Boxes (615 rows): 1 box = 24 kg (BRD rule 1)
- Crates (160 rows): 1 crate = 20 kg (BRD rule 1)
- Kg (780 rows): unchanged

No other units and no blank units were found. A row with an unknown unit is flagged and not guessed.

Code: the conversion is implemented in src/transform/units.py (function to_kg).
