# -*- coding: utf-8 -*-
# Imports nécessaires et choix du nombre de simulations

import numpy as np
import numpy.random as rd
import matplotlib.pyplot as plt

N = 10000

# Simulation de N mesures d'une grandeur dont la dispersion est caractérisée
# par une incertitude-type : on utilise une distribution gaussienne :

r0 = 0.2344
u_r0 = 0.01  # incertitude-type associée à r0

r0_sim = r0 + u_r0 * rd.normal(0, 1, N)
# => tableau de N valeurs, gaussienne centrée sur r0 d'écart-type u_r0

# N calculs de la grandeur d'intérêt :
n_calc_sim = (1 - r0_sim) / r0_sim

# Visualisation de la variabilité de la grandeur calculée :
plt.hist(n_calc_sim, bins='rice')
plt.xlabel("Grandeur calculée simulée")
plt.ylabel("Nombre d'apparitions")
plt.grid()
plt.show()

# Caractérisation de la grandeur d'intérêt : moyenne et écart-type
n_calc_moy = np.mean(n_calc_sim)
u_n_calc = np.std(n_calc_sim, ddof=1)

print("L'estimateur de n_calc est :", n_calc_moy)
print("L'incertitude-type u(g_calc) associée est :", u_n_calc)

# Comparaison à une grandeur de référence avec l'écart normalisé (z-score) :
n_calc_ref = 3
z = abs(n_calc_moy - n_calc_ref) / u_n_calc

print("L'écart normalisé est z =", z)
# NB : z < 2 => les mesures sont compatibles.
