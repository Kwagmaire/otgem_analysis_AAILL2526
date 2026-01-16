import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.cm as cm

#Files & metadata
files = ["spec_58130.csv","spec_58181.csv","spec_58507.csv","spec_60720.csv","spec_60772.csv"]
mjd   = [58130,58181,58507,60720,60772]
ew    = [-4.2,-2.1,-2.3,2.7,-0.6]

spectra = []

#Load spectra 
for f in files:
    df = pd.read_csv(f)
    w  = df.iloc[:,0].values
    fl = df.iloc[:,1].values
    spectra.append((w, fl))

#Build common wavelength grid 
wmin = max(w.min() for w, _ in spectra)
wmax = min(w.max() for w, _ in spectra)
common_wave = np.linspace(wmin, wmax, 2500)

#Plot stacked spectra 
plt.figure(figsize=(6,6))
offset = 0.6
halpha = 6562.8  # Hα line center

#colormap
cmap = cm.get_cmap('turbo', len(spectra))

for i, ((w, fl), m, e) in enumerate(zip(spectra, mjd, ew)):
    color = cmap(i)
    new_flux = np.interp(common_wave, w, fl)
    y = new_flux + i * offset
    plt.plot(common_wave, y, color=color, lw=1)
    plt.text(6580, y.mean()+0.05, f"MJD {m}   EW={e:.2f} Å", fontsize=9, color='black')
    y_ha = np.interp(halpha, common_wave, new_flux) + i*offset
    plt.plot(halpha, y_ha, 'o', color='red', markersize=3)

# H_alpha marker dots
plt.plot([], [], 'o', color='red', markersize=4, label='Hα line')

plt.xlim(6510,6640)
plt.ylim(0.75,3.65)
plt.xlabel("Wavelength (Å)")
plt.ylabel("Normalized Flux")
plt.legend(loc='upper left', fontsize=8)
plt.tight_layout()
plt.savefig('H_alphatimeseries_stacked.png')
plt.show()
