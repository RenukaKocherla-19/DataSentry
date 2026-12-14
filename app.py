import re
from io import BytesIO

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st


# ---------------------------------------------------------
# PAGE SETUP
# ---------------------------------------------------------
st.set_page_config(
    page_title="DataSentry | Smart Data Quality Checker",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Navy blue visual theme
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    :root {
        --navy: #071B3A;
        --navy-2: #0B2854;
        --blue: #1677E8;
        --blue-light: #EAF3FF;
        --ink: #10264A;
        --muted: #657895;
        --line: #DCE6F3;
    }

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: linear-gradient(135deg, #F4F8FF 0%, #EAF1FC 100%);
        color: var(--ink);
    }

    [data-testid="stHeader"] {
        background: rgba(244, 248, 255, 0.88);
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #061A38 0%, #0B2D60 72%, #061A38 100%);
        border-right: 1px solid #173D70;
    }
    [data-testid="stSidebar"] * {
        color: #F3F7FF !important;
    }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #C9D9F2 !important;
    }

    .brand-mark {
        width: 58px;
        height: 58px;
        border-radius: 18px;
        background: linear-gradient(145deg, #35B7FF, #1267D5);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 29px;
        margin: 8px auto 12px auto;
        box-shadow: 0 10px 28px rgba(0, 111, 235, .30);
    }
    .brand-name {
        text-align: center;
        color: white;
        font-size: 25px;
        font-weight: 800;
        letter-spacing: -0.8px;
        margin-bottom: 2px;
    }
    .brand-caption {
        text-align: center;
        color: #BBD0EE !important;
        font-size: 11px;
        margin-bottom: 28px;
    }
    .sidebar-note {
        margin-top: 42px;
        padding: 16px 12px;
        border: 1px solid rgba(179, 211, 255, .18);
        border-radius: 15px;
        background: rgba(255,255,255,.06);
        text-align: center;
        color: #D9E8FF !important;
        font-size: 12px;
        line-height: 1.6;
    }

    .topline {
        display: flex;
        justify-content: flex-end;
        align-items: center;
        color: #1B426F;
        font-size: 13px;
        font-weight: 600;
        margin: 2px 4px 14px 0;
    }
    .status-dot {
        display: inline-block;
        width: 9px;
        height: 9px;
        border-radius: 50%;
        background: #19B981;
        margin-right: 8px;
        box-shadow: 0 0 0 4px rgba(25,185,129,.12);
    }

    .hero {
        background: linear-gradient(112deg, #061A38 0%, #0B3470 68%, #1268C9 100%);
        border-radius: 22px;
        padding: 30px 34px;
        color: white;
        box-shadow: 0 14px 32px rgba(7, 35, 77, .16);
        margin-bottom: 22px;
        border: 1px solid rgba(255,255,255,.12);
    }
    .hero-kicker {
        color: #8CCBFF;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1.7px;
        text-transform: uppercase;
        margin-bottom: 10px;
    }
    .hero h1 {
        color: white;
        font-size: clamp(27px, 3vw, 39px);
        line-height: 1.15;
        margin: 0 0 10px 0;
        font-weight: 800;
        letter-spacing: -1.2px;
    }
    .hero p {
        color: #DCEBFF;
        font-size: 15px;
        margin: 0;
        max-width: 720px;
        line-height: 1.65;
    }
    .hero-chip {
        display: inline-block;
        margin-top: 18px;
        background: rgba(255,255,255,.12);
        border: 1px solid rgba(255,255,255,.22);
        border-radius: 999px;
        padding: 7px 13px;
        color: #EAF5FF;
        font-size: 12px;
        font-weight: 600;
    }

    .section-heading {
        color: #0A2854;
        font-size: 21px;
        font-weight: 800;
        letter-spacing: -.5px;
        margin: 18px 0 12px 0;
    }
    .section-subtitle {
        color: #6A7F9D;
        font-size: 13px;
        margin-top: -7px;
        margin-bottom: 14px;
    }

    [data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #DCE7F5;
        border-radius: 16px;
        padding: 17px 18px;
        box-shadow: 0 5px 16px rgba(20, 57, 105, .045);
    }
    [data-testid="stMetricLabel"] {
        color: #617895 !important;
        font-size: 12px !important;
        font-weight: 600 !important;
    }
    [data-testid="stMetricValue"] {
        color: #0B2B59 !important;
        font-weight: 800 !important;
    }

    .panel {
        background: #FFFFFF;
        border: 1px solid #DCE7F5;
        border-radius: 17px;
        padding: 18px 20px;
        box-shadow: 0 5px 18px rgba(20, 57, 105, .045);
        margin-bottom: 14px;
    }
    .panel-title {
        color: #102F5D;
        font-weight: 750;
        font-size: 15px;
        margin-bottom: 4px;
    }
    .panel-hint {
        color: #72849E;
        font-size: 12px;
    }

    .stButton > button, .stDownloadButton > button {
        background: linear-gradient(100deg, #1677E8, #0756B8);
        color: white !important;
        border: 0;
        border-radius: 11px;
        padding: 10px 18px;
        font-weight: 700;
        box-shadow: 0 6px 15px rgba(22,119,232,.18);
    }
    .stButton > button:hover, .stDownloadButton > button:hover {
        background: linear-gradient(100deg, #0D66D0, #064A9F);
        border: 0;
        color: white !important;
    }
    [data-testid="stFileUploader"] {
        background: #FFFFFF;
        border: 1px dashed #8CB8EB;
        border-radius: 15px;
        padding: 12px;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid #DCE6F3;
        border-radius: 12px;
        overflow: hidden;
    }
    div[data-testid="stExpander"] {
        background: #FFFFFF;
        border: 1px solid #DCE6F3;
        border-radius: 12px;
    }
    .footer {
        border-top: 1px solid #D8E3F1;
        margin-top: 28px;
        padding-top: 15px;
        color: #6B7F9A;
        font-size: 11px;
        text-align: center;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------
with st.sidebar:
    st.markdown('<div class="brand-mark">⌕</div>', unsafe_allow_html=True)
    st.markdown('<div class="brand-name">DataSentry</div>', unsafe_allow_html=True)
    st.markdown('<div class="brand-caption">SMART DATA QUALITY CHECKER</div>', unsafe_allow_html=True)

    page = st.radio(
        "NAVIGATION",
        ["Home", "Dashboard", "Data Analysis", "About"],
        label_visibility="visible",
    )

    st.markdown(
        """
        <div class="sidebar-note">
            <div style="font-size:25px;margin-bottom:7px;">🛡️</div>
            <b>Better Data.<br>Smarter Decisions.</b><br>
            <span style="opacity:.8">Find issues before they affect your insights.</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# VALIDATION AND ANALYSIS FUNCTIONS
# ---------------------------------------------------------
def is_valid_email(value):
    """Return True when a non-empty value has a basic email-like format."""
    if pd.isna(value):
        return False

    email = str(value).strip()
    pattern = r"^[\w.+-]+@[\w-]+(?:\.[\w-]+)+$"
    return bool(re.fullmatch(pattern, email))


def find_email_issues(data):
    """Check a column named Email, if it exists."""
    email_columns = [
        column for column in data.columns
        if str(column).strip().lower() == "email"
    ]

    if not email_columns:
        return pd.Series(False, index=data.index)

    email_column = email_columns[0]
    non_empty = data[email_column].notna()
    return non_empty & ~data[email_column].apply(is_valid_email)


def find_age_issues(data):
    """Check an Age column, if it exists, using the demo rule 0 to 120."""
    age_columns = [
        column for column in data.columns
        if str(column).strip().lower() == "age"
    ]

    if not age_columns:
        return pd.Series(False, index=data.index)

    age_column = age_columns[0]
    age_values = pd.to_numeric(data[age_column], errors="coerce")
    return age_values.notna() & ((age_values < 0) | (age_values > 120))


def find_numeric_outliers(data):
    """Find IQR outliers in numeric columns; return row indexes and column names."""
    outlier_details = {}

    numeric_columns = data.select_dtypes(include="number").columns
    for column in numeric_columns:
        values = data[column].dropna()

        if len(values) < 4:
            continue

        q1 = values.quantile(0.25)
        q3 = values.quantile(0.75)
        iqr = q3 - q1

        if iqr == 0:
            continue

        lower_limit = q1 - 1.5 * iqr
        upper_limit = q3 + 1.5 * iqr
        flagged_indexes = data.index[
            data[column].notna()
            & ((data[column] < lower_limit) | (data[column] > upper_limit))
        ].tolist()

        if flagged_indexes:
            outlier_details[column] = {
                "indexes": flagged_indexes,
                "lower_limit": lower_limit,
                "upper_limit": upper_limit,
            }

    return outlier_details


# ---------------------------------------------------------
# HEADER AND FILE UPLOAD
# ---------------------------------------------------------
st.markdown(
    '<div class="topline"><span class="status-dot"></span>Data workspace ready</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
        <div class="hero-kicker">DATA QUALITY WORKSPACE</div>
        <h1>Make your data cleaner,<br>smarter and more reliable.</h1>
        <p>Upload a CSV file and DataSentry will inspect it for missing values,
        duplicate records, invalid email formats, age issues and unusual numeric values.</p>
        <div class="hero-chip">✦ Simple checks · Clear insights · Safer exports</div>
    </div>
    """,
    unsafe_allow_html=True,
)

upload_col, info_col = st.columns([1.35, 1], gap="large")
with upload_col:
    st.markdown('<div class="section-heading">Upload your dataset</div>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader(
        "Choose a CSV file",
        type=["csv"],
        help="Select a .csv file from your computer.",
    )
with info_col:
    st.markdown('<div class="section-heading">What we check</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="panel">
            <div class="panel-title">🧩 Missing values & duplicates</div>
            <div class="panel-hint">Find blank cells and repeated records.</div>
            <hr style="border:0;border-top:1px solid #E7EEF7;margin:11px 0">
            <div class="panel-title">✉️ Email & age validation</div>
            <div class="panel-hint">Identify malformed email formats and ages outside 0–120.</div>
            <hr style="border:0;border-top:1px solid #E7EEF7;margin:11px 0">
            <div class="panel-title">📊 Numeric outliers</div>
            <div class="panel-hint">Flag unusual numeric values using the IQR method.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------
if uploaded_file is None:
    st.info("No file uploaded yet. You can try the sample file included with this project.")
    sample_path = "data/sample_data.csv"
    try:
        sample_data = pd.read_csv(sample_path)
        st.markdown('<div class="section-heading">Sample dataset preview</div>', unsafe_allow_html=True)
        st.dataframe(sample_data, use_container_width=True, hide_index=True)
    except FileNotFoundError:
        st.warning("Add data/sample_data.csv to the project folder to show the sample preview.")

    st.markdown(
        '<div class="footer">🔒 DataSentry · Smart Data Quality Checker</div>',
        unsafe_allow_html=True,
    )
    st.stop()

try:
    data = pd.read_csv(uploaded_file)
except Exception as error:
    st.error(
        f"Could not read this file as a CSV. Please check the file and try again. Details: {error}"
    )
    st.stop()

if data.empty:
    st.warning("The uploaded CSV does not contain any data rows.")
    st.stop()

if len(data.columns) == 0:
    st.warning("The uploaded CSV does not contain any columns.")
    st.stop()


# ---------------------------------------------------------
# RUN ALL CHECKS
# ---------------------------------------------------------
missing_by_column = data.isna().sum()
duplicate_count = int(data.duplicated().sum())
email_issue_mask = find_email_issues(data)
age_issue_mask = find_age_issues(data)
outlier_details = find_numeric_outliers(data)

total_missing = int(missing_by_column.sum())
invalid_email_count = int(email_issue_mask.sum())
invalid_age_count = int(age_issue_mask.sum())
outlier_count = sum(len(details["indexes"]) for details in outlier_details.values())

issue_summary = pd.Series({
    "Missing cells": total_missing,
    "Duplicate rows": duplicate_count,
    "Invalid emails": invalid_email_count,
    "Invalid ages": invalid_age_count,
    "Outlier flags": outlier_count,
})
total_issue_flags = int(issue_summary.sum())
quality_score = max(0, round(100 * (1 - total_issue_flags / max(1, len(data) * len(data.columns)))))


# ---------------------------------------------------------
# NAVIGATION CONTENT
# ---------------------------------------------------------
if page in ["Home", "Dashboard"]:
    st.markdown('<div class="section-heading">Dashboard overview</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">A quick snapshot of the uploaded dataset and its quality.</div>',
        unsafe_allow_html=True,
    )

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total records", f"{len(data):,}", help="Number of rows in your CSV file.")
    m2.metric("Total columns", f"{len(data.columns):,}", help="Number of columns in your CSV file.")
    m3.metric("Issues detected", f"{total_issue_flags:,}", help="Sum of the detected issue flags.")
    m4.metric("Quality indicator", f"{quality_score}%", help="Simple indicator based on issue flags relative to dataset cells.")

    st.markdown('<div class="section-heading">Dataset preview</div>', unsafe_allow_html=True)
    st.dataframe(data.head(100), use_container_width=True, hide_index=True)

if page in ["Dashboard", "Data Analysis"]:
    st.markdown('<div class="section-heading">Data quality analysis</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Review each check below. Flagged records are shown so you can decide what to correct.</div>',
        unsafe_allow_html=True,
    )

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Missing cells", f"{total_missing:,}")
    c2.metric("Duplicate rows", f"{duplicate_count:,}")
    c3.metric("Invalid emails", f"{invalid_email_count:,}")
    c4.metric("Outlier flags", f"{outlier_count:,}")

    left, right = st.columns([1, 1], gap="large")
    with left:
        st.markdown('<div class="panel-title">Missing values by column</div>', unsafe_allow_html=True)
        missing_report = missing_by_column[missing_by_column > 0].rename("Missing values").to_frame()
        if missing_report.empty:
            st.success("No missing values found.")
        else:
            st.dataframe(missing_report, use_container_width=True)

        st.markdown('<div class="panel-title" style="margin-top:20px">Duplicate records</div>', unsafe_allow_html=True)
        if duplicate_count == 0:
            st.success("No exact duplicate rows found.")
        else:
            st.caption(f"{duplicate_count} duplicate row(s) detected. These are repeated rows after their first occurrence.")
            st.dataframe(data.loc[data.duplicated(keep=False)], use_container_width=True, hide_index=True)

    with right:
        st.markdown('<div class="panel-title">Invalid email records</div>', unsafe_allow_html=True)
        email_columns_exist = any(str(c).strip().lower() == "email" for c in data.columns)
        if not email_columns_exist:
            st.caption("No column named Email was found, so email validation was skipped.")
        elif invalid_email_count == 0:
            st.success("No invalid non-empty email formats found.")
        else:
            st.dataframe(data.loc[email_issue_mask], use_container_width=True, hide_index=True)

        st.markdown('<div class="panel-title" style="margin-top:20px">Age validation</div>', unsafe_allow_html=True)
        age_columns_exist = any(str(c).strip().lower() == "age" for c in data.columns)
        if not age_columns_exist:
            st.caption("No column named Age was found, so the demo age rule was skipped.")
        elif invalid_age_count == 0:
            st.success("No ages outside the demo range (0–120) were found.")
        else:
            st.dataframe(data.loc[age_issue_mask], use_container_width=True, hide_index=True)

    st.markdown('<div class="section-heading">Potential numeric outliers</div>', unsafe_allow_html=True)
    if not outlier_details:
        st.caption("No potential outliers were flagged in the numeric columns.")
    else:
        outlier_rows = []
        for column, details in outlier_details.items():
            outlier_rows.append({
                "Column": column,
                "Flagged values": len(details["indexes"]),
                "Lower limit": round(details["lower_limit"], 2),
                "Upper limit": round(details["upper_limit"], 2),
            })
        st.dataframe(pd.DataFrame(outlier_rows), use_container_width=True, hide_index=True)

        for column, details in outlier_details.items():
            with st.expander(f"View flagged values in {column}"):
                st.dataframe(data.loc[details["indexes"], [column]], use_container_width=True, hide_index=True)

    st.markdown('<div class="section-heading">Visual summary</div>', unsafe_allow_html=True)
    chart_data = issue_summary[issue_summary > 0]

    if chart_data.empty:
        st.success("Great! No issues were detected by the checks that apply to this dataset.")
    else:
        fig, ax = plt.subplots(figsize=(10, 3.8))
        fig.patch.set_facecolor("#FFFFFF")
        ax.set_facecolor("#FFFFFF")
        bars = ax.bar(
            chart_data.index,
            chart_data.values,
            color=["#2385E8", "#19A7A1", "#F0A43A", "#E56C79", "#8065C8"][:len(chart_data)],
            width=0.58,
        )
        ax.set_ylabel("Number of flags", color="#526987")
        ax.set_title("Data quality issues detected", color="#102F5D", fontsize=13, fontweight="bold", pad=14)
        ax.tick_params(axis="x", rotation=18, labelcolor="#526987")
        ax.tick_params(axis="y", labelcolor="#526987")
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["left", "bottom"]].set_color("#DCE6F3")
        ax.grid(axis="y", linestyle="--", alpha=.22)
        ax.set_axisbelow(True)
        for bar in bars:
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height(),
                f"{int(bar.get_height())}",
                ha="center",
                va="bottom",
                color="#17365F",
                fontsize=10,
                fontweight="bold",
            )
        plt.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

if page == "About":
    st.markdown('<div class="section-heading">About DataSentry</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="panel">
            <div class="panel-title" style="font-size:19px">Smart Data Quality Checker</div>
            <p style="color:#657895;line-height:1.7">
                DataSentry is a Python-based CSV inspection tool. It helps users find common
                data-quality problems before using a dataset for analysis or reporting.
            </p>
            <b style="color:#17365F">Technology used</b>
            <p style="color:#657895">Python · Pandas · Streamlit · Matplotlib · Regular Expressions</p>
            <b style="color:#17365F">Checks included</b>
            <ul style="color:#657895;line-height:1.8">
                <li>Missing-value detection</li>
                <li>Exact duplicate-row detection</li>
                <li>Basic email-format validation</li>
                <li>Age validation using a demo range of 0–120</li>
                <li>Numeric outlier detection using the IQR method</li>
                <li>CSV export with an option to remove exact duplicates</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# EXPORT DATA
# ---------------------------------------------------------
st.markdown('<div class="section-heading">Export processed data</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-subtitle">Choose whether to remove exact duplicate rows before downloading. Other flagged values are kept for manual review.</div>',
    unsafe_allow_html=True,
)

remove_duplicates = st.checkbox(
    "Remove exact duplicate rows from the exported file",
    value=True,
)
export_data = data.drop_duplicates() if remove_duplicates else data.copy()

csv_bytes = export_data.to_csv(index=False).encode("utf-8")
st.download_button(
    label="⬇ Download processed CSV",
    data=csv_bytes,
    file_name="datasentry_processed.csv",
    mime="text/csv",
)

st.caption(
    "Note: Email checks validate format only, not whether an email inbox exists. "
    "Outliers are unusual values, not automatically errors. Age limits are demo rules."
)

st.markdown(
    '<div class="footer">🛡️ DataSentry · Trusted checks for cleaner data</div>',
    unsafe_allow_html=True,
)
