import os
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="Automotive Data Pipeline Dashboard",
    layout="wide"
)

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://saikumarchintala@localhost:5432/automotive_db"
)

st.markdown("""
<style>
.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

.metric-card {
    background-color: #f7f9fc;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #e6eaf0;
    text-align: center;
    min-height: 120px;
}

.metric-highlight-blue {
    background: linear-gradient(135deg, #3b82f6, #2563eb);
    padding: 18px;
    border-radius: 14px;
    text-align: center;
    min-height: 120px;
}

.metric-highlight-purple {
    background: linear-gradient(135deg, #8b5cf6, #7c3aed);
    padding: 18px;
    border-radius: 14px;
    text-align: center;
    min-height: 120px;
}

.metric-highlight-green {
    background: linear-gradient(135deg, #10b981, #059669);
    padding: 18px;
    border-radius: 14px;
    text-align: center;
    min-height: 120px;
}

.metric-highlight-orange {
    background: linear-gradient(135deg, #f59e0b, #ea580c);
    padding: 18px;
    border-radius: 14px;
    text-align: center;
    min-height: 120px;
}

.metric-title {
    font-size: 0.95rem;
    color: #6b7280;
    margin-bottom: 0.35rem;
}

.metric-value {
    font-size: 1.8rem;
    font-weight: 700;
    color: #111827;
}

.metric-highlight-blue .metric-title,
.metric-highlight-purple .metric-title,
.metric-highlight-green .metric-title,
.metric-highlight-orange .metric-title {
    color: rgba(255, 255, 255, 0.85);
}

.metric-highlight-blue .metric-value,
.metric-highlight-purple .metric-value,
.metric-highlight-green .metric-value,
.metric-highlight-orange .metric-value {
    color: white;
}

.section-title {
    font-size: 1.35rem;
    font-weight: 700;
    margin-top: 0.5rem;
    margin-bottom: 0.8rem;
}

.small-note {
    color: #6b7280;
    font-size: 0.92rem;
}
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    engine = create_engine(DATABASE_URL)
    query = "SELECT * FROM cars_analytics"
    return pd.read_sql(query, engine)


def format_currency(value):
    if pd.isna(value):
        return "N/A"
    return f"${value:,.0f}"


def format_number(value):
    if pd.isna(value):
        return "N/A"
    return f"{value:,.0f}"


def normalize_fuel_type(value):
    value = str(value).strip().lower()

    if "hybrid" in value or "plug in" in value or "plug-in" in value:
        return "Hybrid"
    if "electric" in value or "ev" in value:
        return "Electric"
    if "diesel" in value:
        return "Diesel"
    if "cng" in value:
        return "CNG"
    if "petrol" in value or "gasoline" in value:
        return "Petrol"

    return "Other"


def add_bar_labels_horizontal(ax, values):
    for i, v in enumerate(values):
        if pd.notna(v):
            ax.text(v, i, f" {v:,.0f}", va="center", fontsize=9)


def draw_metric_card(title, value, card_type="default"):
    card_class_map = {
        "default": "metric-card",
        "blue": "metric-highlight-blue",
        "purple": "metric-highlight-purple",
        "green": "metric-highlight-green",
        "orange": "metric-highlight-orange",
    }

    card_class = card_class_map.get(card_type, "metric-card")

    st.markdown(
        f"""
        <div class="{card_class}">
            <div class="metric-title">{title}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def main():
    st.title("Automotive Data Engineering Pipeline Dashboard")
    st.markdown(
        '<div class="small-note">Interactive analytics for pricing, performance, fuel composition, and country-level automotive insights.</div>',
        unsafe_allow_html=True
    )

    try:
        df = load_data()
    except Exception as e:
        st.error(f"Could not load data from PostgreSQL: {e}")
        st.stop()

    if df.empty:
        st.warning("No data found in cars_analytics.")
        st.stop()

    if "car_price_numeric" in df.columns:
        df["car_price_numeric"] = pd.to_numeric(df["car_price_numeric"], errors="coerce")
    if "horsepower_numeric" in df.columns:
        df["horsepower_numeric"] = pd.to_numeric(df["horsepower_numeric"], errors="coerce")
    if "fuel_type" in df.columns:
        df["fuel_type_clean"] = df["fuel_type"].apply(normalize_fuel_type)

    # Sidebar filters
    st.sidebar.header("Filters")
    filtered_df = df.copy()

    if "country" in filtered_df.columns:
        country_options = ["All"] + sorted(filtered_df["country"].dropna().unique().tolist())
        selected_country = st.sidebar.selectbox("Country", country_options)
        if selected_country != "All":
            filtered_df = filtered_df[filtered_df["country"] == selected_country]

    if "fuel_type_clean" in filtered_df.columns:
        fuel_options = ["All"] + sorted(filtered_df["fuel_type_clean"].dropna().unique().tolist())
        selected_fuel = st.sidebar.selectbox("Fuel Type", fuel_options)
        if selected_fuel != "All":
            filtered_df = filtered_df[filtered_df["fuel_type_clean"] == selected_fuel]

    if "company" in filtered_df.columns:
        company_options = ["All"] + sorted(filtered_df["company"].dropna().unique().tolist())
        selected_company = st.sidebar.selectbox("Company", company_options)
        if selected_company != "All":
            filtered_df = filtered_df[filtered_df["company"] == selected_company]

    if filtered_df.empty:
        st.warning("No records match the selected filters.")
        st.stop()

    # KPI cards
    st.markdown('<div class="section-title">Overview</div>', unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        draw_metric_card("Total Records", f"{len(filtered_df):,}", card_type="blue")

    with c2:
        draw_metric_card(
            "Companies",
            f"{filtered_df['company'].nunique() if 'company' in filtered_df.columns else 0:,}",
            card_type="purple"
        )

    with c3:
        draw_metric_card(
            "Average Price",
            format_currency(filtered_df["car_price_numeric"].mean()) if "car_price_numeric" in filtered_df.columns else "N/A",
            card_type="green"
        )

    with c4:
        draw_metric_card(
            "Average Horsepower",
            format_number(filtered_df["horsepower_numeric"].mean()) if "horsepower_numeric" in filtered_df.columns else "N/A",
            card_type="orange"
        )

    st.markdown("")

    # Tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        ["Overview", "Pricing", "Performance", "Market", "Data Preview"]
    )

    with tab1:
        st.markdown('<div class="section-title">Summary Insights</div>', unsafe_allow_html=True)

        left, right = st.columns(2)

        with left:
            if "company" in filtered_df.columns and "car_price_numeric" in filtered_df.columns:
                top_price = (
                    filtered_df.groupby("company", as_index=False)["car_price_numeric"]
                    .mean()
                    .dropna()
                    .sort_values("car_price_numeric", ascending=False)
                    .head(5)
                )

                st.markdown("**Top 5 Companies by Average Price**")
                st.dataframe(
                    top_price.assign(
                        car_price_numeric=top_price["car_price_numeric"].map(format_currency)
                    ).rename(columns={"company": "Company", "car_price_numeric": "Average Price"}),
                    use_container_width=True,
                    hide_index=True
                )

        with right:
            if "company" in filtered_df.columns and "horsepower_numeric" in filtered_df.columns:
                top_hp = (
                    filtered_df.groupby("company", as_index=False)["horsepower_numeric"]
                    .mean()
                    .dropna()
                    .sort_values("horsepower_numeric", ascending=False)
                    .head(5)
                )

                st.markdown("**Top 5 Companies by Average Horsepower**")
                st.dataframe(
                    top_hp.assign(
                        horsepower_numeric=top_hp["horsepower_numeric"].map(format_number)
                    ).rename(columns={"company": "Company", "horsepower_numeric": "Average Horsepower"}),
                    use_container_width=True,
                    hide_index=True
                )

    with tab2:
        st.markdown('<div class="section-title">Pricing Analytics</div>', unsafe_allow_html=True)

        if "company" in filtered_df.columns and "car_price_numeric" in filtered_df.columns:
            price_df = (
                filtered_df.groupby("company", as_index=False)["car_price_numeric"]
                .mean()
                .dropna()
                .sort_values("car_price_numeric", ascending=False)
                .head(10)
            )

            fig, ax = plt.subplots(figsize=(10, 5))
            ax.barh(price_df["company"], price_df["car_price_numeric"])
            ax.set_title("Top 10 Companies by Average Car Price")
            ax.set_xlabel("Average Price")
            ax.set_ylabel("Company")
            ax.invert_yaxis()
            add_bar_labels_horizontal(ax, price_df["car_price_numeric"])
            plt.tight_layout()
            st.pyplot(fig)

            st.dataframe(
                price_df.assign(
                    car_price_numeric=price_df["car_price_numeric"].map(format_currency)
                ).rename(columns={"company": "Company", "car_price_numeric": "Average Price"}),
                use_container_width=True,
                hide_index=True
            )

    with tab3:
        st.markdown('<div class="section-title">Performance Analytics</div>', unsafe_allow_html=True)

        # Graph 1: Lollipop chart
        if "company" in filtered_df.columns and "horsepower_numeric" in filtered_df.columns:
            hp_df = (
                filtered_df.groupby("company", as_index=False)["horsepower_numeric"]
                .mean()
                .dropna()
                .sort_values("horsepower_numeric", ascending=False)
                .head(10)
            )

            fig, ax = plt.subplots(figsize=(10, 5))
            y_pos = range(len(hp_df))

            for i, value in enumerate(hp_df["horsepower_numeric"]):
                ax.hlines(y=i, xmin=0, xmax=value, linewidth=2, alpha=0.4)

            ax.scatter(hp_df["horsepower_numeric"], y_pos, s=150)

            ax.set_yticks(list(y_pos))
            ax.set_yticklabels(hp_df["company"])
            ax.invert_yaxis()

            ax.set_xlabel("Average Horsepower")
            ax.set_ylabel("Company")
            ax.set_title("Top 10 Companies by Average Horsepower")

            ax.grid(axis="x", linestyle="--", alpha=0.3)
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)

            st.pyplot(fig)

        st.markdown("---")

        # Graph 2: Scatter plot
        if "horsepower_numeric" in filtered_df.columns and "car_price_numeric" in filtered_df.columns:
            scatter_df = filtered_df.dropna(subset=["horsepower_numeric", "car_price_numeric"])

            fig, ax = plt.subplots(figsize=(10, 5))
            ax.scatter(
                scatter_df["horsepower_numeric"],
                scatter_df["car_price_numeric"],
                alpha=0.6
            )

            ax.set_xlabel("Horsepower")
            ax.set_ylabel("Car Price")
            ax.set_title("Horsepower vs Car Price")

            ax.grid(True, linestyle="--", alpha=0.3)
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)

            st.pyplot(fig)

    with tab4:
        st.markdown('<div class="section-title">Market Composition</div>', unsafe_allow_html=True)

        if "fuel_type_clean" in filtered_df.columns:
            fuel_df = filtered_df["fuel_type_clean"].value_counts().reset_index()
            fuel_df.columns = ["Fuel Type", "Count"]
            fuel_df["Percentage"] = (fuel_df["Count"] / fuel_df["Count"].sum() * 100).round(1)

            left, right = st.columns([2, 1])

            with left:
                fig, ax = plt.subplots(figsize=(9, 5))
                x = range(len(fuel_df))

                for i, count in enumerate(fuel_df["Count"]):
                    ax.vlines(x=i, ymin=0, ymax=count, linewidth=1.8, alpha=0.35)

                ax.scatter(x, fuel_df["Count"], s=160, zorder=3)

                for i, (count, pct) in enumerate(zip(fuel_df["Count"], fuel_df["Percentage"])):
                    ax.text(
                        i,
                        count + (fuel_df["Count"].max() * 0.03),
                        f"{count}\n({pct}%)",
                        ha="center",
                        va="bottom",
                        fontsize=9
                    )

                ax.set_xticks(list(x))
                ax.set_xticklabels(fuel_df["Fuel Type"])
                ax.set_ylabel("Number of Cars")
                ax.set_xlabel("Fuel Type")
                ax.set_title("Fuel Type Distribution")

                ax.grid(axis="y", linestyle="--", alpha=0.25)
                ax.spines["top"].set_visible(False)
                ax.spines["right"].set_visible(False)

                plt.tight_layout()
                st.pyplot(fig)

            with right:
                st.dataframe(fuel_df, use_container_width=True, hide_index=True)

    with tab5:
        st.markdown('<div class="section-title">Raw Data Preview</div>', unsafe_allow_html=True)

        preview_cols = [
            "company",
            "car_name",
            "fuel_type",
            "fuel_type_clean",
            "car_price",
            "car_price_numeric",
            "price_category",
            "horsepower",
            "horsepower_numeric",
            "performance_category",
            "total_speed_numeric",
            "speed_category",
            "country",
            "region"
        ]
        preview_cols = [c for c in preview_cols if c in filtered_df.columns]
        st.dataframe(filtered_df[preview_cols].head(25), use_container_width=True, hide_index=True)


if __name__ == "__main__":
    main()