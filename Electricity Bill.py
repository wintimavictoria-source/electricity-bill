# 1) Ask the user to enter the number of electricity units consumed and store it in `units`.
units = float(input("Enter the number of electricity units consumed: "))

# 2) Use if–elif–else to decide the cost based on `units`:
if units < 50:
    amount = units * 2.60
    surcharge = 25
elif units <= 100:
    # cost for first 50 units + remaining units × 3.25
    amount = (50 * 2.60) + ((units - 50) * 3.25)
    surcharge = 35
elif units <= 200:
    # cost for first 50 units + cost for next 50 units + remaining units × 5.26
    amount = (50 * 2.60) + (50 * 3.25) + ((units - 100) * 5.26)
    surcharge = 45
else:
    # units more than 200: cost for first 50 + next 50 + next 100 + remaining units × 8.45
    amount = (50 * 2.60) + (50 * 3.25) + (100 * 5.26) + ((units - 200) * 8.45)
    surcharge = 75

# 3) Calculate the final bill:
total = amount + surcharge

# 4) Print the electricity bill (`total`) in 2 decimal places.
print(f"\Total Electricity Bill: {total}")