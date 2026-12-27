"""Independent finite-aperture audit directly in physical coordinates."""

from flint import arb, ctx

ctx.prec = 144


def check(test, msg):
    if not test:
        raise ValueError(msg)


def xy(t, s):
    d = 2 * (-t).exp()
    return 2 - d, 6 - d * s.sinh()


def arc(t0, s0, t1, focus):
    x, y = xy(t0, s0)
    X, Y = focus
    end, _ = xy(t1, s0)
    a = ((X - x) ** 2 + (Y - y) ** 2).sqrt() - (Y - y)
    return x, end, X, Y, a


def design(K=128, shift="0.72"):
    w = arb(2).log()
    L = arb(3).asinh() - arb("0.91") * w
    ell = arb("0.45") * w / K
    base = [L + arb("1.03") * i * ell for i in range(K)]
    end = arb("0.85") * w
    target = (arb(2), arb(6))
    first = [
        arc(i * ell, b + ell, (i + 1) * ell, xy(arb("0.925") * w, b + arb("1.05") * ell))
        for i, b in enumerate(base)
    ]
    mid = arc(K * ell, L + arb("0.90") * w, end, target)
    back = [
        arc(end + i * ell / 3, b + arb(shift) * ell, end + (i + 1) * ell / 3, target)
        for i, b in enumerate(base)
    ]
    return first + [mid] + back


def height(c, x):
    _, _, X, Y, a = c
    return Y + (a * a - (X - x) ** 2) / (2 * a)


def line(c, x):
    _, _, X, Y, a = c
    tangent = (X - x) / a
    m = (tangent**2 - 1) / (2 * tangent)
    return m, Y - m * X


def audit(cs, b="0.25"):
    limit = arb(b)
    check(cs[0][0].contains(0) and cs[-1][1].contains(1), "outer aperture")
    for p, q in zip(cs, cs[1:]):
        check(p[1].overlaps(q[0]), "seam")
    maximum = arb(0)
    for i, p in enumerate(cs):
        x, end, X, Y, a = p
        check(a > 0 and x < end < X and (X - end) / a > 1, "arc")
        check(height(p, x) > 0 and height(p, end) < 6, "height")
        rays = [line(p, x), line(p, end)]
        if not (X == 2 and Y == 6):
            for m, h in rays:
                e = (6 - h) / m - 2
                check(e > 0 and e < limit, "receiver")
                maximum = maximum.max(e)
        for q in cs[i + 1 :]:
            u, v, _, _, a2 = q
            values = []
            for m, h in rays:
                y0 = m * u + h - height(q, u)
                y2 = m * v + h - height(q, v)
                values.extend([y0, y2, (y0 + y2) / 2 - (v - u) ** 2 / (4 * a2)])
            check(
                all(z > 0 for z in values) or all(z < 0 for z in values),
                "blocked or undecided",
            )
    return maximum


if __name__ == "__main__":
    cs = design()
    e = audit(cs, "0.011")
    print(
        "arcs", len(cs), "pairs", len(cs) * (len(cs) - 1) // 2, "max target offset", e
    )
    for name, shift, b in [
        ("short receiver", "0.72", "0.010"),
        ("misplaced return slots", "1.12", "0.011"),
    ]:
        try:
            audit(design(shift=shift), b)
        except ValueError as error:
            print("rejected", name, error)
        else:
            raise RuntimeError("control passed")

    # Actual interior crossing by opposite signs, not just failure to certify.
    bad = design(shift="1.12")
    p, q = bad[64], bad[193]
    m, h = line(p, (p[0] + p[1]) / 2)
    check(
        m * q[0] + h > height(q, q[0]) and m * q[1] + h < height(q, q[1]), "no crossing"
    )
    print("opposite signs certify intersection with a later facet")
