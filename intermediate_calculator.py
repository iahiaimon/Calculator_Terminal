print("Terminal Calculator using Python")


def sum(num1, num2):
    return num1 + num2


def sub(num1, num2):
    return num1 - num2


def mul(num1, num2):
    return num1 * num2


def div(num1, num2):
    return num1 / num2


def modulas(num1, num2):
    return num1 % num2


def squre(num1, num2):
    return num1**num2


def floor(num1, num2):
    return num1 // num2


def multiple_calculation():
    while True:
        num1 = int(input("\nEnter your first number : "))
        operator = input("Enter an operator : ")
        num2 = int(input("Enter your second number : "))

        if operator == "+":
            print(f" Result of {num1} + {num2} = {sum(num1, num2)}")
        elif operator == "-":
            print(f" Result of {num1} - {num2} = {sub(num1, num2)}")
        elif operator == "*":
            print(f" Result of {num1} * {num2} = {mul(num1, num2)}")
        elif operator == "/":
            if num2 == 0:
                print("Can not deivde by 0 ")
            else:
                print(f"\n Result of {num1} / {num2} = {div(num1, num2)}")
        elif operator == "%":
            print(f" Result of {num1} % {num2} = {modulas(num1, num2)}")

        elif operator == "**":
            # result = num1 super num2
            print(f" Result of {num1} ** {num2} = {squre(num1, num2)}")
        elif operator == "//":
            print(f" Result of {num1} // {num2} = {floor(num1 , num2)}")

        else:
            print("Iavalid Input!!")

        print()
        per = input("If you have to calculate more press 1 : ")
        if per == "1":
            continue
        else:
            print("\nYou successfully exit from the calculator terminal")
            break


multiple_calculation()
