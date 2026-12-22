"""Draws the hero: four lines that enter tangled and leave straight. Prints SVG paths."""
import math, random
random.seed(37)
OUT = [75, 165, 255, 345]
def turn(a, b, c):
    d = abs(math.atan2(b[1]-a[1], b[0]-a[0]) - math.atan2(c[1]-b[1], c[0]-b[0]))
    return min(d, 2*math.pi-d)
def points(i):
    while True:                                       # random walk without sharp corners
        p = [(-90, 60+i*100), (30, 60+i*100+random.randint(-40, 40))]
        for _ in range(400):
            if len(p) == 10: break
            q = (random.uniform(60, 690), random.uniform(25, 395))
            if 170 < math.dist(p[-1], q) < 380 and turn(p[-2], p[-1], q) < 1.75: p.append(q)
        end = (880, OUT[i])
        if len(p) == 10 and p[-1][0] < 700 and turn(p[-2], p[-1], end) < .9 and abs(p[-1][1]-OUT[i]) < 130:
            return p + [end, (1000, OUT[i]), (1500, OUT[i])]
def path(p):
    d = f"M{p[0][0]:.0f} {p[0][1]:.0f}"
    for j in range(len(p)-1):                         # Catmull-Rom to Bezier
        a, b, c, e = p[max(j-1, 0)], p[j], p[j+1], p[min(j+2, len(p)-1)]
        L = math.dist(b, c)
        def tan(u, v): m = math.dist(u, v) or 1; return (v[0]-u[0])/m*L*.36, (v[1]-u[1])/m*L*.36
        t1, t2 = tan(a, c), tan(b, e)
        if c[1] == e[1]: t2 = (L*.45, 0)
        if b[1] == c[1]: t1 = (L*.36, 0)
        d += "C" + " ".join(f"{v:.0f}" for v in (b[0]+t1[0], b[1]+t1[1], c[0]-t2[0], c[1]-t2[1], *c))
    return d
for i, n in enumerate("abcd"):
    print(f'<path class="ln {n}" vector-effect="non-scaling-stroke" d="{path(points(i))}"/>')
