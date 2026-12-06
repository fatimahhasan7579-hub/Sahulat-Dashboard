from pathlib import Path

import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Sahulat | Service Dashboard",
    page_icon="🧾",
    layout="wide",
)

BASE_DIR = Path(__file__).resolve().parent


@st.cache_data
def load_data():
    files = {
        "Bookings": "bookings_cleaned.csv",
        "Customers": "customers_cleaned.csv",
        "Payments": "payments_cleaned.csv",
    }
    data = {}
    for label, filename in files.items():
        path = BASE_DIR / filename
        if not path.exists():
            raise FileNotFoundError(f"Required data file not found: {filename}")
        data[label] = pd.read_csv(path)
    return data


st.markdown(
    """
    <style>
    .stApp { background: #f5f7fb; }
    [data-testid="stMetric"] {
        background: white; border: 1px solid #e7ebf2;
        padding: 18px 20px; border-radius: 14px;
    }
    [data-testid="stSidebar"] { background: #102a43; }
    [data-testid="stSidebar"] * { color: #f4f7fb; }
    h1, h2, h3 { color: #102a43; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Sahulat Service Dashboard")
st.caption("Bookings, customers aur payments ka overview")

try:
    datasets = load_data()
except (FileNotFoundError, pd.errors.EmptyDataError) as error:
    st.error(f"Data load nahi ho saka: {error}")
    st.info("Teen cleaned CSV files app.py ke folder mein rakhein.")
    st.stop()

bookings = datasets["Bookings"].copy()
customers = datasets["Customers"].copy()
payments = datasets["Payments"].copy()

if "booked_at" in bookings:
    bookings["booked_at"] = pd.to_datetime(bookings["booked_at"], errors="coerce")
if "paid_at" in payments:
    payments["paid_at"] = pd.to_datetime(payments["paid_at"], errors="coerce")

st.sidebar.header("Dashboard filters")
filtered_bookings = bookings.copy()
if "status" in bookings:
    statuses = sorted(bookings["status"].dropna().astype(str).unique())
    selected_statuses = st.sidebar.multiselect("Booking status", statuses, default=statuses)
    filtered_bookings = filtered_bookings[
        filtered_bookings["status"].astype(str).isin(selected_statuses)
    ]
if "area" in bookings:
    areas = sorted(bookings["area"].dropna().astype(str).unique())
    selected_areas = st.sidebar.multiselect("Area", areas, default=areas)
    filtered_bookings = filtered_bookings[
        filtered_bookings["area"].astype(str).isin(selected_areas)
    ]

st.subheader("At a glance")
m1, m2, m3, m4 = st.columns(4)
m1.metric("Bookings", f"{len(filtered_bookings):,}")
m2.metric("Customers", f"{len(customers):,}")
amount_col = "amount_pkr"
total_payments = pd.to_numeric(payments.get(amount_col, pd.Series(dtype=float)), errors="coerce").sum()
m3.metric("Payment amount", f"PKR {total_payments:,.0f}")
fraud_count = (
    pd.to_numeric(payments["is_flagged_fraud"], errors="coerce").fillna(0).eq(1).sum()
    if "is_flagged_fraud" in payments
    else 0
)
m4.metric("Flagged payments", f"{fraud_count:,}")

left, right = st.columns(2)
with left:
    st.subheader("Bookings by status")
    if "status" in filtered_bookings and not filtered_bookings.empty:
        st.bar_chart(filtered_bookings["status"].value_counts(), color="#168c83")
    else:
        st.info("Selected filters ke liye booking data nahi hai.")

with right:
    st.subheader("Customers by city")
    if "city" in customers and not customers.empty:
        st.bar_chart(customers["city"].value_counts().head(10), color="#3b82a0")
    else:
        st.info("Customer city data available nahi hai.")

left, right = st.columns(2)
with left:
    st.subheader("Payments by method")
    if "method" in payments and not payments.empty:
        st.bar_chart(payments["method"].value_counts(), color="#e6a23c")
    else:
        st.info("Payment method data available nahi hai.")

with right:
    st.subheader("Booking value by area")
    if {"area", "quoted_price_pkr"}.issubset(filtered_bookings.columns):
        area_values = filtered_bookings.assign(
            quoted_price_pkr=pd.to_numeric(filtered_bookings["quoted_price_pkr"], errors="coerce")
        ).groupby("area")["quoted_price_pkr"].sum().sort_values(ascending=False).head(10)
        st.bar_chart(area_values, color="#7666b5")
    else:
        st.info("Booking area/value data available nahi hai.")

st.subheader("Booking records")
st.dataframe(filtered_bookings, use_container_width=True, hide_index=True)

with st.expander("Customer records"):
    st.dataframe(customers, use_container_width=True, hide_index=True)
with st.expander("Payment records"):
    st.dataframe(payments, use_container_width=True, hide_index=True)
