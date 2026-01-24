import numpy as np
import matplotlib.pyplot as plt

mjd1 = np.array([58130,58181,58507,60720,60772])
mjd2 = np.array([59648,58912,61038,59285,60372,60403,59988])

#corrected EW values using photospheric EW = 5.5 Å
eq1 = np.array([-9.756, -7.653, -7.898, -2.770, -6.156])
eq2 = np.array([-3.561, -9.600, -12.217, -10.717, -8.778, -8.131, -4.480])

plt.scatter(mjd1, eq1, label='UAGS', s=100)
plt.scatter(mjd2, eq2, label='BESS', s=100)

plt.xlabel("Modified Julian Date (MJD)", fontsize=16)
plt.ylabel(r"Corrected H$\alpha$ EW ($\AA$)", fontsize=16)

plt.grid()
plt.legend(loc='upper left')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()