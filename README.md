# Household Energy Project

Predict next-hour electricity use from two earlier readings. Compare linear regression with
previous-hour and previous-day predictions. Use the existing selected dataset.

## Start work on your branch

Use Git Bash. Accept M1's GitHub invitation first.

### First time only

Clone the repository into a new folder, then open it:

```bash
git clone https://github.com/Fadhlallah-Almohammed/household-energy-prediction.git
cd household-energy-prediction
```

Get the data files from M1's shared Drive and place them in the folders listed below.

### At the start of each week

From the repository folder, get the latest main and create your weekly branch:

```bash
git switch main
git pull origin main
git switch -c m2-week-1
```

Replace `m2-week-1` with your member code and week, such as `m3-week-1` or `m2-week-2`.
Use a new name each week. Finish the previous branch's work before switching branches.
Work only on your assigned files. Your changes stay on your branch until M1 merges them.

### Submit on Saturday

Check your branch name and changed files:

```bash
git branch --show-current
git status --short
```

The branch name should be your weekly branch. Then save the commit and push that branch:

```bash
git add .
git commit -m "Complete M2 week 1 tasks"
git push -u origin HEAD
```

Change the commit message to your member and week. The push command uploads your current branch.

On GitHub:

1. Open **Pull requests > New pull request**.
2. Set **base** to `main` and **compare** to your weekly branch.
3. Use a title such as **M2 - Week 1: hourly data**.
4. List your completed task IDs and the locations of required output files.
5. Click **Create pull request** and tell M1 it is ready.

M1 reviews and merges the pull request. Members submit through their branches and do not merge into main.
The next week starts from the updated main again.

## Shared project Drive

M1 shares the Drive folder link with the team. The shared folder contains:

```text
Project Drive/
├── household_energy_drive_files.zip
├── data/processed/
├── results/
└── figures/
```

### Download the starting data once

1. Download `household_energy_drive_files.zip` from the shared Drive.
2. Extract it inside your LOCAL `household-energy-prediction` folder.
3. Check these files are present:

```text
household-energy-prediction/
└── data/
    ├── raw/
    │   ├── half_hour_readings_2013.csv
    │   ├── household_metadata.csv
    │   └── selected_household_ids.csv
    └── pilot/
        ├── half_hour_sample.csv
        └── hourly_sample.csv
```

The `data/` folder joins the one already in your clone. Avoid an extra ZIP-name folder
between the project folder and `data/`. The split files, notebooks and task plan come from GitHub.

### Get another member's output

Before running a task, download its required output files from the shared Drive.
Put each file in the same location inside your local project. For example:

`Drive/data/processed/hourly_readings.csv` -> `your-project/data/processed/hourly_readings.csv`

Generated CSVs and figures are ignored by Git, so `git pull` does not download them.

### Upload your Saturday outputs

- Prepared data and check/count CSVs -> shared Drive `data/processed/`.
- Predictions and error-score CSVs -> shared Drive `results/`.
- Charts and captions -> shared Drive `figures/`.
- Updated notebooks, report, slides and task checklist -> your GitHub branch and pull request.

Use the filenames in your task's Save/submit list. On Saturday, upload the required
generated files, open your pull request and add their shared file links or locations.
Working files can stay shared during the week so the next member can use them.

## Weekly tasks

Open plan/weekly_tasks.pdf and go to your member page.
Submit your saved work on Saturdays only: 7, 14, 21 and 28 November 2026.
Keep working files shared during the week so the next person can use them.
On Saturday, save your final weekly changes in the shared project or push them to GitHub,
tick the checklist and tell M1 they are ready. No separate weekly report or ZIP is needed.
M1 submits the project by the team target of 29 November, subject to instructor instructions.

## Open the notebooks

1. Use Python 3.11. From the project folder, run `python -m pip install -r requirements.txt`.
2. Run `jupyter lab` and open your notebook in its member folder.
3. Run cells from top to bottom. The project folder is two levels above the member folder.

### Sample workflow (Week 1)

Use the sample sections of the eight notebooks below. The M4 sample selects three homes from the full raw file.

| Member | Notebook | Input | Sample output |
|---|---|---|---|
| M2 | prepare_hourly_data.ipynb | data/pilot/half_hour_sample.csv | data/pilot/hourly_sample.csv |
| M3 | prepare_prediction_inputs.ipynb | data/pilot/hourly_sample.csv | data/processed/prediction_inputs_sample.csv |
| M3 | check_input_examples.ipynb | Invented examples | data/processed/input_examples.csv |
| M3 | check_five_rows.ipynb | Half-hour sample and saved sample inputs | data/processed/five_row_check.csv |
| M4 | predict_consumption.ipynb | data/raw/half_hour_readings_2013.csv | results/baseline_predictions_sample.csv |
| M4 | calculate_prediction_errors.ipynb | Saved sample predictions and score_columns.csv | results/baseline_scores_sample.csv |
| M5 | plot_consumption.ipynb | data/pilot/half_hour_sample.csv | Sample figures in figures/ |
| M5 | plot_daily_profile.ipynb | data/pilot/hourly_sample.csv | figures/daily_profile_sample.png |

Run the rows in this order. The input examples notebook needs no real data.
The five-row check needs the file saved by prepare_prediction_inputs.
The error notebook needs predictions saved by predict_consumption.
Generated files use fixed names and are replaced on another run. Keep important older runs in archive/.

## Data files

Members get the data from M1's shared storage; the ignore rules keep readings out of GitHub.

- data/raw/half_hour_readings_2013.csv: selected homes' half-hour readings.
- data/raw/household_metadata.csv: household descriptions and selection evidence.
- data/raw/selected_household_ids.csv: selected home IDs and source blocks.
- data/pilot/half_hour_sample.csv: the small starting sample.
- data/pilot/hourly_sample.csv: the sample converted into hours.
- data/household_split.csv: 300 individual home assignments, 240 development and 60 reserved.
- data/split_rules.json: the fixed home/date rules.

Source: Smart Meters in London, from London Datastore and the Kaggle copy:
https://www.kaggle.com/datasets/jeanmidev/smart-meters-in-london
Local names describe the files; source data and CSV column names have not changed.
Keep source attribution and original license information with the shared dataset package.

## Full-data workflow (Week 2 handoffs)

Place the project's raw and pilot files in the paths above. Use the committed household split and split rules. From each member folder, start a fresh kernel and run the existing notebooks in the sample table's order. Running all cells also produces the later validation outputs.

| Step | Notebook(s) | Input and output to check |
|---|---|---|
| 1. M2 prepares hours | `prepare_hourly_data.ipynb` | Read the raw readings and selected IDs. Open `data/processed/hourly_readings.csv`: 2,628,000 home-hours, including 18,655 missing kWh values. |
| 2. M3 builds and checks inputs | `prepare_prediction_inputs.ipynb`, then `check_input_examples.ipynb`, then `check_five_rows.ipynb` | Build from M2’s full hourly CSV and the development split. Open `data/processed/prediction_inputs.csv` and `prediction_input_counts.csv` in the same folder. Expect 1,392,091 TRAIN, 349,127 VALIDATION and 343,514 TEST input rows. The invented cases and raw lookups check time matching and gaps. |
| 3. M4 predicts and scores | `predict_consumption.ipynb`, then `calculate_prediction_errors.ipynb` | Read M3’s full inputs. The first notebook writes `results/validation_predictions.csv`; the second reads it and writes `results/validation_scores.csv`. Both Week 2 baselines score the same 349,127 home-hours. A full run adds the Week 3 regression row. |
| 4. M5 plots | `plot_consumption.ipynb`, then `plot_daily_profile.ipynb` | Read M2’s full hourly CSV and the development split for the three TRAIN charts in `figures/`. The Week 3 section also reads M4’s saved regression predictions, so run M4 first. |

To check a handoff, open the named output before starting the next notebook. If a cell fails, give its owner the notebook name, failing cell and error message. After the fix, rerun the producing notebook and its downstream readers.

## Final analysis and classification

Use the same prepared hourly file and prediction inputs as the forecasting workflow.

1. Open `notebooks/M3/summarize_energy_data.ipynb` from its member folder. It summarizes TRAIN attributes and checks high readings using a TRAIN-only upper IQR fence. It writes the `training_*.csv` evidence tables to `results/`.
2. Open `notebooks/M4/classify_high_usage.ipynb` from its member folder after the forecast prediction CSVs are available in `results/`. It verifies the input joins against those files, tunes logistic regression, a decision tree and a random forest on VALIDATION, and saves the selected settings and TEST results in `results/classification_*.csv`.
3. Open `notebooks/M5/plot_final_test_scores.ipynb` from its member folder to generate `figures/final_test_comparison.png` from the existing forecast scores.

The classification target uses the 75th percentile of complete TRAIN targets. The cutoff is 0.526 kWh in the saved run. High-use F1 selects settings on VALIDATION. The classifier table and the kWh forecast table describe different outcomes.

The added notebooks were verified with Python 3.12.16, pandas 2.2.3, NumPy 2.3.5, scikit-learn 1.8.0 and Matplotlib 3.10.8. The existing project requirements and forecasting results are retained.

## Evaluation rules

Use the fixed 240 development homes. TRAIN is Jan-Aug 2013, VALIDATION Sep-Oct and TEST Nov-Dec.
Fit only on TRAIN, make choices on VALIDATION and evaluate fixed methods on TEST once.
Score all methods on the same home/time rows. Keep missing readings distinct from measured zero.
Raw timestamps mark half-hour ends in UTC; hourly timestamps mark hour starts.

## GitHub files

Commit notebooks, setup instructions, plan, split files and score column descriptions.
Get the readings from shared storage and regenerate outputs locally. Current ignore rules exclude
raw/pilot readings, generated CSVs/figures, checkpoints and archive backups.
Keep final submission files in reports/ and slides/. Empty folders use .gitkeep.
