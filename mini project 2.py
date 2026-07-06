'''
workflow of this project:
This is the restaurent ordering system where we will take the order from the user and calculate the total bill of the order.

In this project we will use dictionary data type 
and conditional statements to calculate the total bill of the order.


'''

# we will make dictionary to store the menu items and their prices

menu = {
    # Italian Cuisine
    "Margherita Pizza": 349,
    "Pepperoni Pizza": 449,
    "Pasta Alfredo": 399,
    "Lasagna": 499,
    "Risotto": 459,
    "Bruschetta": 249,

    # Indian Veg
    "Paneer Butter Masala": 320,
    "Dal Makhani": 280,
    "Veg Biryani": 299,
    "Chole Bhature": 220,
    "Palak Paneer": 310,

    # Indian Non-Veg
    "Butter Chicken": 420,
    "Chicken Biryani": 399,
    "Mutton Rogan Josh": 520,
    "Fish Curry": 450,
    "Chicken Tikka": 380,

    # European Cuisine
    "Grilled Salmon": 650,
    "Beef Steak": 799,
    "Chicken Schnitzel": 590,
    "Caesar Salad": 350,

    # Japanese Cuisine
    "Sushi Platter": 699,
    "Ramen": 480,
    "Tempura": 520,
    "Chicken Teriyaki": 560,
    "Miso Soup": 220
}

# first we have to greet the customer and show the menu to the customer
# now menu is ready now we will take the order from the user and calculate the total bill of the order.

print("Welcome to our restaurant ! ")
# take greet from the customer also then show the menu to the customer

greet = int(input("can we show you our menu ? (1 for yes / 0 for no) = "))
for item, price in menu.items():
    print(f"{item}: ₹{price}")  
if greet == 1:
    print("Here's our menu: ")

elif greet == 0:
    print("Thank you for visiting our restaurant !")


# now we will take the order from the user and calculate the total bill of the order.

order_total = 0
# 80+ 70 = 150

item_1 = input("Enter the item you want to order = ")
if item_1 in menu:
    order_total += menu[item_1] # 0 + menu[item_1] = 0 + 80 = 80
else:
    print(f"sorry, we don't have {item_1} in our menu")

another_item = input("Do you want to order another item ? (Yes/No) ")
if another_item == "Yes":
    item_2 = input("Enter the item you want to order = ")
    if item_2 in menu:
        order_total += menu[item_2] # 80 + menu[item_2] = 80 + 70 = 150
    else:
        print(f"sorry, we don't have {item_2} in our menu")
elif another_item == "No":
    print("Thank you for your order !")

# now we will calculate the total bill of the order and show it to the customer

print(f"Your total bill is: ₹{order_total}")

# In this project we learned how to use dictionary data type and conditional statements to calculate the total bill of the order.

# we can name this project as "Restaurant Ordering System" or "Restaurant Billing System" In this project we learned how to use dictionary data type and conditional statements to calculate the total bill of the order.