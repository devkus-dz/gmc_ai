import os
import numpy as np

# Construire le chemin exact vers le CSV situé dans le même dossier que ce script
current_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_dir, "Loan_prediction_dataset.csv")

# Ouvrir le fichier CSV
file = open(file_path, mode="r", encoding="utf-8")

# Charger la colonne LoanAmount (index 8) en ignorant l'en-tête
loan_amounts = np.genfromtxt(file, delimiter=",", skip_header=1, usecols=8)

# Fermer le fichier après la lecture
file.close()

# Filtrer les valeurs manquantes (NaN) pour calculer les statistiques
valid_loan_amounts = loan_amounts[~np.isnan(loan_amounts)]

# Calculer la moyenne, la médiane et l'écart-type
mean_loan = np.mean(valid_loan_amounts)
median_loan = np.median(valid_loan_amounts)
std_loan = np.std(valid_loan_amounts)

print(f"Mean: {mean_loan:.2f}")
print(f"Median: {median_loan:.2f}")
print(f"Standard Deviation: {std_loan:.2f}")
