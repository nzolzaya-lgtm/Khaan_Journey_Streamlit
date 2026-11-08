"""Filter a small country dataset and chart the result."""

import pandas as pd
import plotly.express as px
import streamlit as st

MEASURES = {
    "Life satisfaction": "life_satisfaction",
    "GDP per capita index": "gdp_index",
    "Social support index": "support_index",
    "Healthy life index": "health_index",
}

# Rounded sample figures for a classroom demo, styled after the World Happiness Report.
COUNTRIES = [
    {"country": "Finland", "region": "Europe", "life_satisfaction": 7.7, "gdp_index": 1.84, "support_index": 1.59, "health_index": 0.88},
    {"country": "Denmark", "region": "Europe", "life_satisfaction": 7.6, "gdp_index": 1.85, "support_index": 1.57, "health_index": 0.87},
    {"country": "Iceland", "region": "Europe", "life_satisfaction": 7.5, "gdp_index": 1.80, "support_index": 1.62, "health_index": 0.89},
    {"country": "Sweden", "region": "Europe", "life_satisfaction": 7.3, "gdp_index": 1.81, "support_index": 1.54, "health_index": 0.88},
    {"country": "Netherlands", "region": "Europe", "life_satisfaction": 7.3, "gdp_index": 1.86, "support_index": 1.53, "health_index": 0.86},
    {"country": "Norway", "region": "Europe", "life_satisfaction": 7.3, "gdp_index": 1.89, "support_index": 1.56, "health_index": 0.88},
    {"country": "Switzerland", "region": "Europe", "life_satisfaction": 7.2, "gdp_index": 1.92, "support_index": 1.52, "health_index": 0.90},
    {"country": "Luxembourg", "region": "Europe", "life_satisfaction": 7.1, "gdp_index": 2.05, "support_index": 1.48, "health_index": 0.89},
    {"country": "Austria", "region": "Europe", "life_satisfaction": 7.1, "gdp_index": 1.83, "support_index": 1.50, "health_index": 0.87},
    {"country": "Germany", "region": "Europe", "life_satisfaction": 6.9, "gdp_index": 1.84, "support_index": 1.47, "health_index": 0.86},
    {"country": "France", "region": "Europe", "life_satisfaction": 6.7, "gdp_index": 1.79, "support_index": 1.45, "health_index": 0.87},
    {"country": "United Kingdom", "region": "Europe", "life_satisfaction": 6.7, "gdp_index": 1.78, "support_index": 1.44, "health_index": 0.85},
    {"country": "Spain", "region": "Europe", "life_satisfaction": 6.4, "gdp_index": 1.72, "support_index": 1.49, "health_index": 0.88},
    {"country": "Italy", "region": "Europe", "life_satisfaction": 6.3, "gdp_index": 1.73, "support_index": 1.42, "health_index": 0.87},
    {"country": "Poland", "region": "Europe", "life_satisfaction": 6.2, "gdp_index": 1.62, "support_index": 1.40, "health_index": 0.80},
    {"country": "Singapore", "region": "Asia", "life_satisfaction": 6.5, "gdp_index": 1.99, "support_index": 1.42, "health_index": 0.95},
    {"country": "Taiwan", "region": "Asia", "life_satisfaction": 6.5, "gdp_index": 1.76, "support_index": 1.41, "health_index": 0.86},
    {"country": "United Arab Emirates", "region": "Asia", "life_satisfaction": 6.7, "gdp_index": 1.88, "support_index": 1.33, "health_index": 0.78},
    {"country": "Japan", "region": "Asia", "life_satisfaction": 6.1, "gdp_index": 1.75, "support_index": 1.39, "health_index": 0.94},
    {"country": "South Korea", "region": "Asia", "life_satisfaction": 6.0, "gdp_index": 1.74, "support_index": 1.24, "health_index": 0.92},
    {"country": "Thailand", "region": "Asia", "life_satisfaction": 5.9, "gdp_index": 1.35, "support_index": 1.38, "health_index": 0.75},
    {"country": "Vietnam", "region": "Asia", "life_satisfaction": 5.8, "gdp_index": 1.18, "support_index": 1.32, "health_index": 0.72},
    {"country": "India", "region": "Asia", "life_satisfaction": 4.1, "gdp_index": 1.05, "support_index": 0.92, "health_index": 0.58},
    {"country": "Canada", "region": "Americas", "life_satisfaction": 6.9, "gdp_index": 1.80, "support_index": 1.51, "health_index": 0.86},
    {"country": "Costa Rica", "region": "Americas", "life_satisfaction": 7.0, "gdp_index": 1.40, "support_index": 1.44, "health_index": 0.82},
    {"country": "United States", "region": "Americas", "life_satisfaction": 6.7, "gdp_index": 1.88, "support_index": 1.46, "health_index": 0.76},
    {"country": "Mexico", "region": "Americas", "life_satisfaction": 6.3, "gdp_index": 1.42, "support_index": 1.28, "health_index": 0.72},
    {"country": "Chile", "region": "Americas", "life_satisfaction": 6.2, "gdp_index": 1.48, "support_index": 1.36, "health_index": 0.78},
    {"country": "Brazil", "region": "Americas", "life_satisfaction": 6.1, "gdp_index": 1.32, "support_index": 1.33, "health_index": 0.68},
    {"country": "Argentina", "region": "Americas", "life_satisfaction": 6.0, "gdp_index": 1.38, "support_index": 1.35, "health_index": 0.73},
    {"country": "Mauritius", "region": "Africa", "life_satisfaction": 5.8, "gdp_index": 1.40, "support_index": 1.32, "health_index": 0.70},
    {"country": "South Africa", "region": "Africa", "life_satisfaction": 5.2, "gdp_index": 1.28, "support_index": 1.30, "health_index": 0.48},
    {"country": "Kenya", "region": "Africa", "life_satisfaction": 4.5, "gdp_index": 0.85, "support_index": 0.98, "health_index": 0.52},
    {"country": "Nigeria", "region": "Africa", "life_satisfaction": 4.6, "gdp_index": 0.92, "support_index": 1.05, "health_index": 0.42},
    {"country": "Australia", "region": "Oceania", "life_satisfaction": 7.1, "gdp_index": 1.85, "support_index": 1.55, "health_index": 0.88},
    {"country": "New Zealand", "region": "Oceania", "life_satisfaction": 7.0, "gdp_index": 1.76, "support_index": 1.56, "health_index": 0.87},
]

REGION_COLORS = {
    "Africa": "#C2410C",
    "Americas": "#0369A1",
    "Asia": "#7C3AED",
    "Europe": "#0F6E56",
    "Oceania": "#B45309",
}


def load_countries() -> pd.DataFrame:
    frame = pd.DataFrame(COUNTRIES)
    frame["country"] = frame["country"].astype(str)
    return frame.sort_values("country").reset_index(drop=True)


def filter_countries(frame: pd.DataFrame, region: str, query: str, column: str, minimum: float) -> pd.DataFrame:
    filtered = frame
    if region != "All":
        filtered = filtered[filtered["region"] == region]
    needle = query.strip().casefold()
    if needle:
        filtered = filtered[filtered["country"].str.casefold().str.contains(needle, regex=False)]
    filtered = filtered[filtered[column] >= minimum]
    return filtered.sort_values(column, ascending=False)


def build_chart(filtered: pd.DataFrame, measure_label: str, column: str, chart_type: str):
    if chart_type == "Bar":
        figure = px.bar(
            filtered,
            x=column,
            y="country",
            color="region",
            color_discrete_map=REGION_COLORS,
            orientation="h",
            labels={column: measure_label, "country": "Country", "region": "Region"},
            title=f"{measure_label} by country",
        )
        figure.update_layout(yaxis={"categoryorder": "total ascending"}, height=max(420, 28 * len(filtered) + 120))
    else:
        figure = px.scatter(
            filtered,
            x="life_satisfaction",
            y=column,
            color="region",
            color_discrete_map=REGION_COLORS,
            hover_name="country",
            size="gdp_index",
            labels={
                "life_satisfaction": "Life satisfaction",
                column: measure_label,
                "region": "Region",
                "gdp_index": "GDP per capita index",
            },
            title=f"{measure_label} against life satisfaction",
        )
        figure.update_layout(height=520)
    figure.update_layout(
        margin={"l": 16, "r": 16, "t": 56, "b": 16},
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        legend_title_text="Region",
    )
    return figure


def main() -> None:
    st.set_page_config(page_title="Country Wellbeing Explorer", page_icon="🌍", layout="wide")
    countries = load_countries()

    st.title("Country Wellbeing Explorer")
    st.caption("Choose a region, type part of a country name, and the chart updates.")

    with st.sidebar:
        st.header("Filters")
        region = st.selectbox("Region", ["All", *sorted(countries["region"].unique())])
        query = st.text_input("Country name contains", placeholder="Try land, United, or Japan")
        measure_label = st.selectbox("Measure", list(MEASURES))
        chart_type = st.selectbox("Chart", ["Bar", "Scatter"])
        column = MEASURES[measure_label]
        lowest = float(countries[column].min())
        highest = float(countries[column].max())
        minimum = st.slider(
            f"Minimum {measure_label.lower()}",
            min_value=lowest,
            max_value=highest,
            value=lowest,
            step=0.05,
        )

    filtered = filter_countries(countries, region, query, column, minimum)

    if filtered.empty:
        st.warning("Nothing matches those filters. Clear the text box or lower the minimum.")
        return

    average = filtered[column].mean()
    top = filtered.iloc[0]
    left, middle, right = st.columns(3)
    left.metric("Countries shown", len(filtered))
    middle.metric(f"Average {measure_label.lower()}", f"{average:.2f}")
    right.metric("Highest", f"{top['country']} · {top[column]:.2f}")

    st.plotly_chart(build_chart(filtered, measure_label, column, chart_type), use_container_width=True)

    display = filtered.rename(
        columns={
            "country": "Country",
            "region": "Region",
            "life_satisfaction": "Life satisfaction",
            "gdp_index": "GDP per capita index",
            "support_index": "Social support index",
            "health_index": "Healthy life index",
        }
    )
    st.dataframe(display, use_container_width=True, hide_index=True)
    st.caption("Sample figures for this demo, rounded and styled after the World Happiness Report. Not an official dataset.")


if __name__ == "__main__":
    main()
