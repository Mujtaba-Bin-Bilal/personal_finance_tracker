import streamlit as st

from core import (
    FinanceState,
    allocate_budget,
    add_expense,
    budget_vs_actual,
    save_state,
    load_state
)

from visuals import budget_bar_chart, expense_timeline


st.set_page_config(page_title="Personal Finance Tracker", layout="wide")

# ------------------- Load / Init State --------------------
if "state" not in st.session_state:
    try:
        st.session_state.state = load_state()
    except:
        st.session_state.state = FinanceState("2026-02", 80000)

state = st.session_state.state

# -------------------- Sidebar --------------------
st.sidebar.header("Monthly Setup")

state.month = st.sidebar.text_input("Month (YYYY-MM)", value=state.month)
state.income = st.sidebar.number_input(
    "Monthly Income", min_value=0, value=state.income
)

st.sidebar.markdown(f"**Unallocated Cash:** {state.remaining_cash()}")

# -------------------- Budget Allocation --------------------
st.header("Allocate Budget")

col1, col2 = st.columns(2)

with col1:
    category = st.text_input("Category")

with col2:
    amount = st.number_input("Amount", min_value=0)

if st.button("Add / Update Budget"):
    try:
        allocate_budget(state, category, amount)
        save_state(state)
        st.success("Budget updated")
    except Exception as e:
        st.error(str(e))

# -------------------- Add Expense --------------------
st.header("Add Expense")

if state.budgets:
    col1, col2, col3 = st.columns(3)

    with col1:
        e_category = st.selectbox("Category", list(state.budgets.keys()))

    with col2:
        e_amount = st.number_input("Expense Amount", min_value=0)

    with col3:
        e_desc = st.text_input("Description")

    if st.button("Add Expense"):
        add_expense(state, e_category, e_amount, e_desc)
        save_state(state)
        st.success("Expense added")

# -------------------- Reports --------------------
st.header("Budget vs Actual")

df = budget_vs_actual(state)
st.dataframe(df, use_container_width=True)

# -------------------- Live Charts --------------------
st.header("Live Charts")

budget_bar_chart(df)
expense_timeline(state.expenses)
