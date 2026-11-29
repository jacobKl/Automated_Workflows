# Lab 06 investigation

Name and package version: agh-eo-processing / eo_processing 1.0.0

## Common exercise

Expected requests, first-run attempts, second-run attempts: 6 expected requests. First run created 6 attempts. Second run created 0 new attempts because verified outputs were reused.

Why six requests are not six acquisition dates: The demo uses 3 Sentinel-2 scenes (2025-06-04, 2025-06-05, 2025-06-10) and 2 AOIs (river and east). That gives 6 requests from only 3 acquisition dates.

How a third input band enters the processing interface:

Cloudy/clear river comparison: raw coverage, usable coverage, candidate water area:

What disabling cloud screening changed, and what this means scientifically:

Effect of changing the MNDWI threshold; request identity evidence:

QC policy change: assessment IDs before/after, and processing-attempt count:

One useful SQL query and what its actual output tells me:

## My scientific product

Question and link to the science plan:

Exact commands for acquisition/registration, planning, processing, assessment and report:

Input bundle: manifest path, source item IDs, band list, checksums and where the retained subset files can be accessed:

Extension path/version, configuration paths and frozen manifests:

Repeat/reuse evidence and changed-request evidence:

Independent check, expected result, measured result and interpretation:

Scientific finding, usable coverage and a suspected false detection or limitation:

Core verification result:

Assistance used and how I verified it:

## Optional debugging clinic

Why the file existed even though the real attempt failed:

My file mode correction, and why it preserves existing bytes:

Verification result, and why the main core still matches the release:

Why the original runner correction needed new manifests while this exercise does not:
