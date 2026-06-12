actual_amount = float(input("Please Enter the actaul prodouct :" ))
sales_cost = float(input("Please Enter the sales cost :" ))

if (sales_cost > actual_amount):
    amount = sales_cost-actual_amount
    print("total profit = {0}")

else:
    print("No profit !!")