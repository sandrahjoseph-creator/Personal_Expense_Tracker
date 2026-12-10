def analyze_expenses(expenses):
    for amount in expenses:
        if amount < 0:
            print(f'[REJECTED] Invalid negative expense: {amount}')
            return None

    total = sum(expenses)
    if total < 2000.0:
        category = 'Low Spending (High Savings)'
    elif total <= 5000.0:
        category = 'Moderate Spending (Balanced)'
    else:
        category = 'High Spending (Review Budget)'

    print(f'Total Expense: Rs. {total:.2f} | Category: {category}')
    return total, category

if __name__ == '__main__':
    analyze_expenses([450.0, 1200.0, 850.0])
    analyze_expenses([500.0, 300.0])
    analyze_expenses([450.0, -150.0])
