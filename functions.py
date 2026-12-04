
def circle_area(radius):
    pi = 3.14159
    area = pi * radius ** 2
    return area


def calculate_tax(money, tax):
    total_due = money + (money * tax)
    return total_due


def temperature(fahrenheit):
    celsius = (fahrenheit - 32) * (5 / 9)
    return celsius


radius = float(input("Enter the radius: "))
area = circle_area(radius)
print(f"{area:.2f}")


money = float(input("Enter the amount of money: "))
tax = float(input("Enter the tax rate (example: 6 for 6%): ")) / 100
total = calculate_tax(money, tax)
print(f"{total:.2f}")


fahrenheit = float(input("Enter Fahrenheit: "))
celsius = temperature(fahrenheit)
print(celsius)
