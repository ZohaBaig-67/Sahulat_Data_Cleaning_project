import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# -------------------- Page settings --------------------
st.set_page_config(
    page_title="Sahulat Data Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sahulat Data Cleaning Dashboard")
st.write("Explore the cleaned bookings, customers, and payments datasets.")

# -------------------- Load cleaned datasets --------------------
folder = Path(__file__).parent

bookings_file = folder / "bookings_cleaned (1).csv"
customers_file = folder / "customers_cleaned (1).csv"
payments_file = folder / "payments_cleaned.csv"

try:
    bookings = pd.read_csv(bookings_file)
    customers = pd.read_csv(customers_file)
    payments = pd.read_csv(payments_file)
except FileNotFoundError as error:
    st.error("A cleaned CSV file is missing. Keep all three CSV files in the same folder as app.py.")
    st.write("Missing file:", error.filename)
    st.stop()

# -------------------- Summary numbers --------------------
st.subheader("Dataset Overview")

col1, col2, col3 = st.columns(3)
col1.metric("Total Bookings", f"{len(bookings):,}")
col2.metric("Total Customers", f"{len(customers):,}")
col3.metric("Total Payments", f"{len(payments):,}")

# -------------------- Dataset tabs --------------------
bookings_tab, customers_tab, payments_tab = st.tabs(
    ["📅 Bookings", "👥 Customers", "💳 Payments"]
)

# ==================== BOOKINGS ====================
with bookings_tab:
    st.header("Bookings Analysis")
    st.write("Explore booking channels, booking statuses, and areas.")

    col1, col2 = st.columns(2)

    with col1:
        channel_counts = bookings["channel"].value_counts().reset_index()
        channel_counts.columns = ["Channel", "Bookings"]
        fig = px.pie(
            channel_counts,
            names="Channel",
            values="Bookings",
            title="Booking Channel Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)
        if not channel_counts.empty:
            st.caption(f"Insight: {channel_counts.iloc[0]['Channel']} is the most used booking channel.")

    with col2:
        status_counts = bookings["status"].value_counts().reset_index()
        status_counts.columns = ["Status", "Bookings"]
        fig = px.bar(
            status_counts,
            x="Status",
            y="Bookings",
            title="Booking Status Distribution",
            text="Bookings"
        )
        st.plotly_chart(fig, use_container_width=True)
        if not status_counts.empty:
            st.caption(f"Insight: {status_counts.iloc[0]['Status']} is the most common booking status.")

    area_counts = bookings["area"].value_counts().head(10).reset_index()
    area_counts.columns = ["Area", "Bookings"]
    fig = px.bar(
        area_counts,
        x="Bookings",
        y="Area",
        orientation="h",
        title="Top 10 Areas by Bookings",
        text="Bookings"
    )
    fig.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig, use_container_width=True)
    if not area_counts.empty:
        st.caption(f"Insight: {area_counts.iloc[0]['Area']} has the highest number of bookings.")

    with st.expander("View cleaned bookings data"):
        st.dataframe(bookings, use_container_width=True)

# ==================== CUSTOMERS ====================
with customers_tab:
    st.header("Customers Analysis")
    st.write("Explore customer gender, areas, and preferred languages.")

    col1, col2 = st.columns(2)

    with col1:
        gender_counts = customers["gender"].fillna("Unknown").value_counts().reset_index()
        gender_counts.columns = ["Gender", "Customers"]
        fig = px.pie(
            gender_counts,
            names="Gender",
            values="Customers",
            title="Customer Gender Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)
        if not gender_counts.empty:
            st.caption(f"Insight: {gender_counts.iloc[0]['Gender']} is the largest gender category in this dataset.")

    with col2:
        language_counts = customers["preferred_language"].fillna("Unknown").value_counts().reset_index()
        language_counts.columns = ["Language", "Customers"]
        fig = px.bar(
            language_counts,
            x="Language",
            y="Customers",
            title="Preferred Language Distribution",
            text="Customers"
        )
        st.plotly_chart(fig, use_container_width=True)
        if not language_counts.empty:
            st.caption(f"Insight: {language_counts.iloc[0]['Language']} is the most common preferred language.")

    area_counts = customers["area"].fillna("Unknown").value_counts().head(10).reset_index()
    area_counts.columns = ["Area", "Customers"]
    fig = px.bar(
        area_counts,
        x="Customers",
        y="Area",
        orientation="h",
        title="Top 10 Areas by Customers",
        text="Customers"
    )
    fig.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig, use_container_width=True)
    if not area_counts.empty:
        st.caption(f"Insight: {area_counts.iloc[0]['Area']} has the highest number of customers.")

    with st.expander("View cleaned customers data"):
        st.dataframe(customers, use_container_width=True)

# ==================== PAYMENTS ====================
with payments_tab:
    st.header("Payments Analysis")
    st.write("Explore payment methods, payment amounts, and fraud flags.")

    col1, col2 = st.columns(2)

    with col1:
        method_counts = payments["method"].fillna("Unknown").value_counts().reset_index()
        method_counts.columns = ["Payment Method", "Payments"]
        fig = px.pie(
            method_counts,
            names="Payment Method",
            values="Payments",
            title="Payment Method Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)
        if not method_counts.empty:
            st.caption(f"Insight: {method_counts.iloc[0]['Payment Method']} is the most used payment method.")

    with col2:
        fig = px.histogram(
            payments,
            x="amount_pkr",
            nbins=30,
            title="Payment Amount Distribution",
            labels={"amount_pkr": "Amount (PKR)"}
        )
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Insight: This chart shows how payment amounts are distributed across the dataset.")

    fraud_counts = payments["is_flagged_fraud"].fillna("Unknown").astype(str).value_counts().reset_index()
    fraud_counts.columns = ["Fraud Flag", "Payments"]
    fig = px.bar(
        fraud_counts,
        x="Fraud Flag",
        y="Payments",
        title="Payments by Fraud Flag",
        text="Payments"
    )
    st.plotly_chart(fig, use_container_width=True)
    if not fraud_counts.empty:
        st.caption("Insight: The chart compares payments marked with each fraud-flag value.")

    with st.expander("View cleaned payments data"):
        st.dataframe(payments, use_container_width=True)

# -------------------- Footer --------------------
st.divider()
st.caption("Sahulat | Data Cleaning and Exploratory Data Analysis Project")
