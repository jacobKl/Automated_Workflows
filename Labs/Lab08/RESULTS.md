# Solutions

## One map / figure

Coherence varies a lot, both along the transect and in the picture in general. We gave multiple high white patches but also dark low patches. Relative LOS is empty because usable AOI is only 4.5% for QC 0.35 and 2.9% for QC 0.55. Both of these products are rejected.

### Q35

![](maps_q35.png)

rejected. Coverage below the threshold after applying the coherence mask and reference component

Attempt attempt-ae2abd46aa8d41249564ccf5886799c0. Coherence at least 0.35. Usable AOI fraction 4.5%. Reference pixels 29106. Unwrapping component 13. Excluded seam pixels 0.

---

### Q55

![](maps_q55.png)

rejected. Coverage below the threshold after applying the coherence mask and reference component

Attempt attempt-ae2abd46aa8d41249564ccf5886799c0. Coherence at least 0.55. Usable AOI fraction 2.9%. Reference pixels 17834. Unwrapping component 13. Excluded seam pixels 0.

## SQL

```sql
SELECT p.attempt_id,
       json_extract(r.normalized_json,'$.backend') AS backend,
       json_extract(r.normalized_json,'$.pair.reference') AS reference_day,
       json_extract(r.normalized_json,'$.pair.secondary') AS secondary_day,
       q.assessment_id,
       json_extract(q.policy_json,'$.minimum_coherence') AS minimum_coherence,
       json_extract(q.metrics_json,'$.valid_pixels') AS usable_pixels,
       q.outcome
FROM scientific_qc_assessments AS q
JOIN processing_attempts AS p ON p.attempt_id = q.attempt_id
JOIN processing_requests AS r ON r.request_id = p.request_id
ORDER BY q.assessment_id;
```

![](sql.png)

## A short explanation of one difference between the routes or between two QC settings. Point to evidence from your maps or run records.

*Predict what will happen to the number of usable pixels and the processing attempt ID. Then run the assessment again.*

The number will fall, if we require higher coherence value less usable pixels will be present. It happens and is confirmed by two december reports.

*Coherence at least 0.35. Usable AOI fraction 4.5%. Reference pixels 29106.*

vs

*Coherence at least 0.55. Usable AOI fraction 2.9%. Reference pixels 17834.*

*Now predict what would happen if you changed snap.coh_range or bursts.window in your configuration and prepared a new batch.*

I think we would need additional run and different result product when changing those two params. While changing the coherence we just change the mask on some result. Changing coh_range or bursts would need entire re-run to obtain product we can later mask / work on.