# Homework: Your job is to make a custom calculator. 
# Your calculator should accept at least three values. 

# For example height, width, length

# It should print a prompt that makes it clear what 
# is being calculated. 

# For example: 
# Enter height, width, and length to calculate the area of a cube
# Height: 3
# Width: 4
# Length: 2

# After accepting input the calculator should perform 
# an accurate calculation and display the results in 
# a clear and well formatted message. 

# For example: A cube with a height of 3, width of 4, and length of 2 has an area of 24

# You can accept string input that becomes part of the descirption. 
# For example: Input units: inches

# Be sure to convert your numeric values to numbers before performing math operations!

import math

print('So you wanna see how much pizza ya getting for your buck, ay?')
print('To do that, we have to figure out how much pizza there is first.')

diameter = int(input('\nEnter the diameter\n-the only measurement they give/number you see-\nfor the pizza:\n'))
area = round(math.pi * (diameter / 2) ** 2, 2)

print(f'\nWonderful! So we gots to half {diameter} and blah blah blah blah blah... \nand you get about {area} square inches of pizza')
discount = input("""Any discounts? 
                 \n[y/n]""")

if discount == 'y':
    discount_type = input("""Is it a percentage off? Dollars off? Or by one get one?
                          \n[percentage/flat/BOGO]:""")
    orig_price = float(input('Whats the original price?\n'))
    if discount_type.lower() == 'percentage':
        discount = float(input("\nEnter discount percentage -- e.g. 10 for 10% off:\n"))
        price = orig_price * (1 - (discount / 100))

        pizza_per_dollar = round((area / price), 2)
        print(f"""\nOkay, so for a {diameter} inch pizza that is ${price} with {discount}% off, 
              \nyou get {pizza_per_dollar} square inches of pizza per dollar!""")

    elif discount_type.lower == 'flat':
        discount = float(input("\nEnter discount amount:\n"))
        price = orig_price - discount

        pizza_per_dollar = round((area / price), 2)
        print(f"""\nOkay, so for a {diameter} inch pizza that is ${price} with {discount} dollars off, 
              \nyou get {pizza_per_dollar} square inches of pizza per dollar!""")


    elif discount_type.lower == 'bogo':
        buy_number = int(input('How many pizzas do you have to buy?\n'))
        get_number = int(input('How many pizzas do you get at discount price?\n'))
        discount = int(input('Enter discount percentage -- 100 for free:\n'))
        price = (orig_price * buy_number) + ((orig_price * (1 - (discount / 100))) * get_number)

        total_number = buy_number + get_number
        pizza_per_dollar = round(((area * total_number) / price), 2)
        print(f"""\nOkay, so for {total_number} {diameter} inch pizzas of total price ${price}, 
              \nwith buy {buy_number} get {get_number} {discount}% off, 
              \nyou get {pizza_per_dollar} square inches of pizza per dollar!""")
else:
    price = float(input(f'\nSo now how much does it cost?\n'))
    pizza_per_dollar = round((area / price), 2)
    print(f'\nOkay, so for a {diameter} inch pizza that is ${price}\n you get {pizza_per_dollar} square inches of pizza per dollar!')
