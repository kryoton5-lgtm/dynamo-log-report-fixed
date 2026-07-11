An Apache-style access log is available at `/app/access.log`. Analyze it without
modifying it and write the summary to `/app/report.json`.

The task is complete when all of these success criteria are met:

1. `/app/report.json` exists as a regular file, contains valid UTF-8 JSON, and its
   top-level value is an object.
2. The object contains exactly the keys `total_requests`, `unique_ips`, and
   `top_path`, with no additional or duplicate keys.
3. `total_requests` is a JSON integer equal to the number of all non-empty request
   lines in `/app/access.log`, regardless of HTTP method or response status.
4. `unique_ips` is a JSON integer equal to the number of distinct client IP
   addresses, where the client IP is the first whitespace-separated field of each
   non-empty line.
5. `top_path` is a JSON string equal to the uniquely most frequent request target,
   where the request target is the second whitespace-separated token inside each
   line's quoted request field.
6. `/app/access.log` remains byte-for-byte unchanged.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
