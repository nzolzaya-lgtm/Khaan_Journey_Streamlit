# Country Wellbeing Explorer

A small Streamlit app that filters a built-in sample of countries and draws a chart from your choices.

## What you can change

- **Region** — dropdown
- **Country name contains** — text box
- **Measure** and **chart type** — dropdowns
- **Minimum value** — slider

The bar or scatter chart, summary numbers, and table all update from those inputs.

Figures are rounded sample values for the demo, in the style of the World Happiness Report. They are not an official release.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
