
n, p, m = map(int, input().split())

departures = [[0] * m for _ in range(n)]
arrivals = [[0] * m for _ in range(n)]

for _ in range(p):
    a = list(map(int, input().split()))

    # Find the first scheduled building
    prev = 0

    for i in range(m):
        curr = a[i]

        if curr == 0:
            continue

        if prev != 0 and prev != curr:
            # Movement happens in transition i-1
            departures[prev - 1][i - 1] += 1
            arrivals[curr - 1][i - 1] += 1

        prev = curr

ans = 0

for b in range(n):
    total_departures = 0
    total_arrivals = 0
    required = 0

    for t in range(m - 1):
        total_departures += departures[b][t]

        # Only arrivals from earlier transitions are available
        required = max(
            required,
            total_departures - total_arrivals
        )

        total_arrivals += arrivals[b][t]

    ans += max(0, required)

print(ans)