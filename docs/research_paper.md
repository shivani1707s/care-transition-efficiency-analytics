
# Care Transition Efficiency & Placement Outcome Analytics

**Research Paper**

**Project Domain:** Data Science, Machine Learning and Public-Sector Analytics

## Abstract

This project, titled *Care Transition Efficiency & Placement Outcome Analytics*, examines aggregate reporting data associated with the Unaccompanied Alien Children (UAC) program. The study focuses on understanding movement across different stages of the care transition pipeline, including apprehension and CBP custody, transfer to HHS care, and discharge from HHS care.

The project applies data cleaning, exploratory data analysis (EDA), feature engineering, key performance indicator (KPI) development, bottleneck detection, and machine learning forecasting techniques. An interactive Streamlit dashboard is also developed to support data exploration and reporting.

Three forecasting targets are evaluated: children in CBP custody, children in HHS care, and children discharged from HHS care. Persistence baseline, Random Forest Regressor, and HistGradientBoosting Regressor models are compared. The persistence baseline performs best for all three targets in the evaluated test period.

The project demonstrates how aggregate program reporting data can be transformed into analytical indicators that support operational monitoring and evidence-informed decision-making. Its findings should be interpreted within the limitations of the reporting data.

## 1. Introduction

Large-scale care transition programs involve multiple operational stages, departments, and responsibilities. Monitoring the movement of individuals through these stages requires reliable data and clear performance indicators.

The UAC program involves a transition process that includes CBP custody, transfer to HHS care, and eventual discharge from HHS care. Understanding the changes in caseloads and reported movements across these stages can help stakeholders identify areas that may require further operational attention.

This project uses data analytics and machine learning techniques to study the available aggregate reporting observations and develop an interactive analytical dashboard.

## 2. Problem Statement

The availability of aggregate reporting data does not automatically provide a clear understanding of operational trends, caseload pressure, or changes in reported program activity.

The project addresses the following questions:

- How do CBP and HHS caseloads change over time?
- How do reported intake, transfer, and discharge figures vary?
- What indicators can help identify potential pipeline pressure?
- Can historical reporting observations support forecasting of future reported values?
- How can the findings be presented through an accessible dashboard?

## 3. Research Objectives

1. Clean and prepare the available program reporting dataset.
2. Analyze trends in reported caseloads and program flows.
3. Develop KPIs to monitor changes across the care transition pipeline.
4. Identify observations associated with potential CBP and HHS caseload pressure.
5. Evaluate machine learning models for forecasting selected program indicators.
6. Develop an interactive Streamlit dashboard.
7. Present findings and recommendations in an accessible format.

## 4. Dataset Description

The project uses the dataset named `HHS_Unaccompanied_Alien_Children_Program.csv`.

The dataset contains the following variables:

| Variable                                       | Description              |
| ---------------------------------------------- | ------------------------ |
| Date                                           | Reporting date           |
| Children apprehended and placed in CBP custody | Reported intake count    |
| Children in CBP custody                        | Reported CBP caseload    |
| Children transferred out of CBP custody        | Reported transfer count  |
| Children in HHS Care                           | Reported HHS caseload    |
| Children discharged from HHS Care              | Reported discharge count |

The dataset contains aggregate reporting observations rather than individual-level records.

The variables represent two different types of measures:

- **Caseload stocks:** Children in CBP custody and children in HHS care.
- **Program flows:** Apprehensions and placements, transfers, and discharges.

This distinction is important when interpreting the analytical results.

## 5. Research Methodology

The project follows an end-to-end data analytics workflow:

1. Data collection and loading.
2. Data inspection and cleaning.
3. Exploratory data analysis.
4. Feature engineering.
5. KPI development.
6. Bottleneck detection.
7. Machine learning model development.
8. Model evaluation and explainability.
9. Streamlit dashboard development.

Python was used as the primary programming language.

## 6. Data Cleaning and Preprocessing

The raw dataset was inspected for missing values, empty rows, incorrect data types, and duplicate reporting dates.

The preprocessing workflow included:

- Removing completely empty rows.
- Converting the Date column into datetime format.
- Converting numeric columns into appropriate numeric data types.
- Handling comma-separated numeric values.
- Sorting observations chronologically.
- Saving the cleaned dataset for further analysis.

The processed data was saved as `uac_cleaned.csv`.

## 7. Exploratory Data Analysis

Exploratory Data Analysis was performed to understand the distribution, variation, and trends of the reported program indicators.

The analysis included:

- Descriptive statistical analysis.
- CBP custody trend analysis.
- HHS care trend analysis.
- Intake, transfer, and discharge analysis.
- Monthly aggregation of observed flow values.
- Weekday and weekend comparisons.
- Correlation analysis.
- Identification of unusually high and low observations.

## 8. Feature Engineering and KPI Development

Additional features and indicators were developed to support operational analysis.

### 8.1 Date-based features

- Year
- Month
- Month name
- Quarter
- Day
- Day of week
- Weekend indicator
- Days since last report

### 8.2 Transfer Efficiency Ratio

Calculated as:

Transfer Efficiency Ratio = (Reported transfers out of CBP custody / Reported children in CBP custody) × 100

This is an observation-level comparative indicator, not an individual transfer probability.

### 8.3 Discharge Effectiveness Index

Calculated as:

Discharge Effectiveness Index = (Reported HHS discharges / Reported children in HHS care) × 100

This indicator compares reported discharges with the reported HHS caseload. It does not measure individual placement success.

### 8.4 Pipeline Throughput Rate

Calculated as:

Pipeline Throughput Rate = (Reported HHS discharges / Reported intake) × 100

This is a comparative indicator between reported flows, not a cohort-based conversion rate.

### 8.5 Flow balance indicators

The project also calculates:

- CBP Net Flow Balance = Intake − Transfers
- HHS Net Flow Balance = Transfers − Discharges
- Pipeline Net Flow Balance = Intake − Discharges

These indicators compare reported flows at an observation level.

### 8.6 Caseload change indicators

Changes in CBP and HHS caseloads are calculated between consecutive observations and normalized by the elapsed calendar days between reporting dates.

Rolling averages are also calculated to help identify broader patterns.

### 8.7 Outcome Stability Score

A custom indicator based on the rolling coefficient of variation of the Discharge Effectiveness Index was developed.

The score is calculated as:

Outcome Stability Score = 100 / (1 + Rolling Coefficient of Variation)

This is an exploratory consistency indicator developed for this project. It is not an official government performance or quality measure.

## 9. Bottleneck Detection and Pipeline Analysis

The bottleneck analysis examines changes in reported CBP and HHS caseloads.

The process includes:

- Calculating changes between reporting observations.
- Normalizing changes by elapsed calendar days.
- Applying rolling averages.
- Identifying relatively high positive caseload changes.
- Classifying observations as Normal, Moderate, or High pressure.

The thresholds are based on the distribution of positive changes within the available dataset.

Three consecutive high-pressure observations are also identified as a sustained high-pressure signal. Since reporting observations may be separated by different numbers of calendar days, this refers to consecutive reports rather than continuous daily pressure.

These classifications are exploratory analytical signals and should not be treated as official operational thresholds.

## 10. Machine Learning Approach

Machine learning was used to evaluate whether historical reporting observations could help forecast selected future reported values.

### 10.1 Prediction targets

Three targets were selected:

1. Children in CBP custody.
2. Children in HHS care.
3. Children discharged from HHS care.

### 10.2 Feature selection

The model features included:

- Numeric date features.
- Previous reporting gap.
- Lagged historical values.
- Previous three-report averages.

Historical features were shifted to avoid using the current target value as an input.

### 10.3 Models evaluated

The following models were compared:

- Persistence baseline.
- Random Forest Regressor.
- HistGradientBoosting Regressor.

### 10.4 Training and testing

The observations were split chronologically into training and testing sets using an 80:20 split.

The data were not randomly shuffled, preserving the time order of the reporting observations.

The models were evaluated using:

- Mean Absolute Error (MAE).
- Root Mean Squared Error (RMSE).
- R-squared (R²).

Predictions refer to the next reported observation, not a specific future calendar day.

## 11. Model Evaluation and Results

The model comparison produced the following results for the persistence baseline:

| Prediction target |   MAE |  RMSE |    R² |
| ----------------- | ----: | ----: | -----: |
| CBP custody       |  8.12 | 10.76 |  0.174 |
| HHS care          | 10.39 | 14.17 |  0.994 |
| HHS discharges    |  5.58 |  7.59 | -0.442 |

The persistence baseline outperformed the tested Random Forest and HistGradientBoosting models for all three targets.

### Interpretation

The results indicate that the tested machine learning models did not provide an improvement over simply using the previous reported value as the prediction.

The high R² for HHS care indicates strong performance on that particular test set, while the negative R² for HHS discharges indicates that the baseline predictions were worse than predicting the test-set mean under the R² metric.

These results highlight the importance of evaluating machine learning models against simple baselines rather than assuming that more complex models are automatically better.

## 12. Model Explainability

The project includes prediction error analysis, residual visualization, and permutation feature importance.

These methods help explore model behavior and identify which input features are associated with changes in model predictions.

Feature importance results are model-specific and do not establish causal relationships between operational factors and program outcomes.

Because the machine learning models did not outperform the persistence baseline, these explainability results should be treated as exploratory rather than evidence of predictive superiority.

## 13. Interactive Streamlit Dashboard

An interactive dashboard was developed using Streamlit and Plotly.

The dashboard provides:

- Program overview indicators.
- CBP custody trend visualizations.
- HHS care trend visualizations.
- Intake, transfer, and discharge analysis.
- Bottleneck pressure indicators.
- Model performance comparison.
- Feature importance visualizations.
- Actual versus predicted comparisons.
- Date filtering.
- Downloadable analytical reports and processed data.

The dashboard provides a single interface for exploring the project's analytical results.

## 14. Key Findings

The project produced several important analytical findings:

1. Aggregate reporting data can be transformed into useful operational monitoring indicators.
2. Caseload stocks and program flows must be interpreted separately.
3. Reporting gaps need to be considered when comparing changes over time.
4. Relative caseload pressure indicators can help highlight observations that may deserve further review.
5. The persistence baseline outperformed the tested machine learning models for all three prediction targets.
6. Interactive visualizations make the analytical results easier to explore and communicate.

## 15. Recommendations for Government Stakeholders

Based on the analytical framework and its limitations, the following recommendations are proposed:

- Monitor CBP and HHS caseload trends regularly.
- Review observations showing unusually high positive caseload changes.
- Examine intake, transfer, and discharge indicators together rather than relying on a single metric.
- Improve reporting consistency to support more reliable time-series analysis.
- Evaluate simple forecasting baselines before adopting more complex machine learning models.
- Integrate additional operational data where legally and appropriately available.
- Use dashboard indicators as decision-support information alongside operational expertise and verified program records.

These recommendations are analytical suggestions, not findings that a particular operational intervention will produce a specific outcome.

## 16. Limitations

The project has several limitations:

1. The dataset contains aggregate observations rather than individual-level records.
2. Reporting dates are not necessarily consecutive or equally spaced.
3. Aggregate figures cannot establish individual processing durations.
4. The analysis cannot establish individual reunification or placement success.
5. Same-observation flow ratios are not cohort conversion rates.
6. Relative bottleneck thresholds are dataset-derived and are not official government standards.
7. The machine learning models did not outperform the persistence baseline.
8. The available variables may not capture all operational factors influencing the care transition pipeline.

These limitations should be considered when interpreting the results or using the dashboard.

## 17. Conclusion

The Care Transition Efficiency & Placement Outcome Analytics project demonstrates an end-to-end approach to analyzing aggregate care transition reporting data.

Through data cleaning, exploratory analysis, feature engineering, KPI development, bottleneck detection, machine learning evaluation, and dashboard development, the project creates a structured analytical framework for examining reported program activity.

The model evaluation demonstrates that a simple persistence baseline performed better than the tested machine learning models for the selected prediction targets. This finding reinforces the importance of transparent evaluation and appropriate model selection.

The final dashboard and analytical outputs can support exploration, monitoring, and evidence-informed discussion, while recognizing that aggregate reporting data cannot answer individual-level outcome questions.

## 18. Future Scope

Potential future improvements include:

- Incorporating additional verified operational datasets.
- Improving reporting frequency and consistency.
- Evaluating forecasting approaches designed for irregular time-series data.
- Conducting more detailed sensitivity analysis.
- Developing automated reporting and monitoring.
- Expanding dashboard filters and stakeholder-focused views.
- Validating analytical indicators with relevant program experts.

## 19. References

1. UAC Program reporting dataset: [drive.google.com/file/d/1xZo782T4EfnkC0BmCwJTb0DZYYHoOXKm/view](https://drive.google.com/file/d/1xZo782T4EfnkC0BmCwJTb0DZYYHoOXKm/view)
2. Python documentation: https://docs.python.org/3/
3. Pandas documentation: https://pandas.pydata.org/docs/
4. Scikit-learn documentation: https://scikit-learn.org/stable/
5. Streamlit documentation: https://docs.streamlit.io/
6. Plotly documentation: https://plotly.com/python/

---

**Author:** Shivani S. Sonwane

**Project:** Care Transition Efficiency & Placement Outcome Analytics

**Technology Stack:** Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly, Scikit-learn, Streamlit, Joblib
