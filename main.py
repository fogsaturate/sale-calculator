import math

loan = float(input("Insert Loan: "))

total = 0

# dollar bills (i will use this for sales)
bills = [
    (100),
    (50),
    (20),
    (10),
    (5),
    (2),
    (1),
    (0.5),
    (0.25),
    (0.10),
    (0.05),
    (0.01)
]

# dollar bill, and amount in dollars of the dollar bill, for example, (100, 400)
sales = []

for bill in bills:
    amount = float(input(f"Enter amount for ${bill}: "))
    amount = round(amount, 2)
    sales.append((bill, amount))
    total += amount

total = round(total, 2)

declare = total - loan

current_total = 0 # total that will be added up over time
final_till = [] # list to tell us how many of what bill was used, for example we only needed 3 one dollar bills

for bill, amount in sales:

    if current_total >= declare: # we wont need to borrow anymore
        break
        
    # how many times we can use this amount of money (so 100 / 400 is 4 times, so 4 100 dollar bills)
    quotient = amount / bill

    # we will slowly work our way down, to see how much we can determine to take of each bill
    difference = declare - current_total

    # how many bills fit into the total, so for example 1600 / 100 is 16 one hundred dollar bills
    # i will also floor this since i dont want the decimals
    # i also need to round this to 2 places, or else pennies wont be calculated properly and will have unnecessary flooring
    # for example, 2.99999999997 will become 2 instead of 3, which is what i do NOT want
    bill_quotient = math.floor(round(difference / bill, 2))

    # so what this does, is check if whatever we have is equal to how much we earned
    # for example, if we made 4 100 dollars but we have 16 100 dollars in the bill quotient,
    # then it will only take as much as we can
    # same applies if we only have 200 as the total, but we have 400
    available_quotient = min(bill_quotient, quotient)
    
    # take whats available, or as much bills we are able to! :)
    take_available = available_quotient * bill

    # if 100.0, make it 100
    # if 4.52, then it stays 4.52
    # basically a simple float with no decimal to integer converter
    if take_available.is_integer():
        take_available = int(take_available)
        
    # add it to our total thats added up over time, so the same repeats with 50s, 20s, 10s, etc
    current_total += take_available

    keep = amount - take_available

    if keep.is_integer():
        keep = int(keep)
    else:
        keep = round(keep, 2)

    final_till.append((bill, amount, take_available, keep))

current_total = round(current_total, 2)

print("\nTotal:", total)
print("Loan:", loan)
print("Declare:", declare)
print("Added up declare total:", current_total)
print("Used denominations:")
for bill, original_amount, amount, keep in final_till:
    if original_amount.is_integer():
        original_amount = int(original_amount)
        
    print(f"${bill}: original amount: {original_amount}, take out {amount}, keep {keep}")

