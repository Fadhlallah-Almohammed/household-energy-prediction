# CIS 517 household energy prediction

The final report is in `CIS517_Project_Report.pdf`. Its tables and figures use the 2013 household energy data from the project’s shared Drive.

## Run the notebooks

From the shared Drive archive `household_energy_drive_files.zip`, copy `half_hour_readings_2013.csv`, `household_metadata.csv`, and `selected_household_ids.csv` into `submission/data/raw/`.

Install the packages with Python 3.12 using `python -m pip install -r requirements.txt`. From this folder, run `jupyter lab`. Open `notebooks/submission/` and run all cells in each notebook in numerical order. Keep `project_io.py` beside the notebooks. It loads the shared files and applies the UTC date rules.

| Notebook | Work |
| --- | --- |
| `01_prepare_and_describe_data.ipynb` | Builds hourly readings and lagged inputs, summarizes the training data, and analyzes outliers. |
| `02_forecast_hourly_consumption.ipynb` | Fits linear regression and compares it with the previous-hour and previous-day baselines. |
| `03_classify_high_usage.ipynb` | Tunes logistic regression, a decision tree, and a random forest on validation data and scores them on test data. |
| `04_create_report_figures.ipynb` | Regenerates the five figures in the report. |

The notebooks regenerate the prepared data in `data/processed/`, the predictions and score tables in `results/`, and the charts in `figures/`. The fixed split files are included. The report figures and summary tables are also available before running the notebooks.

## Dataset source

The project uses a 2013 extract of *SmartMeter Energy Consumption Data in London Households*, published by UK Power Networks through the [London Datastore](https://data.london.gov.uk/dataset/smartmeter-energy-use-data-in-london-households) and also distributed as [Smart Meters in London](https://www.kaggle.com/datasets/jeanmidev/smart-meters-in-london).
