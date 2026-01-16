from astropy.io import fits
import numpy as np
import matplotlib.pyplot as plt

# open FITS file
hdul = fits.open("grp_proj_kavalur.fits")
data = hdul[0].data
hdr  = hdul[0].header

# reconstruct wavelength axis
crval = hdr['CRVAL1']
cdelt = hdr['CDELT1']
npts  = len(data)

wavelength = crval + cdelt * np.arange(npts)

# plot
plt.figure(figsize=(8,4))
plt.plot(wavelength, data, lw=1)
plt.xlabel(r"Wavelength ($\AA$)", fontsize = 16)
plt.ylabel(" Relative Flux", fontsize = 16)
plt.title("Kurucz (2003) model spectrum for B2V type",fontsize = 16)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('kurucz 2003 plot.png')
plt.show()
