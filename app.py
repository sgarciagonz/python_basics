
print("this thing finally works")  # prints output
print("Sebastian Garcia")  # prints output

# variable behaves as if it was the value it contains
name = input("What is your First Name? ")  # asks for a string input / a word / string of characters
print("My first name is " + name)  # the plus sign means I am concatenating (joining) a variable into the sentence

last_name = input("What is your last name? ")
my_last_name = "your last name"  # a string variable is identified by quotation marks
print("My first name is " + name + " and my last name is " + last_name)

prompt = int(input("What is your age? "))
age = 24
print("My age is " + str(age))
sunnyOutside = True  #/or False
classInSession = True # / or False
prompt1 = input("is class in session?")
prompt2 = input("Is it sunny outside?")
print(f'class is in session {classInSession}')
print(f'sunny outside? {sunnyOutside}')
prompt3 = input("what is the price of Bulls Tickets")
bullsTickets= 300.00
print(f'the price of Bulls Tickets {bullsTickets} ')