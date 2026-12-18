# Project Report: Care Transition Efficiency & Placement Outcome Analytics

## 1. Introduction

This project examines aggregate reporting data from the Unaccompanied Alien Children (UAC) care transition pipeline. It focuses on reported intake, CBP custody, transfers to HHS, HHS care caseloads, and discharges.

## 2. Problem Statement

The care transition pipeline contains multiple stages. Understanding how reported caseloads and flows change across these stages can help identify patterns that deserve further operational review.

The project uses historical aggregate data to analyze these patterns and evaluate whether machine learning models can predict values at the next reported observation.

## 3. Project Objectives

- Clean and prepare the reporting dataset.
- Explore trends and patterns across pipeline stages.
- Develop descriptive operational KPIs.
- Examine changes in CBP and HHS caseloads.
- Identify periods of elevated caseload pressure.
- Evaluate forecasting approaches.
- Develop an interactive dashboard.

## 4. Dataset Description

Document the dataset source, download date, reporting period, row count, and column definitions here.

Main variables:

- Date
- Children apprehended and placed in CBP custody
- Children in CBP custody
- Children transferred out of CBP custody
- Children in HHS Care
- Children discharged from HHS Care

## 5. Data Cleaning and Preprocessing

Describe the removal of fully empty rows, date conversion, numeric conversion, missing-value inspection, sorting, and preparation of the processed dataset.

## 6. Exploratory Data Analysis

Include your findings and charts covering:

- CBP custody trends
- HHS care trends
- Intake, transfer, and discharge patterns
- Monthly reported activity
- Relationships between reported variables

## 7. Feature Engineering and KPI Development

Describe the date-based features, historical indicators, flow comparisons, caseload changes per elapsed calendar day, and rolling indicators.

Explain that the ratios are descriptive aggregate indicators and not individual-level conversion or success rates.

## 8. Bottleneck Detection

Explain the methodology used to classify caseload pressure using changes in reported caseloads and dataset-relative thresholds.

Include CBP and HHS pressure charts and the resulting alert summaries.

Clarify that these classifications are analytical indicators, not official program thresholds.

## 9. Machine Learning

Prediction targets:

- CBP custody
- HHS care
- HHS discharges

Models evaluated:

- Persistence Baseline
- Random Forest Regressor
- HistGradientBoosting Regressor

Describe historical lag features, chronological training/testing split, and the evaluation metrics.

## 10. Model Evaluation and Results

| Target                            | Model                | MAE    | RMSE    | R2     |
| --------------------------------- | -------------------- | ------ | ------- | ------ |
| Children discharged from HHS Care | Persistence Baseline | 5.576  | 7.589   | -0.442 |
| Children discharged from HHS Care | HistGradientBoosting | 8.806  | 11.615  | -2.378 |
| Children discharged from HHS Care | Random Forest        | 11.423 | 16.253  | -5.615 |
| Children in CBP custody           | Persistence Baseline | 8.118  | 10.762  | 0.173  |
| Children in CBP custody           | Random Forest        | 9.133  | 11.157  | 0.111  |
| Children in CBP custody           | HistGradientBoosting | 10.937 | 13.136  | -0.230 |
| Children in HHS Care              | Persistence Baseline | 10.388 | 14.171  | 0.993  |
| Children in HHS Care              | Random Forest        | 60.690 | 77.378  | 0.806  |
| Children in HHS Care              | HistGradientBoosting | 84.135 | 107.178 | 0.628  |

Discuss MAE, RMSE, and R².

State the observed finding: the persistence baseline outperformed the tested machine learning models for all three prediction targets.

## 11. Interactive Dashboard

Describe the Streamlit dashboard and include screenshots of:

- Program overview
- Caseload trends
- Pipeline flow analysis
- Bottleneck analysis
- Model evaluation
- Feature importance

## 12. Key Findings

Add findings supported by your actual notebook outputs. Do not invent numerical results or claim causal explanations.

## 13. Limitations

- Aggregate reporting data does not provide individual-level histories.
- Reporting dates are irregular.
- Exact individual processing durations cannot be calculated.
- The dataset does not establish cohort-level placement or reunification success.
- Observational patterns do not establish causation.
- The tested machine learning models did not outperform the persistence baseline.

## 14. Conclusion

The project demonstrates an end-to-end analytical workflow for studying reported caseloads and flows across the UAC care transition pipeline.

The results provide descriptive indicators and an interactive means of exploring historical reporting patterns. The machine learning evaluation also demonstrates the importance of comparing complex models with simple baselines.

## 15. Future Improvements

- Evaluate alternative forecasting approaches.
- Investigate additional authorized data sources.
- Improve validation using rolling-origin time-series evaluation.
- Test the dashboard with additional reporting periods.
- Add automated data-quality checks.
- Incorporate more detailed operational data if appropriately available.
