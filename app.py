
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page settings
st.set_page_config(
    page_title="Tamil Nadu Weather Dashboard",
    page_icon="🌦️",
    layout="wide"
)

# Title
st.title("🌦️ Tamil Nadu Weather Forecasting Dashboard")
st.write("Weather Data Analysis - 2022 to 2025")

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("output/cleaned_weather.csv")
    df["date"] = pd.to_datetime(df["date"])
    return df

try:
    df = load_data()

    # Sidebar filters
    st.sidebar.header("Filter Weather Data")

    city_list = ["All"] + sorted(df["city"].dropna().unique().tolist())
    selected_city = st.sidebar.selectbox("Select City", city_list)

    if selected_city != "All":
        df = df[df["city"] == selected_city]

    min_date = df["date"].min().date()
    max_date = df["date"].max().date()

    selected_dates = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
        start_date, end_date = selected_dates
        df = df[
            (df["date"].dt.date >= start_date) &
            (df["date"].dt.date <= end_date)
        ]

    if df.empty:
        st.warning("No data available for the selected filters.")
        st.stop()

    # Metrics
    st.header("📊 Weather Summary")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Average Temperature",
        f"{df['temperature'].mean():.1f} °C"
    )

    col2.metric(
        "Average Humidity",
        f"{df['humidity'].mean():.1f}%"
    )

    col3.metric(
        "Total Rainfall",
        f"{df['rainfall'].sum():.1f} mm"
    )

    col4.metric(
        "Total Records",
        len(df)
    )

    # Temperature trend
    st.header("🌡️ Temperature Analysis")

    daily_temp = df.groupby("date")["temperature"].mean()

    fig, ax = plt.subplots(figsize=(12, 4))
    ax.plot(daily_temp.index, daily_temp.values)
    ax.set_title("Daily Average Temperature")
    ax.set_xlabel("Date")
    ax.set_ylabel("Temperature (°C)")
    ax.grid(True)
    st.pyplot(fig)
    plt.close(fig)

    # City temperature comparison
    st.header("🏙️ City Temperature Comparison")

    city_temp = df.groupby("city")["temperature"].mean()

    fig, ax = plt.subplots(figsize=(8, 4))
    city_temp.plot(kind="bar", ax=ax)
    ax.set_ylabel("Temperature (°C)")
    ax.set_title("Average Temperature by City")
    st.pyplot(fig)
    plt.close(fig)

    # Rainfall analysis
    st.header("🌧️ Rainfall Analysis")

    city_rain = df.groupby("city")["rainfall"].mean()

    fig, ax = plt.subplots(figsize=(8, 4))
    city_rain.plot(kind="bar", ax=ax)
    ax.set_ylabel("Rainfall (mm)")
    ax.set_title("Average Rainfall by City")
    st.pyplot(fig)
    plt.close(fig)

    # Monthly temperature
    st.header("📅 Monthly Temperature Analysis")

    monthly_temp = df.groupby("month")["temperature"].mean()

    fig, ax = plt.subplots(figsize=(10, 4))
    monthly_temp.plot(kind="bar", ax=ax)
    ax.set_ylabel("Temperature (°C)")
    ax.set_title("Monthly Average Temperature")
    st.pyplot(fig)
    plt.close(fig)

    # Humidity analysis
    st.header("💧 Humidity Analysis")

    fig, ax = plt.subplots(figsize=(8, 4))
    sns.histplot(df["humidity"], bins=20, kde=True, ax=ax)
    ax.set_title("Humidity Distribution")
    ax.set_xlabel("Humidity (%)")
    st.pyplot(fig)
    plt.close(fig)

    # Rain tomorrow
    st.header("☔ Rain Tomorrow Analysis")

    rain_counts = df["rain_tomorrow"].value_counts()

    st.bar_chart(rain_counts)

    # Correlation heatmap
    st.header("📈 Weather Correlation")

    numeric_df = df.select_dtypes(include="number")
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.heatmap(
        numeric_df.corr(),
        annot=True,
        cmap="coolwarm",
        ax=ax
    )
    st.pyplot(fig)
    plt.close(fig)

    # Dataset
    st.header("📋 Weather Dataset")
    st.dataframe(df, use_container_width=True)

    st.success("Weather Dashboard Loaded Successfully!")

except FileNotFoundError:
    st.error("Dataset not found. Check output/cleaned_weather.csv.")
except Exception as e:
    st.error(f"Error: {e}")
