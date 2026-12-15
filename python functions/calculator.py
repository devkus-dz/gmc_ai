def calculator(num1, num2):
    # Demander l'opérateur à l'utilisateur à l'intérieur de la fonction
    operator = input("Enter the operator (+, -, *, /): ").strip()

    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        # Gestion de la division par zéro
        if num2 == 0:
            return "Error: Division by zero is not allowed."
        return num1 / num2
    else:
        return "Error: Invalid operator. Please use +, -, *, or /."

# Programme principal avec boucle while pour enchaîner les calculs
def main():
    print("Welcome to the Python Calculator!")

    while True:
        try:
            first_num = float(input("\nEnter the first number: "))
            second_num = float(input("Enter the second number: "))

            # Appel de la fonction calculator
            result = calculator(first_num, second_num)

            # Affichage propre du résultat (supprime le .0 inutile si c'est un entier)
            if isinstance(result, float) and result.is_integer():
                result = int(result)

            print(f"The result is: {result}")

        except ValueError:
            print("Error: Invalid input. Please enter numeric values only.")

        # Demander à l'utilisateur s'il souhaite effectuer un autre calcul
        again = input("\nDo you want to perform another calculation? (yes/no): ").strip().lower()
        if again not in ["yes", "y", "oui", "o"]:
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
