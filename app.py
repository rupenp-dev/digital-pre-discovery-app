import streamlit as st
import pandas as pd

# Load the Excel file
excel_file = "Digital Pre-Discovery Template NICE Enablement 2025.xlsx"
xls = pd.ExcelFile(excel_file)

# Get all sheet names
sheet_names = xls.sheet_names

# Load all sheets into a dictionary
dataframes = {sheet: xls.parse(sheet) for sheet in sheet_names}

# Set up the app layout
st.set_page_config(page_title="Digital Pre-Discovery App", layout="wide")
st.title("📊 Digital Pre-Discovery Template - NICE Enablement 2025")

# Sidebar navigation
selected_sheet = st.sidebar.selectbox("Select Section", sheet_names)

# Display form for selected sheet
st.header(f"📝 {selected_sheet} Form")
df = dataframes[selected_sheet]

with st.form(key=f"{selected_sheet}_form"):
    inputs = {}
    for col in df.columns:
        inputs[col] = st.text_input(f"{col}", value="")
    submitted = st.form_submit_button("Submit")
    if submitted:
        st.success("Form submitted successfully!")
        st.write("Submitted Data:", inputs)

# Dashboard summary from 'Metrics' sheet
if 'Metrics' in dataframes:
    st.header("📈 Dashboard Summary")
    metrics_df = dataframes['Metrics']
    summary_data = {}

    for col in metrics_df.columns:
        if pd.api.types.is_numeric_dtype(metrics_df[col]):
            summary_data[col] = metrics_df[col].mean()

    if summary_data:
        st.subheader("Average Metrics")
        for metric, value in summary_data.items():
            st.metric(label=metric, value=f"{value:.2f}")

# Export functionality
st.sidebar.header("📤 Export Options")
if st.sidebar.button("Export All Sheets to CSV"):
    for sheet, df in dataframes.items():
        df.to_csv(f"{sheet}.csv", index=False)
    st.sidebar.success("All sheets exported as CSV files.")

# Footer
st.markdown("---")
st.caption("Prototype web app generated from Excel template. © NICE Enablement 2025")
