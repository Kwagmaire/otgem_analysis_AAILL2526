import numpy as np
import matplotlib.pyplot as plt

mjd1 = np.array([58130,58181,58507,60772,58912,61038,59285,60372,60403])
mjd2 = np.array([58130,58181,58507,60720,60772,59648,59285,60403,59988])

del_lam_e = np.array([11.348,9.076,14.115,13.417,11.21,12.205,7.9,9.748,28.67])
del_lam_a = np.array([52.558,55.619,54.041,26.31,49.197,19.65,25.3,9.557,6.682])

plt.figure(figsize=(6.4, 6))

plt.scatter(mjd1, del_lam_e, label=r"$\Delta\lambda_e$")
plt.scatter(mjd2, del_lam_a, label=r"$\Delta\lambda_a$")

plt.xlabel("Modified Julian Date (MJD)",fontsize = 17)
plt.ylabel(r"$\Delta\lambda_a,\ \Delta\lambda_e$", fontsize = 17)
plt.title("Long-Term Emission and Absorption Line Shifts in OT Gem",fontsize = 17)

plt.grid()
plt.legend()
plt.tight_layout()
plt.show()
