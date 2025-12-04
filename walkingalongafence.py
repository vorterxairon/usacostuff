n, p = map(int, input().split())

# grid large enough for coordinates
grid = [[-1] * 1001 for _ in range(1001)]

# read first point
first_x, first_y = map(int, input().split())
curr_x, curr_y = first_x, first_y

points = [(first_x, first_y)]
for _ in range(p - 1):
    x, y = map(int, input().split())
    points.append((x, y))
points.append((first_x, first_y))    # close loop

dist = 0

# trace full perimeter
for i in range(p):
    cx, cy = points[i]
    nx, ny = points[i + 1]

    # determine direction
    dx = (nx > cx) - (nx < cx)
    dy = (ny > cy) - (ny < cy)

    # walk step-by-step
    while cx != nx or cy != ny:
        grid[cy][cx] = dist
        dist += 1
        cx += dx
        cy += dy

# mark final corner
grid[first_y][first_x] = dist
perimeter = dist

# answer queries
for _ in range(n):
    sx, sy, ex, ey = map(int, input().split())
    a = grid[sy][sx]
    b = grid[ey][ex]
    diff = abs(a - b)
    print(min(diff, perimeter - diff))
