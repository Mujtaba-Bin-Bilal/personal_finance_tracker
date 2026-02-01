import streamlit as st
import pandas as pd

def budget_bar_chart(df):
    if df is None or df.empty:
        return

    st.bar_chart(
        df.set_index("Category")[["Allocated", "Spent"]]
    )


def expense_timeline(expenses):
    if not expenses:
        return

    df = pd.DataFrame(expenses)
    daily = df.groupby("date")["amount"].sum()
    st.line_chart(daily)
