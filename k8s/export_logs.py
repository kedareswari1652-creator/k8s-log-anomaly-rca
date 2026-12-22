import csv, json, sys, time, urllib.parse, urllib.request

start = int(open(sys.argv[1]).read()) * 10**9
end = time.time_ns()
rows = set()
while True:
    q = urllib.parse.urlencode({"query": '{service=~".+"}', "start": start,
                                "end": end, "limit": 5000, "direction": "forward"})
    res = json.load(urllib.request.urlopen("http://localhost:3100/loki/api/v1/query_range?" + q))
    batch = [(int(t), s["stream"]["service"], line)
             for s in res["data"]["result"] for t, line in s["values"]]
    new = set(batch) - rows
    if not new:
        break
    rows |= new
    start = max(t for t, _, _ in batch)

with open(sys.argv[2], "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["timestamp_ns", "service", "log"])
    w.writerows(sorted(rows))
print(len(rows), "lines saved to", sys.argv[2])
