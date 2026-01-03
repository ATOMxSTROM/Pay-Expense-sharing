import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

class ExpenseSharingDS:
    def __init__(self, friends):
        self.friends = friends
        
        self.transactions = pd.DataFrame(columns=['Payer', 'Amount', 'Participants', 'Share_Per_Person'])
        
        self.balances = {friend: 0.0 for friend in friends}

    def add_expense(self, payer, amount, participants):
        split_amount = amount / len(participants)
        
        #Mathematical Model
        for participant in participants:
            self.balances[participant] -= split_amount
        self.balances[payer] += amount

        #Data Science Logging (Pandas)
        new_row = {
            'Payer': payer, 
            'Amount': amount, 
            'Participants': ", ".join(participants),
            'Share_Per_Person': split_amount
        }
        #Using concat instead of append (Pandas best practice)
        self.transactions = pd.concat([self.transactions, pd.DataFrame([new_row])], ignore_index=True)

    def visualize_insights(self):
        """Generates the required charts for the project report."""
        if self.transactions.empty:
            print("No data to visualize.")
            return

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

        
        spending = self.transactions.groupby('Payer')['Amount'].sum()
        
        spending = spending.reindex(self.friends, fill_value=0)
        
        spending.plot(kind='bar', color='skyblue', ax=ax1)
        ax1.set_title('Total Amount Paid by Each Person')
        ax1.set_ylabel('Currency')
        ax1.grid(axis='y', linestyle='--', alpha=0.7)

        
        names = list(self.balances.keys())
        values = list(self.balances.values())
        colors = ['green' if v >= 0 else 'red' for v in values]
        
        ax2.barh(names, values, color=colors)
        ax2.set_title('Net Balance (Green = Receives, Red = Owes)')
        ax2.set_xlabel('Balance Amount')
        ax2.axvline(0, color='black', linewidth=0.8)

        plt.tight_layout()
        plt.show()

    def calculate_settlement(self):
        print("\n--- Optimized Settlement Plan ---")
        creditors = []
        debtors = []

        # Separate into lists using the logic you already built
        for friend, balance in self.balances.items():

            # Rounding to handle floating point errors (Edge Case)
            balance = round(balance, 2)

            if balance > 0:
                creditors.append((friend, balance))
            elif balance < 0:
                debtors.append((friend, -balance))

        
        transactions_log = []
        while debtors and creditors:
            debtor, debt_amount = debtors.pop()
            creditor, credit_amount = creditors.pop()

            payment = min(debt_amount, credit_amount)
            print(f" {debtor} pays {creditor}: Rs.{payment:.2f}")
            transactions_log.append(f"{debtor} pays {creditor}: {payment:.2f}")

            if debt_amount > payment:
                debtors.append((debtor, debt_amount - payment))
            if credit_amount > payment:
                creditors.append((creditor, credit_amount - payment))
        
        return transactions_log


if __name__ == "__main__":
    print("--- Data Science Expense Tracker ---")
    

    friends = ["Alice", "Bob", "Charlie", "David"]
    tracker = ExpenseSharingDS(friends)


    tracker.add_expense("Alice", 2000, ["Alice", "Bob", "Charlie", "David"]) # Dinner
    tracker.add_expense("Bob", 500, ["Bob", "Charlie"]) # Taxi
    tracker.add_expense("David", 300, ["David", "Alice"]) # Snacks


    print("\n[Data Processing] Transaction Log:")
    print(tracker.transactions)


    print("\n[Analytics] Generating Spending Charts...")
    tracker.visualize_insights()

 
    tracker.calculate_settlement()