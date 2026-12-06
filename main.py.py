#Pre-paid Electricity Calculator
welcome_message = input("Welcome to HCL energies calculator,type ok to continue ")
metre_name = input("Please enter your metre name: ")
amount = float(input("Enter the amount you want to top up:GHS "))
 # setting a boundry so that inputs can't be less than 0 and input should be greater than or equal to 10
if amount > 0:
    print(amount,"GHS")
else :
    print("Error Occured,top up must be more than 0")
    #Calculates the amount of band unit of electricity that will be supplied
if amount >= 10:
    Kwh = amount * 120
    print("Energy supplied will be ", Kwh, "KWH", "Thank you for choosing HCL energies.")
else :
    print("Sorry below minimum top up, please try again.")


