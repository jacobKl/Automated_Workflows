# My scientific product

Name: Jakub Klimek

Scientific question:

Is mean NDTI over still water smaller than on running water? Comparison between Wisła River and Dobczyce Lake. 

Product name, method/equation and authoritative source:

NDTI = (red − green) / (red + green), Lacaux et al. (2007), Remote Sensing of Environment.  

```
This lead to a new index: the Normalized Difference Turbidity Index (or NDTI hereafter) which combines DCs of the red and green bands of the electromagnetic spectrum, as follows:
```

https://www.sciencedirect.com/science/article/pii/S0034425706002811


Required bands and why they measure the relevant property:

Red and green bands are needed obviously, additionaly the same bands are needed for NDWI (green swir16) to mask the water.

AOI name(s), exact bbox(es), and reason for selecting them:

- Wisła (river / flowing): [19.91, 50.04, 19.94, 50.06] - demo river reach on the Wisła
- Dobczyce (still water): [20.04, 49.86, 20.07, 49.88] - open-water patch on Jezioro Dobczyckie

Acquisition IDs and dates; why these dates are appropriate:

- `S2C_T34UDA_20250605T095638_L2A` — 2025-06-05
- `S2B_T34UDA_20250610T095316_L2A` — 2025-06-10

Both dates have high usable coverage ~0.98.

Preparation choices: calibration source, target grid, SCL exclusions, domain restrictions:

Collection 1 L2A reflectance (scale/offset from metadata). Target grid 20 m. Default SCL exclusions `[0,1,2,3,7,8,9,10,11]`. Mean NDTI computed only where MNDWI water mask == 1.

Output layers, metric(s), and their units:

`index` - NDTI (unitless); `water` — 1 candidate water / 0 observed non-water / NaN unknown. Metric: `mean_ndti` on water pixels; also water pixel count/area (m²).

One scientifically meaningful parameter to vary:
water_threshold (eg. 0.0 vs 0.15)

What observation or reference could reveal a wrong implementation?
Independent NDTI from a few reflectance pixels; or mean NDTI on water vs land should differ if masking works.

Main limitation or confounding factor:
Some pixels can be wrongly qualified as water, eg. shoreline pixels or wet pixels.