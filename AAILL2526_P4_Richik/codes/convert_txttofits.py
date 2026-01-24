#Convert txt to fits using the code below

import numpy as np
from astropy.io import fits

# load ASCII data (2 columns: wavelength, flux)
data = np.loadtxt("grp_proj_kavalur.txt")

wavelength = data[:, 0]
flux = data[:, 1]

# create 1D FITS image (IRAF-friendly)
hdu = fits.PrimaryHDU(flux)

# optional but useful header keywords
hdu.header['CRVAL1'] = wavelength[0]          # starting wavelength
hdu.header['CDELT1'] = wavelength[1] - wavelength[0]  # wavelength step
hdu.header['CTYPE1'] = 'WAVELENGTH'
hdu.header['CUNIT1'] = 'Angstrom'

# write FITS file
hdu.writeto("grp_proj_kavalur.fits", overwrite=True)
