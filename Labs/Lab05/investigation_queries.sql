-- Keep the question, parameters, expected columns, empty-result interpretation and next check.
-- 1. Which expected members have never reached an application attempt?
SELECT m.member_id, m.planned_request_id, m.request_id
FROM batch_members m
WHERE NOT EXISTS (
  SELECT 1 FROM processing_attempts a
  WHERE a.request_id = m.planned_request_id
)
ORDER BY m.member_id;

-- 2. Which request failed or stopped and later produced a verified result?
SELECT early.request_id,
       early.attempt_id AS earlier_attempt_id,
       early.status AS earlier_status,
       later.attempt_id AS producing_attempt_id,
       later.status AS producing_status
FROM processing_attempts early
JOIN processing_attempts later
  ON later.request_id = early.request_id
 AND later.started_at > early.started_at
WHERE early.status IN ('interrupted', 'failed')
  AND later.status = 'succeeded'
ORDER BY early.request_id, early.started_at, later.started_at;

-- 3. Which succeeded products have no location recorded as available?
-- Write your query here. Explain why this does not establish present filesystem state.

-- 4. Which members rely on old observations?
-- Write your query here. Bind :before and :batch_id; explain the timestamps used.
