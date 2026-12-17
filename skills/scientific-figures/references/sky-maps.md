# Colormaps and sky maps

- Prefer `coolwarm` for differences and mean-zero fields, including HEALPix maps of those quantities. Set symmetric color limits about zero, such as `vmin=-limit, vmax=limit` in Matplotlib or `min=-limit, max=limit` in `healpy.mollview`. Use the same limit across panels that are meant to be compared directly.
- For other HEALPix maps, prefer `viridis` or another perceptually uniform sequential colormap for a one-directional scale. Use `RdYlBu_r` when a meaningful midpoint calls for a diverging scale.
- Mask unobserved pixels or mark them as `healpy.UNSEEN`. Set `badcolor="#e2e2e2"` in `healpy.mollview` to show those pixels in light gray.
- Prefer `healpy.mollview` for a full-sky view. Keep the map free of visible grid lines by calling `healpy.graticule(alpha=0)` after plotting. This keeps the black outline of the projection.
- For an SPT map whose full footprint lies in the lower half of the displayed projection, crop the sky axes to save space with `map_ax.set_ylim(top=0)`. Check that the crop retains the full footprint.
