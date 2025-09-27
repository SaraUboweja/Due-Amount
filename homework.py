bill_amount=float(input("Enter the cost of the product in $: "))
amount_paid=float(input("Enter the total amount of money payed in $: "))
change_to_return = amount_paid - bill_amount
print("The shopkeeper needs to return", change_to_return, "$")
