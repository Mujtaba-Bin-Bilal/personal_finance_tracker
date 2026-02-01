class FinanceState:
    def __init__(self, month, income):
        self.month = month
        self.income = income
        self.budgets = {}      # category -> allocated
        self.expenses = []     # list of dicts
        self.debts = {}        # loan -> balance

    def total_allocated(self):
        return sum(self.budgets.values())

    def remaining_cash(self):
        return self.income - self.total_allocated()
