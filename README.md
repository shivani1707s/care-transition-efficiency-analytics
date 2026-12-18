
# Care Transition Efficiency & Placement Outcome Analytics

An end-to-end Data Analytics and Machine Learning project focused on analyzing the Unaccompanied Alien Children (UAC) care transition pipeline using aggregate program reporting data.

## Project Overview

This project analyzes the different stages of the care transition pipeline, including:

- CBP apprehension and custody
- Transfers from CBP custody to HHS
- Children in HHS care
- Discharges from HHS care

The objective is to understand reported caseload patterns, examine intake and discharge activity, identify potential caseload pressure indicators, and evaluate predictive approaches using historical reporting data.

## Business Objectives

- Analyze trends in reported CBP and HHS caseloads.
- Examine intake, transfer, and discharge activity.
- Develop operational indicators for monitoring caseload changes.
- Identify periods of elevated caseload pressure.
- Evaluate machine learning models for predicting values at the next reported observation.
- Present findings through an interactive dashboard.

## Technologies Used

| Category         | Tools                       |
| ---------------- | --------------------------- |
| Programming      | Python                      |
| Data analysis    | Pandas, NumPy               |
| Visualization    | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn                |
| Model storage    | Joblib                      |
| Dashboard        | Streamlit                   |
| Development      | VS Code, Jupyter Notebook   |
| Version control  | Git, GitHub                 |

## Project Workflow

1. Data loading and inspection
2. Data cleaning and preprocessing
3. Exploratory Data Analysis
4. Feature engineering and KPI development
5. Bottleneck detection and caseload analysis
6. Machine learning forecasting experiments
7. Model evaluation and explainability
8. Interactive Streamlit dashboard
9. Final reporting and documentation

## Machine Learning

The project evaluates three approaches:

- Persistence Baseline
- Random Forest Regressor
- HistGradientBoosting Regressor

Prediction targets:

- Children in CBP custody
- Children in HHS care
- Children discharged from HHS care

Models are evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

The evaluation found that the persistence baseline outperformed the tested machine learning models across all three targets. This is reported as an analytical finding rather than claiming an improvement from machine learning.

## Interactive Dashboard

The Streamlit dashboard provides:

- Program overview KPI cards
- CBP and HHS caseload trends
- Intake, transfer, and discharge analysis
- Bottleneck and caseload pressure indicators
- Machine learning model comparisons
- Feature importance visualizations
- Date filtering
- Downloadable reports

## Project Structure

```text
Care Transition Analytics ML/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_Data_Cleaning.ipynb
│   ├── 02_Exploratory_Data_Analysis.ipynb
│   ├── 03_Feature_Engineering_KPIs.ipynb
│   ├── 04_Bottleneck_Detection.ipynb
│   ├── 05_Machine_Learning_Forecasting.ipynb
│   └── 06_Model_Evaluation_Explainability.ipynb
│
├── src/
├── models/
├── outputs/
│   ├── charts/
│   └── reports/
│
├── docs/
├── streamlit_app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/shivani1707s/care-transition-efficiency-analytics.git
```

### 2. Open the project

```bash
cd care-transition-efficiency-analytics
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Add the dataset

Place the authorized source CSV file inside:

```text
data/raw/
```

Run the notebooks in numerical order to generate the processed datasets and reports required by the dashboard.

### 7. Launch the dashboard

```bash
streamlit run streamlit_app.py
```

## Important Data Limitations

- The dataset contains aggregate reporting observations, not individual-level records.
- Reporting dates are not necessarily consecutive.
- Caseload counts represent reported stocks; intake, transfers, and discharges represent reported flows.
- The analysis does not establish individual processing durations, cohort reunification outcomes, or causal relationships.
- Flow sums across selected observations should not automatically be interpreted as complete calendar-period totals.
- Bottleneck pressure classifications are analytical indicators, not official program thresholds.
- Model predictions estimate values at the next reported observation, not guaranteed daily forecasts.

## Project Outcome

The project demonstrates an end-to-end workflow covering data preparation, exploratory analysis, KPI development, caseload pressure analysis, machine learning evaluation, model explainability, dashboard development, and documentation.

## Author

**Shivani Sonwane**

Data Science | Machine Learning | Python | Analytics

GitHub: [github.com/shivani1707s](https://github.com/shivani1707s)
