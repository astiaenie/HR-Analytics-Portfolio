
-- HR ANALYTICS PROJECT
-- MODULE: WORKFORCE STATUS ANALYSIS

-- 1. Employee Status Distribution

SELECT
    status,
    COUNT(*) AS total_employees,
    ROUND(
        100.0 * COUNT(*) /
        SUM(COUNT(*)) OVER (),
        2
    ) AS percentage
FROM employees
GROUP BY status
ORDER BY total_employees DESC;
