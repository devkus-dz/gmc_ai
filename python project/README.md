# Calculatrice Orientée Objet en Python (`Calculator`)

Une application de calculatrice extensible développée en Python selon les principes de la programmation orientée objet (POO). Elle prend en charge les opérations arithmétiques de base ainsi que des fonctions mathématiques avancées grâce à la bibliothèque standard `math`.

---

## Fonctionnalités

* **Architecture extensible** : Les opérations sont stockées dynamiquement dans un dictionnaire (`self.operations`), permettant d'ajouter facilement de nouvelles fonctions mathématiques sans modifier le cœur de la classe.
* **Opérations de base intégrées** : Addition (`+`), soustraction (`-`), multiplication (`*`) et division (`/`).
* **Opérations avancées ajoutées dynamiquement** :
  * Exponentiation (`**`)
  * Racine carrée (`sqrt`)
  * Logarithme (`log`, en base e par défaut ou base personnalisée)
* **Validation et gestion des erreurs stricte** :
  * Vérification de la validité des symboles d'opérations.
  * Contrôle du type des entrées via `isinstance()` (accepte uniquement `int` et `float`).
  * Protection contre les erreurs mathématiques (division par zéro, racine carrée d'un nombre négatif, logarithme hors domaine).

---

## Prérequis et Installation

* **Python 3.8+** (aucune bibliothèque externe n'est requise, le script utilise uniquement le module natif `math`).

1. Placez le code dans un fichier nommé `calculator.py`.
2. Lancez le programme depuis votre terminal :
   ```bash
   python calculator.py
   ```

---

## Architecture du Code

### 1. La classe `Calculator`

| Méthode | Signature | Description |
| :--- | :--- | :--- |
| **`__init__`** | `__init__(self)` | Initialise l'attribut `self.operations` (dictionnaire) avec les 4 opérations arithmétiques de base (`+`, `-`, `*`, `/`). |
| **`add_operation`** | `add_operation(self, symbol, func)` | Vérifie que `func` est appelable (`callable`) et l'associe au symbole donné dans `self.operations`. |
| **`calculate`** | `calculate(self, num1, operation_symbol, num2=None)` | Valide l'opérateur et les types numériques avec `isinstance()`, exécute l'opération correspondante et lève une exception (`ValueError`, `TypeError`, `ZeroDivisionError`) en cas d'erreur. |

### 2. Fonctions mathématiques avancées

Trois fonctions indépendantes s'appuient sur le module `math` et sont enregistrées dans l'instance via `add_operation()` :
* `power(base, exponent)` : Calcule `base` puissance `exponent` avec `math.pow()`.
* `square_root(number)` : Calcule la racine carrée de `number` avec `math.sqrt()` (lève une `ValueError` si `number < 0`).
* `logarithm(number, base=math.e)` : Calcule le logarithme de `number` en base `base` avec `math.log()`.

---

## Exemples d'utilisation

### En mode interactif (Terminal)

```text
Welcome to the Object-Oriented Python Calculator!

Available operations: +, -, *, /, **, sqrt, log
Enter operation symbol (or 'exit' to quit): **
Enter the first number: 2
Enter the second number: 8
The result is: 256

Available operations: +, -, *, /, **, sqrt, log
Enter operation symbol (or 'exit' to quit): sqrt
Enter the first number: 81
The result is: 9
```

### En tant que module dans un autre script Python

Vous pouvez également importer la classe `Calculator` et ajouter vos propres opérations personnalisées (par exemple le modulo `%`) :

```python
from calculator import Calculator

# Initialisation
calc = Calculator()

# Ajout d'une nouvelle opération personnalisée
calc.add_operation("%", lambda a, b: a % b)

# Exécution des calculs
print(calc.calculate(10, "+", 5))   # Affiche : 15
print(calc.calculate(10, "%", 3))   # Affiche : 1
```
