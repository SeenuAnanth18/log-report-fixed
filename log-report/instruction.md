# Access log report

There is an Apache-style access log at `/app/access.log`.

Write and run a script (any language available in the environment) that parses
the log and writes a JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these three keys:

- `total_requests` — the total number of requests (non-empty lines) in the log.
- `unique_ips` — the number of distinct client IP addresses across all requests.
- `top_path` — the request path (e.g. `/index.html`) that was requested most
  often. If several paths are tied for the most requests, any one of the tied
  paths is acceptable.

## Success criteria

Your solution is complete when all of the following are true:

1. `/app/report.json` exists and contains valid JSON.
2. The JSON is an object with exactly the keys `total_requests`, `unique_ips`,
   and `top_path` — no extra and no missing keys.
3. `total_requests` equals the number of non-empty lines in `/app/access.log`.
4. `unique_ips` equals the number of distinct client IP addresses (the first
   whitespace-separated field of each log line).
5. `top_path` equals the most frequently requested path, taken from the
   quoted request line (e.g. the `/index.html` in `"GET /index.html HTTP/1.1"`).
