foods =[]
prices =[]
total = 0

while True:
    food = input("Enter food you like q to  quit (q or Q):")
    if food =='q':
        break
    else:
         price =float(input("Enter the price of food:"))

         foods.append(food)
         prices.append(price)

print("___YOUR CART____")
for x in foods:
    print(x,end=" ")

for price in prices:
    total += price

print()    
print(f"The cart Total is {total}")