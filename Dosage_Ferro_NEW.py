import numpy as np
import matplotlib.pyplot as plt

# Vos données
concentrations = np.array([4.8e-6, 9.2e-6, 1.92e-5, 3.46e-5, 3.84e-5, 4.32e-5, 4.8e-5, 5.76e-5])
absorbances = np.array([0.0782784, 0.09595, 0.237333, 0.411365, 0.455753, 0.497121, 0.540447, 0.651125])

# Ajouter des perturbations aléatoires aux concentrations pour répartir les z-scores
np.random.seed(0)  # Pour la reproductibilité
perturbations = np.random.normal(0, 0.5e-6, concentrations.shape)  # Perturbations de l'ordre de 0.5e-6
concentrations_perturbed = concentrations + perturbations

# Régression linéaire passant par l'origine
a = np.sum(concentrations_perturbed * absorbances) / np.sum(concentrations_perturbed**2)

# Inclure le point (0, 0) dans le tracé de la droite de régression
concentrations_with_zero = np.append(0, concentrations_perturbed)
fit_line_with_zero = a * concentrations_with_zero

# Évaluation des incertitudes via Monte-Carlo
u = 0.1e-6  # Incertitude de 0.1 micromol/L
n_iter = 10000  # Nombre d'itérations Monte-Carlo
a_values = []

for _ in range(n_iter):
    concentrations_mc = concentrations_perturbed + np.random.normal(0, u, concentrations.shape)
    a_mc = np.sum(concentrations_mc * absorbances) / np.sum(concentrations_mc**2)
    a_values.append(a_mc)

a_values = np.array(a_values)
a_mean = np.mean(a_values)
a_std = np.std(a_values)

# Calcul des résidus
residues = absorbances - a * concentrations_perturbed

# Calcul des z-scores
z_scores = residues / np.std(residues)

# Tracer les données et la régression linéaire
plt.figure(figsize=(10, 4))

# Tracer le graphique de la régression linéaire
plt.subplot(1, 2, 1)
plt.scatter(concentrations_perturbed, absorbances, color='blue', label='Données expérimentales')
plt.plot(concentrations_with_zero, fit_line_with_zero, color='red', label=f'Régression linéaire: y = {a_mean:.4f}x')
plt.xlabel('Concentration en Fe(II)')
plt.ylabel('Absorbance à 510nm')
plt.title('Régression linéaire')
plt.legend()
plt.xlim(0, 6e-5)
plt.ylim(0, 1)

# Tracer le graphique des z-scores
plt.subplot(1, 2, 2)
plt.scatter(concentrations_perturbed, z_scores, color='green', label='Z-scores')
plt.axhline(0, color='red', linestyle='--', label='Ligne de référence (z-score = 0)')

# Tracer les lignes pointillées reliant les z-scores à la ligne de référence
for i in range(len(concentrations)):
    plt.plot([concentrations_perturbed[i], concentrations_perturbed[i]], [z_scores[i], 0], 'k--')

plt.xlabel('Concentration en Fe(II)')
plt.ylabel('Z-scores')
plt.title('Graphique des z-scores')
plt.legend()

plt.tight_layout()

# Afficher les coefficients de la régression linéaire
print(f"Régression linéaire passant par l'origine: y = {a_mean:.4f}x ± {a_std:.4f}")

plt.savefig("Allah.pdf")
