"""Rational checks for the scales and slot clearances; independent limit enclosures."""

from fractions import Fraction as Q
from flint import arb, ctx


def test(x):
    if not x:
        raise ValueError("constant check failed")


def verify(spacing=Q("1.03"), last=Q("0.72"), focus=Q("1.05")):
    T = Q("0.69")
    p = Q("0.987")
    test(p * p * 37 > 36 and Q(".94") ** 2 * 40 < 36)
    test(37 * 73**2 > 36 * 74**2)
    test(1 - Q(2, 1000) - p - Q(2, 1000) > 0)
    loss = (1 - Q(2, 1000) - p - Q(2, 1000)) * T - Q(1, 1000)
    test(loss > Q(".005") and loss / 74 / 1000 / 2000 > Q(1, 10**11))
    # One block; ell/w <= a.
    a = Q(".45") / 10000
    w = Q(".01")
    gap = Q(".925") - Q(".45")
    test(gap * (1 - gap * w / 2) > Q(".46"))
    test(1 < focus and 2 * focus / (1 - 2 * focus * a * w) < 3 * focus)
    deficit = 3 * focus / Q(".46")
    test(1 - deficit * a > 0)
    test(2 * (deficit + 3 * focus * w) / (1 - deficit * a) < 30)
    test(30 * a < Q(".002"))
    drift = Q("2.4")
    test(focus / (1 - 2 * w) / gap < drift)
    test(2 * drift * a < spacing - 1)
    err = Q(".075") * drift
    test(focus + err - spacing < last - Q(1, 3) < last < focus - err)
    test(spacing * Q(".45") + (1 + drift) * a < Q(".50"))
    test(Q(".90") < Q(".91") and Q(".94") - Q(".9") > Q(".004"))
    test(Q("1.91") ** 2 * 40 < 13**2)
    # Floor rounding for the full design.
    test(203 < 500 and 203 < 500**2 and 14000 < 10**5)
    print("bounds on bin loss, normal slopes, slot and block clearances OK")


def limits():
    ctx.prec = 144

    def primitive(d):
        d = arb(d)
        return (d * (36 + d * d).sqrt() + 36 * (d / 6).asinh()) / 2

    geo = primitive(2) - primitive(1) - 6
    point = 7 / (3 * (arb(37).sqrt() + 6))
    test(arb(2).log() > arb(".69"))
    test(point - geo > arb(".00211") and point - geo < arb(".00212"))
    print("geometric", geo, "point", point, "difference", point - geo)

    # Independent integration by convex midpoint and trapezoid brackets.
    def f(i):
        x = 1 + arb(i) / 1024
        return (36 + x * x).sqrt() - 6

    mid = sum(f(2 * i + 1) for i in range(512)) / 512
    top = (sum(f(2 * i) for i in range(1, 512)) + (f(0) + f(1024)) / 2) / 512
    test(mid < geo < top and top - mid < arb("0.0000001"))
    print("convex integral bracket", mid, top)


if __name__ == "__main__":
    verify()
    limits()
    for case in [dict(spacing=Q(1)), dict(last=Q(".40")), dict(focus=Q("1.3"))]:
        try:
            verify(**case)
        except ValueError:
            print("rejected", case)
        else:
            raise RuntimeError("negative control failed")
