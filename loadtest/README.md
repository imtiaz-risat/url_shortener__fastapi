# Load testing

## 1. One-time setup

```powershell
uv tool install locust
```

## 2. Start the app

With resource limits (edit `compose.limited.yml` to change them):

```powershell
docker compose -f compose.yml -f compose.limited.yml up -d --build
docker compose -f compose.yml -f compose.limited.yml exec api uv run alembic upgrade head
```

Without limits: use `-f compose.yml` only. After changing limits, re-run the `up -d --force-recreate` form so they apply:

```powershell
docker compose -f compose.yml -f compose.limited.yml up -d --force-recreate
```

## 3. (Optional) Seed 100k rows

```powershell
docker compose exec -T db psql -U user -d shortener_db -c "INSERT INTO shorturls (short_url, long_url) SELECT 'shortnd.xyz/' || substr(md5(i::text), 1, 7), 'https://example.com/seed/' || i FROM generate_series(1, 100000) AS i; ANALYZE shorturls;"
```

Remove it again:

```powershell
docker compose exec -T db psql -U user -d shortener_db -c "DELETE FROM shorturls WHERE long_url LIKE 'https://example.com/%';"
```

## 4. Run a test

```powershell
New-Item -ItemType Directory -Force results | Out-Null
locust -f loadtest/locustfile.py --host http://localhost:8000 --headless `
  -u 200 -r 20 -t 90s --csv results/c0_u200 --html results/c0_u200.html
```

`-u` users, `-r` users started per second, `-t` duration. Outputs: `results/c0_u200.html` (report) and `results/c0_u200_stats.csv` (numbers).

Only one endpoint (tags are `redirect` and `shorten`):

```powershell
locust -f loadtest/locustfile.py --host http://localhost:8000 --headless -u 100 -r 20 -t 60s --tags shorten
```

Step-up (find where throughput stops growing):

```powershell
foreach ($u in 50, 100, 200, 400, 800) {
  locust -f loadtest/locustfile.py --host http://localhost:8000 --headless -u $u -r 20 -t 90s `
    --csv results/c0_step_u$u --html results/c0_step_u$u.html
}
```

Interactive UI instead: run `locust -f loadtest/locustfile.py --host http://localhost:8000` and open http://localhost:8089.

## 5. Record container CPU and memory during a run

Run this in a second terminal, then stop it with Ctrl+C when the test ends:

```powershell
while ($true) {
  $t = Get-Date -Format o
  docker stats --no-stream --format "{{.Name}},{{.CPUPerc}},{{.MemUsage}}" | ForEach-Object { "$t,$_" } | Add-Content results/c0_stats_u200.csv
  Start-Sleep 1
}
```

CPU is a percent of one core, so with a 0.5 CPU limit the ceiling is about 50%.

## 6. Check for crashes

```powershell
docker inspect -f "{{.Name}} oom={{.State.OOMKilled}} restarts={{.RestartCount}}" url_shortener postgres_db
```
