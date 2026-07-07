An Apache-style access log is at /app/access.log. Parse it and write a JSON summary to /app/report.json with three keys: total_requests (int), unique_ips (int), and top_path (string — the URL path requested most often).

1. /app/report.json exists and contains valid JSON.
2. total_requests equals the number of non-empty log lines in /app/access.log.
3. unique_ips equals the count of distinct client IP addresses in the log.
4. top_path equals the URL path that appears most often in the log.
