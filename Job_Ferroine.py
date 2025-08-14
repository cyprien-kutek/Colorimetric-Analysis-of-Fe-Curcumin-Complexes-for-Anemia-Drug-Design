import numpy as np
import matplotlib.pyplot as plt
from sympy import symbols, Eq, solve

#Données
pourcentages_en_métal = np.array([80, 70, 60, 50, 40, 30, 25, 20, 15, 10, 5])
absorptions = np.array([0.1293, 0.2267, 0.301, 0.3541, 0.4237, 0.5114, 0.5360, 0.4820, 0.3400, 0.2218, 0.1323])
# Déterminer l'indice de séparation entre les deux parties
separation_index = 7 # Vous pouvez ajuster cet indice en fonction de vos données

# Diviser les données en deux parties
pourcentages_partie1 = pourcentages_en_métal[:separation_index]
absorptions_partie1 = absorptions[:separation_index]

pourcentages_partie2 = pourcentages_en_métal[separation_index:]
absorptions_partie2 = absorptions[separation_index:]

# Calculer les droites de régression linéaire pour chaque partie
a1, b1 = np.polyfit(pourcentages_partie1, absorptions_partie1, 1)
a2, b2 = np.polyfit(pourcentages_partie2, absorptions_partie2, 1)

x = symbols('x')

# Définir les équations des droites de régression
equation_partie1 = Eq(a1 * x + b1, a2 * x + b2)

# Résoudre l'équation pour obtenir l'abscisse de l'intersection
intersection_x = solve(equation_partie1, x)[0]

# Tracer l'absorption en fonction du pourcentage en ligands
plt.plot(pourcentages_en_métal, absorptions, marker='o', linestyle='-', color='b', label='Données expérimentales')

# Tracer les droites de régression linéaire pour chaque partie
plt.plot(pourcentages_partie1, a1 * pourcentages_partie1 + b1, linestyle='--', color='r', label='Régression Partie 1')
plt.plot(pourcentages_partie2, a2 * pourcentages_partie2 + b2, linestyle='--', color='g', label='Régression Partie 2')

# Ajouter des étiquettes et un titre
plt.xlabel('Pourcentage en métal')
plt.ylabel('Absorption')
plt.title('Méthode de Job pour la Ferroïne')

# Afficher la légende
plt.legend()

# Afficher le graphique

# Afficher l'abscisse de l'intersection
print(f"L'abscisse de l'intersection entre les deux droites est : {intersection_x.evalf()}")

plt.savefig("Job_Final.pdf")
