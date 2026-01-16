#create a reusable function to convert Temperature.
def convert_temperature(value,from_unit,to_unit):
    if from_unit=='C':
        temp_c = value
    elif from_unit=='F':
        temp_c = (value-32)*5/9
    elif from_unit=='K':
        temp_c = value-273.15
    else:
        raise ValueError("Invalid from_unit.Use 'C', 'F', or 'K'.")
    
    if to_unit=='C':
        return temp_c
    elif to_unit=='F':
        return(temp_c*9/5)+32
    elif to_unit=='K':
        return temp_c+273.15
    else:
        raise ValueError("Invalid from_unit.Use 'C', 'F', or 'K'.")
    

while True:
    print("\n--- Temperature Converter ---")
    print("1. Celsius to Fahrenheit")
    print("2. Celsius to Kelvin")
    print("3. Fahrenheit to Celsius")
    print("4. Fahrenheit to Kelvin")
    print("5. Kelvin to Celsius")
    print("6. Kelvin to Fahrenheit")
    print("7. Exit")


    choice = input("Enter your choice (1-7): ")

    if choice == '7':
        print("Exiting... Goodbye!")
        break

    temp = float(input("Enter the temperature value: "))

    if choice == '1':
        print("Result:", convert_temperature(temp, 'C', 'F'), "°F")
    elif choice == '2':
        print("Result:", convert_temperature(temp, 'C', 'K'), "K")
    elif choice == '3':
        print("Result:", convert_temperature(temp, 'F', 'C'), "°C")
    elif choice == '4':
        print("Result:", convert_temperature(temp, 'F', 'K'), "K")
    elif choice == '5':
        print("Result:", convert_temperature(temp, 'K', 'C'), "°C")
    elif choice == '6':
        print("Result:", convert_temperature(temp, 'K', 'F'), "°F")
    else:
        print("Invalid choice! Please select a valid option.")
        continue
    