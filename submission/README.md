# Household Energy Prediction: submission notebooks

Place the project's original half-hour data at `data/raw/half_hour_readings_2013.csv` (from the shared energy data bundle). The fixed CSV household split and JSON period rules are in `data/`. From the repository or extracted submission folder, install `requirements.txt`, start Jupyter, and run each notebook top to bottom in this order:

| Notebook | Output |
|---|---|
| 01_prepare_hourly_data | Hourly readings for the 300 selected London homes, including explicit missing hours |
| 02_build_prediction_inputs | Same-household 1-hour and 24-hour lags, split counts, and five exact-time checks |
| 03_train_and_evaluate | TRAIN-only regression fit, validation/test predictions, and MAE/RMSE for all three methods |
| 04_visualize_results | TRAIN consumption charts and validation/test prediction examples |

Generated files go to `submission/outputs/` and do not replace the team's files. The raw data and generated CSVs are not included. The same 240 development homes, calendar splits and model settings are used; the 60 reserved homes are excluded from modeling and scoring.

Data source: [SmartMeter Energy Consumption Data in London Households, London Datastore](https://data.london.gov.uk/dataset/smartmeter-energy-consumption-data-in-london-households-vqm0d).
