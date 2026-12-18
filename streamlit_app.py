
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Care Transition Analytics",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = (
    BASE_DIR / "data" / "processed" / "uac_feature_kpis.csv"
)

BOTTLENECK_FILE = (
    BASE_DIR / "data" / "processed" / "uac_bottleneck_analysis.csv"
)

REPORT_DIR = BASE_DIR / "outputs" / "reports"

MODEL_FILE = REPORT_DIR / "model_comparison.csv"
PREDICTION_FILE = REPORT_DIR / "test_predictions.csv"
IMPORTANCE_FILE = REPORT_DIR / "feature_importance.csv"


# --------------------------------------------------
# 2. COLUMN DEFINITIONS
# --------------------------------------------------

INTAKE = "Children apprehended and placed in CBP custody*"
CBP = "Children in CBP custody"
TRANSFER = "Children transferred out of CBP custody"
HHS = "Children in HHS Care"
DISCHARGE = "Children discharged from HHS Care"

FLOW_COLUMNS = [INTAKE, TRANSFER, DISCHARGE]

STOCK_COLUMNS = [CBP, HHS]
target_columns = [CBP, HHS, DISCHARGE]


# --------------------------------------------------
# 3. HELPER FUNCTIONS
# --------------------------------------------------

def load_csv(path, date_column=None):
    if not path.exists():
        return None

    data = pd.read_csv(path)

    if date_column and date_column in data.columns:
        data[date_column] = pd.to_datetime(
            data[date_column],
            errors="coerce"
        )

    return data


def format_number(value):
    if pd.isna(value):
        return "N/A"

    return f"{value:,.0f}"


def find_column(data, candidates):
    for candidate in candidates:
        if candidate in data.columns:
            return candidate

    return None


# --------------------------------------------------
# 4. LOAD DATA
# --------------------------------------------------

df = load_csv(DATA_FILE, "Date")

if df is None:
    st.error(
        "Dataset not found. Please check that "
        "data/processed/uac_features_kpis.csv exists."
    )
    st.stop()

required_columns = [
    "Date",
    INTAKE,
    CBP,
    TRANSFER,
    HHS,
    DISCHARGE
]

missing = [
    col for col in required_columns
    if col not in df.columns
]

if missing:
    st.error(f"Missing required columns: {missing}")
    st.stop()

df = df.dropna(subset=["Date"]).copy()
df = df.sort_values("Date").reset_index(drop=True)

for col in required_columns[1:]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

bottleneck_df = load_csv(BOTTLENECK_FILE, "Date")
model_df = load_csv(MODEL_FILE)
prediction_df = load_csv(PREDICTION_FILE, "Date")
importance_df = load_csv(IMPORTANCE_FILE)


# --------------------------------------------------
# 5. SIDEBAR
# --------------------------------------------------

st.sidebar.title("📊 Dashboard Controls")

st.sidebar.write("Select a reporting date range.")

min_date = df["Date"].min().date()
max_date = df["Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Reporting period",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(selected_dates, (tuple, list)):
    if len(selected_dates) == 2:
        start_date, end_date = selected_dates
    else:
        start_date, end_date = min_date, max_date
else:
    start_date = selected_dates
    end_date = selected_dates

filtered_df = df[
    (df["Date"].dt.date >= start_date) &
    (df["Date"].dt.date <= end_date)
].copy()

if filtered_df.empty:
    st.warning("No records are available for this date range.")
    st.stop()


# --------------------------------------------------
# 6. DASHBOARD HEADER
# --------------------------------------------------

st.title("Care Transition Efficiency & Placement Outcome Analytics")

st.markdown(
    """
    **Program pipeline analytics dashboard**

    Explore reported intake, CBP custody, transfers,
    HHS care, discharges, bottleneck indicators,
    and machine learning evaluation results.
    """
)

st.caption(
    f"Reporting period: {start_date} to {end_date}"
)


# --------------------------------------------------
# 7. KPI CARDS
# --------------------------------------------------

st.header("1. Program Overview")

latest = filtered_df.iloc[-1]

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Latest CBP Custody",
        format_number(latest[CBP])
    )

with col2:
    st.metric(
        "Latest HHS Care",
        format_number(latest[HHS])
    )

with col3:
    st.metric(
        "Latest Reported Intake",
        format_number(latest[INTAKE])
    )

with col4:
    st.metric(
        "Latest Reported Discharges",
        format_number(latest[DISCHARGE])
    )

st.caption(
    "Stock figures are reported caseloads. Flow figures are "
    "counts recorded at reporting observations. They should "
    "not be interpreted as complete daily or monthly totals."
)


# --------------------------------------------------
# 8. CASELOAD TREND ANALYSIS
# --------------------------------------------------

st.header("2. CBP and HHS Caseload Trends")

stock_long = filtered_df[
    ["Date", CBP, HHS]
].melt(
    id_vars="Date",
    var_name="Pipeline Stage",
    value_name="Reported Children"
)

fig_stock = px.line(
    stock_long,
    x="Date",
    y="Reported Children",
    color="Pipeline Stage",
    markers=True,
    title="Reported CBP Custody and HHS Care"
)

fig_stock.update_layout(
    xaxis_title="Reporting Date",
    yaxis_title="Number of Children",
    legend_title="Pipeline Stage"
)

st.plotly_chart(fig_stock)

st.markdown(
    """
    **Interpretation:** These lines show the reported caseload
    at each stage. They are snapshots, not individual waiting
    times or processing durations.
    """
)


# --------------------------------------------------
# 9. INTAKE, TRANSFER AND DISCHARGE ANALYSIS
# --------------------------------------------------

st.header("3. Pipeline Flow Analysis")

flow_long = filtered_df[
    ["Date", INTAKE, TRANSFER, DISCHARGE]
].melt(
    id_vars="Date",
    var_name="Activity",
    value_name="Reported Count"
)

fig_flow = px.line(
    flow_long,
    x="Date",
    y="Reported Count",
    color="Activity",
    markers=True,
    title="Intake, Transfers and Discharges"
)

st.plotly_chart(fig_flow)

flow_summary = filtered_df[FLOW_COLUMNS].sum(
    min_count=1
).reset_index()

flow_summary.columns = [
    "Activity",
    "Sum of Reported Observations"
]

st.subheader("Reported Flow Totals")

st.dataframe(flow_summary)

st.caption(
    "These sums cover the selected reported observations only. "
    "They are not necessarily complete calendar-period totals."
)


# --------------------------------------------------
# 10. BOTTLENECK ANALYSIS
# --------------------------------------------------

st.header("4. Bottleneck and Caseload Pressure Analysis")

if bottleneck_df is not None:

    if "Date" in bottleneck_df.columns:

        bottleneck_filtered = bottleneck_df[
            (bottleneck_df["Date"].dt.date >= start_date) &
            (bottleneck_df["Date"].dt.date <= end_date)
        ].copy()

        pressure_candidates = [
            "CBP_Pressure_Level",
            "CBP_Bottleneck_Level",
            "CBP_Pressure",
            "CBP_Bottleneck_Status"
        ]

        hhs_candidates = [
            "HHS_Pressure_Level",
            "HHS_Bottleneck_Level",
            "HHS_Pressure",
            "HHS_Bottleneck_Status"
        ]

        cbp_pressure = find_column(
            bottleneck_filtered,
            pressure_candidates
        )

        hhs_pressure = find_column(
            bottleneck_filtered,
            hhs_candidates
        )

        if cbp_pressure or hhs_pressure:

            pressure_columns = [
                col for col in [cbp_pressure, hhs_pressure]
                if col is not None
            ]

            st.subheader("Reported Pressure Classification")

            st.dataframe(
                bottleneck_filtered[
                    ["Date"] + pressure_columns
                ].tail(20)
            )

        else:
            st.info(
                "No recognized pressure classification columns "
                "were found in the bottleneck file."
            )

        change_columns = [
            col for col in [
                "CBP_30D_Change_Avg",
                "HHS_30D_Change_Avg"
            ]
            if col in bottleneck_filtered.columns
        ]

        if change_columns:

            change_long = bottleneck_filtered[
                ["Date"] + change_columns
            ].melt(
                id_vars="Date",
                var_name="Caseload Indicator",
                value_name="Average Change per Calendar Day"
            )

            fig_pressure = px.line(
                change_long,
                x="Date",
                y="Average Change per Calendar Day",
                color="Caseload Indicator",
                markers=True,
                title="Rolling Caseload Change Indicators"
            )

            st.plotly_chart(fig_pressure)

        else:
            st.info(
                "Rolling caseload change columns were not found."
            )

    else:
        st.warning(
            "The bottleneck analysis file does not contain Date."
        )

else:
    st.info(
        "Bottleneck analysis file not found. Complete Step 7 "
        "and save its output to data/processed."
    )


# --------------------------------------------------
# 11. MACHINE LEARNING MODEL RESULTS
# --------------------------------------------------

st.header("5. Machine Learning Evaluation")

if model_df is not None:

    required_model_columns = [
        "Target",
        "Model",
        "MAE",
        "RMSE",
        "R2"
    ]

    if all(
        col in model_df.columns
        for col in required_model_columns
    ):

        st.subheader("Model Performance Comparison")

        st.dataframe(model_df.round(3))

        fig_model = px.bar(
            model_df,
            x="Target",
            y="MAE",
            color="Model",
            barmode="group",
            title="Model Comparison - Mean Absolute Error"
        )

        st.plotly_chart(fig_model)

        st.caption(
            "Lower MAE indicates better performance. "
            "The persistence baseline should be included "
            "when interpreting model results."
        )

    else:
        st.warning(
            "Model comparison file has unexpected columns."
        )

else:
    st.info(
        "Model comparison report not found. Complete Step 8."
    )


# --------------------------------------------------
# 12. FEATURE IMPORTANCE
# --------------------------------------------------

st.header("6. Model Explainability")

if importance_df is not None:

    expected_columns = [
        "Target",
        "Model",
        "Feature",
        "Importance_Mean"
    ]

    if all(
        col in importance_df.columns
        for col in expected_columns
    ):

        target_options = importance_df["Target"].unique().tolist()

        selected_target = st.selectbox(
            "Select prediction target",
            target_options
        )

        selected_importance = importance_df[
            importance_df["Target"] == selected_target
        ].copy()

        model_options = selected_importance[
            "Model"
        ].unique().tolist()

        selected_model = st.selectbox(
            "Select machine learning model",
            model_options
        )

        selected_importance = selected_importance[
            selected_importance["Model"] == selected_model
        ].nlargest(10, "Importance_Mean")

        fig_importance = px.bar(
            selected_importance.sort_values(
                "Importance_Mean"
            ),
            x="Importance_Mean",
            y="Feature",
            orientation="h",
            title="Top 10 Permutation Importance Features"
        )

        st.plotly_chart(fig_importance)

        st.caption(
            "Importance is model-specific and does not establish "
            "causation. Negative values can occur."
        )

    else:
        st.warning(
            "Feature importance file has unexpected columns."
        )

else:
    st.info(
        "Feature importance report not found. Complete Step 9."
    )


# --------------------------------------------------
# 13. TEST PREDICTIONS
# --------------------------------------------------

st.header("7. Actual vs Predicted Values")

if prediction_df is not None:

    if "Date" in prediction_df.columns:

        prediction_filtered = prediction_df[
            (prediction_df["Date"].dt.date >= start_date) &
            (prediction_df["Date"].dt.date <= end_date)
        ].copy()

        prediction_columns = [
            col for col in prediction_filtered.columns
            if "Prediction" in col
        ]

        if prediction_columns:

            selected_prediction = st.selectbox(
                "Select prediction series",
                prediction_columns
            )

            actual_column = None

            for target in target_columns:
                if target in prediction_filtered.columns:
                    safe_name = (
                        target.replace("*", "")
                        .replace(" ", "_")
                        .replace("(", "")
                        .replace(")", "")
                    )

                    if selected_prediction.startswith(safe_name):
                        actual_column = target
                        break

            if actual_column:

                fig_prediction = px.line(
                    prediction_filtered,
                    x="Date",
                    y=[actual_column, selected_prediction],
                    title="Actual vs Predicted"
                )

                st.plotly_chart(fig_prediction)

            else:
                st.info(
                    "Could not match this prediction column "
                    "to an actual target column."
                )

        else:
            st.info("No prediction columns found.")

    else:
        st.warning(
            "Prediction file does not contain Date."
        )

else:
    st.info("Test prediction file not found.")


# --------------------------------------------------
# 14. DOWNLOAD REPORTS
# --------------------------------------------------

st.header("8. Download Reports")

download_files = [
    ("Model Comparison", MODEL_FILE),
    ("Test Predictions", PREDICTION_FILE),
    ("Feature Importance", IMPORTANCE_FILE)
]

for label, path in download_files:

    if path.exists():

        with open(path, "rb") as file:
            st.download_button(
                label=f"Download {label}",
                data=file.read(),
                file_name=path.name,
                mime="text/csv"
            )

st.download_button(
    label="Download Filtered Dataset",
    data=filtered_df.to_csv(index=False).encode("utf-8"),
    file_name="filtered_care_transition_data.csv",
    mime="text/csv"
)


# --------------------------------------------------
# 15. FOOTER
# --------------------------------------------------

st.markdown("---")

st.markdown(
    """
    **Care Transition Efficiency & Placement Outcome Analytics**

    End-to-end data analytics and machine learning project.

    Note: The dashboard presents aggregate reporting data.
    Its indicators should not be interpreted as individual-level
    processing times, cohort outcomes, or causal effects.
    """
)
