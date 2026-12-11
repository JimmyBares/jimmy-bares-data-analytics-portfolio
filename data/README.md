# Cereal dataset notes

`cereal_data.csv` was converted from the user-provided `Cereal_Dataset.xlsx` workbook for this portfolio analysis. A subsequently uploaded CSV contains the same 77 cereal records and 16 fields. The Lab 1 instructions identify the exercise as Kaggle's "80 cereals" dataset, but did not include a direct dataset URL; that provenance has not been independently verified.

The value `-1` is used as a missing-value sentinel for some nutrition fields. The analysis excludes it rather than treating it as a measured value. The supplied `rating` field is analyzed as-is; it should not be interpreted as a medical or authoritative nutrition score.
