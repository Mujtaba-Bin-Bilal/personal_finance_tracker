import pandas as pd

def budget_vs_actual(state):
    rows = []
    for category, allocated in state.budgets.items():
        spent = sum(
            e["amount"]
            for e in state.expenses
            if e["category"] == category
        )
        rows.append({
            "Category": category,
            "Allocated": allocated,
            "Spent": spent,
            "Remaining": allocated - spent
        })
    return pd.DataFrame(rows)
