import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page Configuration
st.set_page_config(page_title="Nassau Profitability Dashboard", layout="wide")

# Title
st.title("🍬 Nassau Candy Distributor Dashboard")
st.subheader("Product Line Profitability & Margin Analysis")

# Sidebar Filter
st.sidebar.header("Filter Data")

# File Upload
uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

# Main Condition
if uploaded_file is not None:

    # Read Dataset
    df = pd.read_csv(uploaded_file)

    st.success("Dataset Uploaded Successfully")

    # Sidebar Filter
    division = st.sidebar.selectbox(
        "Select Division",
        df["Division"].unique()
    )

    # Filtered Data
    filtered_df = df[df["Division"] == division]

    # Dataset Preview
    st.write("## Dataset Preview")
    st.dataframe(filtered_df.head())

    # Dataset Shape
    st.write("## Dataset Shape")
    st.write(filtered_df.shape)

    # KPIs
    total_sales = filtered_df["Sales"].sum()
    total_profit = filtered_df["Gross Profit"].sum()
    total_units = filtered_df["Units"].sum()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Sales", f"${total_sales:,.2f}")
    col2.metric("Total Profit", f"${total_profit:,.2f}")
    col3.metric("Total Units Sold", f"{total_units:,}")

    # -------------------------------
    # Sales by Region
    # -------------------------------

    st.write("## Sales by Region")

    sales_region = filtered_df.groupby("Region")["Sales"].sum()

    fig1, ax1 = plt.subplots()

    sales_region.plot(kind="bar", ax=ax1)

    plt.xticks(rotation=45)

    st.pyplot(fig1)

    # -------------------------------
    # Profit by Division
    # -------------------------------

    st.write("## Profit by Division")

    profit_division = df.groupby("Division")["Gross Profit"].sum()

    fig2, ax2 = plt.subplots()

    profit_division.plot(kind="bar", ax=ax2)

    plt.xticks(rotation=45)

    st.pyplot(fig2)

    # -------------------------------
    # Profit by Product
    # -------------------------------

    st.write("## Top 10 Products by Profit")

    product_profit = (
        filtered_df.groupby("Product Name")["Gross Profit"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    fig3, ax3 = plt.subplots(figsize=(10, 5))

    product_profit.plot(kind="bar", ax=ax3)

    plt.xticks(rotation=75)

    st.pyplot(fig3)

    # -------------------------------
    # Cost vs Sales Scatter Plot
    # -------------------------------

    st.write("## Cost vs Sales Analysis")

    fig4, ax4 = plt.subplots()

    ax4.scatter(filtered_df["Cost"], filtered_df["Sales"])

    ax4.set_xlabel("Cost")

    ax4.set_ylabel("Sales")

    st.pyplot(fig4)

    # -------------------------------
    # Monthly Sales Trend
    # -------------------------------

    st.write("## Monthly Sales Trend")

    filtered_df["Order Date"] = pd.to_datetime(filtered_df["Order Date"], dayfirst=True)

    monthly_sales = (
        filtered_df.groupby(filtered_df["Order Date"].dt.month)["Sales"]
        .sum()
    )

    fig5, ax5 = plt.subplots()

    monthly_sales.plot(kind="line", marker="o", ax=ax5)

    ax5.set_xlabel("Month")

    ax5.set_ylabel("Sales")

    st.pyplot(fig5)

else:
    st.warning("Please upload a CSV file.")