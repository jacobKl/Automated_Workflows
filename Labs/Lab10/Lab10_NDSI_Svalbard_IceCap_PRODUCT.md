# Instantaneous State NDSI product brief — Svalbard ice-cap monitoring

## Question and user

How does snow/ice cover on a Svalbard ice-cap AOI change through the year? A cryosphere analyst should see the latest clear NDSI-based ice/snow fraction and decide whether to inspect that scene.

## Inputs and calculation

Sentinel‑2 L2A (or Landsat SR) over a fixed Svalbard ice-cap AOI. NDSI after [USGS Landsat NDSI](https://www.usgs.gov/landsat-missions/landsat-normalized-difference-snow-index):

NDSI = (G − SWIR1) / (G + SWIR1)

Pixels with NDSI above a fixed threshold (trial: 0.4) and passing SCL screening count as snow/ice. Metric: snow/ice fraction of observed valid AOI pixels (optional: mean NDSI on those pixels).

## Output

Time series of snow/ice fraction (0–1) vs acquisition date UTC, latest usable point marked. One row per update: AOI ID, item ID, fraction, mean NDSI, cloud coverage, usable coverage, attempt ID.

## Update rule

Update when a new scene covers the AOI, aligns to the target grid and passes QC. If late or flagged, keep the last accepted value with date, age and gap reason.

## Quality rule

Hold for review if:

- **cloud coverage** ≥ 20% (AOI SCL cloud/cirrus, trial), or
- **usable coverage** < 0.80 (valid finite NDSI in AOI, trial), or
- **NDSI** mean on snow/ice is missing / out of (−1, 1), or fraction jumps > 0.15 vs the last three accepted updates without a matching coverage change.

Flagged cases: inspect SCL/valid mask and NDSI map before publishing.

## First result

One clear scene: NDSI + snow/ice mask + valid mask; then a year-spanning fraction series from at least two real acquisitions with QC fields attached.

## Optional alarm

Email when two consecutive QC-passed fractions are both ≥ 0.10 above or below the median of the three accepted updates before the first crossing (trial).

> NDSI ice-cap review for {aoi_id}, {acquisition_utc}: two updates {direction} baseline fraction by ≥ 0.10. QC: {report_link_or_attempt_id}.
