# Lab 06 investigation

Name and package version: agh-eo-processing / eo_processing 1.0.0

## Common exercise

Expected requests, first-run attempts, second-run attempts: 6 expected requests. First run created 6 attempts. Second run created 0 new attempts because verified outputs were reused.

Why six requests are not six acquisition dates: The demo uses 3 Sentinel-2 scenes (2025-06-04, 2025-06-05, 2025-06-10) and 2 AOIs (river and east). That gives 6 requests from only 3 acquisition dates.

How a third input band enters the processing interface: 
The product declaration needs to change, the only requirement is to add  another entry to required_bands in product implementation. The rest is already handled, no need to edit the core files.

Cloudy/clear river comparison: raw coverage, usable coverage, candidate water area:
- 4 June, 47%
- 5 June, 100%
Usable coverage differs a lot so that change in candidate water area is not credible nor true.

What disabling cloud screening changed, and what this means scientifically: 

Treating clouds as valid pixels causes the usable coverage to skyrocket, but that approach will produce wrong results.

Effect of changing the MNDWI threshold; request identity evidence: 
Changing the MNDWI threshold causes change in candidate water area.

QC policy change: assessment IDs before/after, and processing-attempt count: 

There are 13 assesments in total, seven with minimum_valid_fraction 0.5. And the rest (six) with minimum_valid_fraction 0.995.

One useful SQL query and what its actual output tells me: 

```sql
SELECT attempt_id,
       json_extract(receipt_json,'$.metrics.product_metrics.candidate_water_area_m2') AS candidate_water_area_m2,
       json_extract(receipt_json,'$.metrics.product_metrics.observed_area_m2') AS observed_area_m2,
       json_extract(receipt_json,'$.metrics.valid_fraction') AS valid_fraction
FROM processing_attempts
WHERE status='succeeded' AND json_extract(receipt_json,'$.contract')='optical-product-v1';
```

This output tells us about the processing attempts performed and their water area, observed area and valid fraction results.

## My scientific product

Question and link to the science plan: 
River and open water NDTI comparison between Wisła river and Lake in Dobczyce.

Exact commands for acquisition/registration, planning, processing, assessment and report:

```bash
python -m eo_processing acquire --config config/personal_acquisition.json --destination work/personal/inputs
python -m eo_processing register --database work/personal/catalogue.sqlite --bundle work/personal/inputs
python -m eo_processing register --database work/personal/catalogue.sqlite --bundle work/demo/inputs
python -m eo_processing plan --config config/personal_batch.json --out work/personal/batch.json
python -m eo_processing run --manifest work/personal/batch.json
python -m eo_processing assess --manifest work/personal/batch.json --minimum-valid-fraction 0.5
python -m eo_processing report --manifest work/personal/batch.json --out work/personal/report
python -m eo_processing run --manifest work/personal/batch.json
python -m eo_processing plan --config config/personal_batch_threshold015.json --out work/personal/batch_threshold015.json
python -m eo_processing run --manifest work/personal/batch_threshold015.json
python -m eo_processing report --manifest work/personal/batch_threshold015.json --out work/personal/report_threshold015
python -m eo_processing check-core
```

Input bundle: manifest path, source item IDs, band list, checksums and where the retained subset files can be accessed:
- Dobczyce `work/personal/inputs/` items `S2C_T34UDA_20250605T095638_L2A`, `S2B_T34UDA_20250610T095316_L2A`; bands red, green, swir16, scl
- Wisła reuses `work/demo/inputs/` river subsets for the same two items (same bands)

Extension path/version, configuration paths and frozen manifests:
- `extensions/my_product.py`
- `config/personal_acquisition.json`, `config/personal_batch.json`, `config/personal_batch_threshold015.json`
- `work/personal/batch.json`, `work/personal/batch_threshold015.json`
- `work/personal/report/`, `work/personal/report_threshold015/`

Repeat/reuse evidence and changed-request evidence:
- Second run of the batch.json launched 0 new attempts
- Changin the water threshold created a new request

Scientific finding, usable coverage and a suspected false detection or limitation:
| member | usable | mean_ndti | water_px |
|---|---:|---:|---:|
| wisla-20250605 | 0.987 | −0.067 | 574 |
| dobczyce-20250605 | 0.986 | −0.257 | 7199 |
| wisla-20250610 | 0.985 | −0.091 | 610 |
| dobczyce-20250610 | 0.988 | −0.283 | 7212 |

On both dates Wisła NDTI is higher with high usable coverage. Mean NDTI suggests that both Wisla and Lake Dobczyce is moderately clean, without turbidity. With higher score for Dobczyce Lake obviously. Both dates for both subjects offer high usable coverage and relatively stable water pixels amount.