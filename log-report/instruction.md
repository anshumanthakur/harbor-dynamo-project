Read `/app/access.log` and write a JSON report to `/app/report.json`.

Success criteria:
1. The output must be valid JSON.
2. The JSON must contain exactly these keys: `total_requests`, `unique_ips`, `top_path`.
3. `total_requests` must be the total number of non-empty log lines processed.
4. `unique_ips` must be the number of distinct client IP addresses in the log.
5. `top_path` must be the request path that appears most often in the log.
