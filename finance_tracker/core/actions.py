from datetime import date

def allocate_budget(state, category, amount):
    if state.total_allocated() + amount > state.income:
        raise ValueError("Total budget exceeds income")
    state.budgets[category] = amount


def add_expense(state, category, amount, description=""):
    state.expenses.append({
        "date": date.today().isoformat(),
        "category": category,
        "amount": amount,
        "description": description
    })
