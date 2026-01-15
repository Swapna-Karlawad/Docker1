# Temperature.py

def temperature_details():
    celsius = int(input("Enter Temperature in Celsius: "))
    fahrenheit = int(input("Enter Temperature in Fahrenheit: "))

    print("\n==== TEMPERATURE DETAILS ====")
    print("Celsius     :", celsius)
    print("Fahrenheit  :", fahrenheit)

    if celsius < 0:
        print("Warning: Temperature is below freezing!")
    else:
        print("Temperature is normal.")


if __name__ == "__main__":
    temperature_details()
