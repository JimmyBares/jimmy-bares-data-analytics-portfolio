-- Practice query based on the table named in the submitted SQL exercises.
-- It groups incident rows by week; the source dataset was not included.
SELECT
    CAST(DATE_TRUNC('week', CAST(date AS TIMESTAMP)) AS DATE) AS week_start,
    COUNT(*) AS incident_count
FROM tutorial.sf_crime_incidents_2014_01
GROUP BY 1
ORDER BY 1;
