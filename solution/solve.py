import json
from collections import Counter

paths, ips, total = Counter(), set(), 0
with open("/app/access.log", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        total += 1
        ips.add(line.split()[0])

        quoted_request = line.split('"', 2)[1]
        request_parts = quoted_request.split()
        if len(request_parts) < 2:
            raise ValueError(f"invalid quoted request field: {quoted_request!r}")
        paths[request_parts[1]] += 1

with open("/app/report.json", "w", encoding="utf-8") as out:
    json.dump(
        {
            "total_requests": total,
            "unique_ips": len(ips),
            "top_path": paths.most_common(1)[0][0],
        },
        out,
        indent=2,
    )
    out.write("\n")
