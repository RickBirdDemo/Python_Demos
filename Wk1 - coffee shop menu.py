#Let's start a coffee shop together!! We're going to build a coffee shop using some Python programming concepts!!

#Lets's build a robot Barista!!

print ("Hello, Welcome to Saleemm Coffee!!!!!!!!!!")


name = input("What is your name? ")
print()
menu = "Black Coffee, Espresso, Latte, Cappucino"
condiments = " Cream, Sugar, Splenda"



if name == "Ben": 
  print("You're not welcome here Evil Ben!! Get out!!")
else:
  print("Hello " + name + ", thank you so much for coming in today.\n\n\n")
  

  print(name + ", what would you like from our menu today? Here is what is what we are serving.\n " + menu)

  order = input()

  price = 8 

  quantity = int( input("How many coffees would you like?\n ") )

  print("Would you like any condiments with that?\n " + condiments)
  sweetners = input()

  total = price * quantity

  print(f"Thank you. Your total is:  ${total:.2f}")










