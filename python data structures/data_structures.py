import math
from collections import Counter

# Question 1 : Multiplier tous les éléments d'une liste
sample_list_1 = [2, 3, 6]
result_1 = math.prod(sample_list_1)
print("Q1 Result =", result_1)


# Question 2 : Trier une liste de tuples par ordre croissant selon le dernier élément
sample_list_2 = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
result_2 = sorted(sample_list_2, key=lambda item: item[-1])
print("Q2 Result =", result_2)


# Question 3 : Combiner deux dictionnaires en additionnant les valeurs des clés communes
d1 = {'a': 100, 'b': 200, 'c': 300}
d2 = {'a': 300, 'b': 200, 'd': 400}
result_3 = dict(Counter(d1) + Counter(d2))
print("Q3 Result =", result_3)


# Question 4 : Générer un dictionnaire {i: i*i} pour i de 1 à n inclus
n = 8
result_4 = {i: i * i for i in range(1, n + 1)}
print("Q4 Result =", result_4)


# Question 5 : Trier une liste de tuples selon leur élément float (ordre décroissant)
sample_list_5 = [('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5')]
result_5 = sorted(sample_list_5, key=lambda item: float(item[1]), reverse=True)
print("Q5 Result =", result_5)


# Question 6 : Créer un set, le parcourir, ajouter et supprimer des éléments
# Créer un set
my_set = {0, 1, 2, 3, 4}
print("Q6 Set initial =", my_set)

# Parcourir le set
for item in my_set:
    print(item, end=" ")
print()

# Ajouter des éléments
my_set.add(5)
my_set.update([6, 7])
print("Après ajout =", my_set)

# Supprimer des éléments
my_set.discard(2)
my_set.remove(0)
print("Après suppression =", my_set)
