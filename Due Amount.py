def calculate_due(bill_amount, amount_paid):

    due = bill_amount - amount_paid
    return due



bill = float(input("Enter the total bill amount: "))
paid = float(input("Enter the amount paid by the customer: "))


remaining_due = calculate_due(bill, paid)

if remaining_due > 0:
    print(f"Customer due amount: ${remaining_due}")
elif remaining_due < 0:
    print(f"Change to return to customer: ${abs(remaining_due)}")
else:
    print("The bill is paid in full. Due amount: $0")