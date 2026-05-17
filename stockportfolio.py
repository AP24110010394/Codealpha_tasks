print("===== STOCK PORTFOLIO TRACKER =====")

stocks = {
    "APPLE": 180,
    "TESLA": 250,
    "AMAZON": 150
}

total = 0

n = int(input("Enter number of stocks: "))

for i in range(n):

    name = input("Enter stock name: ").upper()

    quantity = int(input("Enter quantity: "))

    if name in stocks:

        value = stocks[name] * quantity

        total = total + value

        print("Investment value =", value)

    else:
        print("Stock not found")

print("Total Investment =", total)