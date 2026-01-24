import numpy as np
import matplotlib.pyplot as plt
from astropy.time import Time
import matplotlib.lines as mlines

# data
mjd = np.array([58130,58181,58507,60720,60772,59648,
                58912,61038,59285,60372,60403,59988])

cew = np.array([-9.8,-7.7,-7.9,-2.8,-6.2,-3.6,
                -9.6,-12.2,-10.7,-8.8,-8.1,-4.5])

dE = np.array([11.35,9.08,14.12,np.nan,13.42,np.nan,
               11.21,12.21,7.90,9.75,28.67,np.nan])

dA = np.array([52.56,55.62,54.04,26.31,49.20,19.65,
               np.nan,np.nan,25.30,np.nan,9.56,6.68])

# date labels for 1st plot
dates = Time(mjd, format='mjd').to_datetime()
labels = np.array([d.strftime("%d%b%y") for d in dates])

# fig(subplts)
fig, (ax1, ax2) = plt.subplots(
    2, 1, figsize=(8, 10), sharex=True
)

#Plot 1: ew_c vs mjd 
for i in range(len(mjd)):
    ax1.scatter(mjd[i], cew[i], color='red', alpha=0.7, s=80)
    x_shift = -40 if i % 2 == 0 else 40
    ax1.text(
        mjd[i] + x_shift, cew[i] + 0.2,
        labels[i],
        ha='center', va='top',
        fontsize=8, color='red', alpha=0.7
    )

ax1.invert_yaxis()
ax1.set_ylabel(r"Corrected H$\alpha$ EW ($\AA$)", fontsize=14)
ax1.grid()

#Plot 2: delta_lambda vs mjd 
for i in range(len(mjd)):

    # Vertical connection line (same epoch)
    if not np.isnan(dE[i]) and not np.isnan(dA[i]):
        ax2.vlines(
            x=mjd[i],
            ymin=min(dE[i], dA[i]),
            ymax=max(dE[i], dA[i]),
            color='gray',
            alpha=0.6,
            linewidth=1
        )

    # Emission
    if not np.isnan(dE[i]):
        ax2.scatter(
            mjd[i], dE[i],
            marker='^', s=80, color='blue'
        )

    # Absorption
    if not np.isnan(dA[i]):
        ax2.scatter(
            mjd[i], dA[i],
            marker='o', s=80, color='darkgreen'
        )

ax2.set_xlabel("Modified Julian Date (MJD)", fontsize=14)
ax2.set_ylabel(r"$\Delta\lambda_a,\ \Delta\lambda_e$", fontsize=14)
ax2.grid()


legend_elements = [
    mlines.Line2D([], [], marker='^', color='blue',
                  linestyle='', markersize=9,
                  label=r'$\Delta\lambda_e$ (Emission)'),
    mlines.Line2D([], [], marker='o', color='darkgreen',
                  linestyle='', markersize=9,
                  label=r'$\Delta\lambda_a$ (Absorption)')
]

ax2.legend(handles=legend_elements, loc='upper right', fontsize=9)

plt.tight_layout()
plt.show()
