import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import cartopy.crs as ccrs
import cartopy.feature as cfeature

#sample data (replace here with your data)=======
data = np.random.rand(72, 10, 80, 100) #(time, pressure level, lat, lon)
press = np.arange(100, 1100, 100)
lat = np.linspace(20, 60, 80)
lon = np.linspace(100, 150, 100)
#================================================

"""
This function creates a colormap of the data at every 3 hrs
#start: time index to start mapping
#end: time index to end
#p: pressure level where you want to plot (e.g. 850, 500)
#(end - start) must be within 24 hrs
"""

def cmap_pressure_level_3hr(start, end, p):
    if end - start > 24:
        raise ValueError('The time extent must be within 24 hrs')
    x = np.where(press==p)[0]
    if len(x) == 0:
        raise ValueError('The pressure input was not found')
    x = x[0]
    
    fig, axes = plt.subplots(2, 4, figsize=(16, 9),
                             subplot_kw={"projection": ccrs.PlateCarree()})
    j = 0
    k = 0
    time = -3

    y = data[start:end, x, :, :]
    vmin = np.min(y)
    vmax = np.max(y)
    levels = np.linspace(vmin, vmax, 31)
    for i in range(start, end, 3):       # time index
        ax = axes[k, j]
        time += 3
        j += 1
        if j == 4:
            k += 1
            j = 0

        # Add coastlines and land
        ax.coastlines(resolution='10m')
        ax.add_feature(cfeature.BORDERS)
        ax.add_feature(cfeature.LAND, facecolor="lightgray")
        ax.add_feature(cfeature.OCEAN, facecolor="lightblue")

        # Set map extent: [min_lon, max_lon, min_lat, max_lat]
        ax.set_extent([lon.min(), lon.max(), lat.min(), lat.max()], crs=ccrs.PlateCarree())

        cf = ax.contourf(lon, lat, data[i, x, :, :], 31, cmap='nipy_spectral',
                          transform=ccrs.PlateCarree(), levels=levels)

        ax.set_title(f'{time}:00', size=7)
        ax.set_xlabel('Longitude')
        ax.set_ylabel('Latitude')

        #turn on the grids on the map
        gl = ax.gridlines(
        crs=ccrs.PlateCarree(),
        draw_labels=True,
        linewidth=0.6,
        color='gray',
        alpha=0.6,
        linestyle='--'
        )

        #put tickers of the grids
        gl.top_labels = False
        gl.right_labels = False
        gl.xlocator = mticker.FixedLocator(np.arange(lon.min(), lon.max(), 10))
        gl.ylocator = mticker.FixedLocator(np.arange(lat.min(), lat.max(), 10))
        gl.xlabel_style = {'size': 7}
        gl.ylabel_style = {'size': 7}

    plt.tight_layout(rect=[0, 0.2, 1, 1])
    cbar_ax = fig.add_axes([0.2, 0.15, 0.6, 0.03]) 
    fig.colorbar(cf, cax=cbar_ax, label='label', orientation='horizontal')
    fig.suptitle(f'sample data at {p} hPa')
    plt.show()