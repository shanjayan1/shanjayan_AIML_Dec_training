# Question 3 - Online Shopping Discount

amount = float(input("Enter order amount: "))
member = input("Are you a member? (yes/no): ")

member = member.lower()

if amount < 0 or amount > 100000:
    print("Invalid order amount.")

elif member != "yes" and member != "no":
    print("Please enter yes or no for membership.")

else:
    discount = 0

    if amount >= 5000:
        discount = 15
    elif amount >= 2000 and member == "yes":
        discount = 10

    discount_amount = amount * discount / 100
    final_amount = amount - discount_amount

    print("Original amount: Rs.", amount)
    print("Discount amount: Rs.", discount_amount)
    print("Final amount: Rs.", final_amount)

    if discount > 0:
        print("You are eligible for discount.")
    else:
        print("You are not eligible for discount.")
