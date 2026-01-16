import numpy as np
import matplotlib.pyplot as plt


mjd1 = np.array([58130,58181,58507,60720,60772])
mjd2 = np.array([
    59648,58912,61038,59285,60372,60403,59988
])

eq1 = np.array([-9.056,-6.953,-7.198,-2.070,-5.456])
eq2 = np.array([-2.861,-8.900,-11.517,-10.017,-8.078,-7.431,-3.780
])

plt.scatter(mjd1,eq1,label='UAGS',s=100)
plt.scatter(mjd2,eq2,label='BESS',s=100)
plt.xlabel("Modified Julian Date (MJD)",fontsize = 16)
plt.ylabel(r"Corrected H$\alpha$ EW ($\AA$)",fontsize = 16)



plt.grid()
plt.tight_layout()
plt.legend(loc='upper left')
plt.title("Long term variation for OT Gem", fontsize = 16)
plt.gca().invert_yaxis()
plt.show()
