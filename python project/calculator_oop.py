import math

class Calculator:
    def __init__(self):
        # Initialisation du dictionnaire avec les opérations de base
        self.operations = {
            "+": self._add,
            "-": self._subtract,
            "*": self._multiply,
            "/": self._divide
        }

    # Méthodes internes pour les opérations de base
    def _add(self, a, b):
        return a + b

    def _subtract(self, a, b):
        return a - b

    def _multiply(self, a, b):
        return a * b

    def _divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Division by zero is not allowed.")
        return a / b

    def add_operation(self, symbol, func):
        """Ajoute un nouveau symbole d'opération et sa fonction au dictionnaire."""
        if not callable(func):
            raise TypeError("The provided operation must be a callable function.")
        self.operations[symbol] = func

    def calculate(self, num1, operation_symbol, num2=None):
        """Vérifie les entrées, exécute l'opération et lève une exception en cas d'erreur."""
        # 1. Vérifier que le symbole d'opération est valide
        if operation_symbol not in self.operations:
            error_msg = f"Invalid operation symbol: '{operation_symbol}'."
            print(f"Error: {error_msg}")
            raise ValueError(error_msg)

        # 2. Vérifier avec isinstance() que les valeurs sont des nombres (et exclure les booléens)
        is_num1_valid = isinstance(num1, (int, float)) and not isinstance(num1, bool)
        is_num2_valid = num2 is None or (isinstance(num2, (int, float)) and not isinstance(num2, bool))

        if not (is_num1_valid and is_num2_valid):
            error_msg = "Inputs must be numeric values (int or float)."
            print(f"Error: {error_msg}")
            raise TypeError(error_msg)

        # 3. Exécuter la fonction correspondante avec gestion des erreurs mathématiques
        try:
            operation_func = self.operations[operation_symbol]
            # Gère à la fois les opérations à 1 argument (ex: sqrt) et 2 arguments (ex: +, **, log)
            if num2 is None:
                return operation_func(num1)
            return operation_func(num1, num2)
        except Exception as e:
            print(f"Calculation Error: {e}")
            raise

# ==========================================================
# Fonctions séparées pour les opérations mathématiques avancées
# ==========================================================

def power(base, exponent):
    """Calcule l'exponentiation (base^exponent)."""
    return math.pow(base, exponent)

def square_root(number, _=None):
    """Calcule la racine carrée d'un nombre positif ou nul."""
    if number < 0:
        raise ValueError("Cannot calculate the square root of a negative number.")
    return math.sqrt(number)

def logarithm(number, base=math.e):
    """Calcule le logarithme d'un nombre (base e par défaut ou base spécifiée)."""
    if number <= 0:
        raise ValueError("Logarithm is only defined for positive numbers (> 0).")
    if base <= 0 or base == 1:
        raise ValueError("Logarithm base must be positive and different from 1.")
    return math.log(number, base)

# ==========================================================
# Programme principal
# ==========================================================

def main():
    # Création de l'instance et ajout des opérations avancées
    calc = Calculator()
    calc.add_operation("**", power)
    calc.add_operation("sqrt", square_root)
    calc.add_operation("log", logarithm)

    print("Welcome to the Object-Oriented Python Calculator!")

    while True:
        available_ops = ", ".join(calc.operations.keys())
        print(f"\nAvailable operations: {available_ops}")
        op = input("Enter operation symbol (or 'exit' to quit): ").strip().lower()

        if op == "exit":
            print("Goodbye!")
            break

        try:
            num1 = float(input("Enter the first number: "))

            # Pour la racine carrée, un seul nombre suffit
            if op == "sqrt":
                result = calc.calculate(num1, op)
            else:
                prompt_msg = "Enter the base (press Enter for natural log 'e'): " if op == "log" else "Enter the second number: "
                raw_num2 = input(prompt_msg).strip()
                
                if op == "log" and raw_num2 == "":
                    result = calc.calculate(num1, op)
                else:
                    num2 = float(raw_num2)
                    result = calc.calculate(num1, op, num2)

            # Formatage propre des entiers
            if isinstance(result, float) and result.is_integer():
                result = int(result)

            print(f"The result is: {result}")

        except ValueError as ve:
            # Capture les erreurs de conversion float() ou les erreurs mathématiques levées
            if "could not convert" in str(ve):
                print("Input Error: Please enter valid numbers.")
        except Exception:
            # L'erreur détaillée a déjà été affichée par la méthode calculate()
            pass

if __name__ == "__main__":
    main()
