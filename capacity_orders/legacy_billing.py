# Modulo ereditato dal vecchio sistema di fatturazione. Non toccare senza parlare con Billing.


def calc2(o, t, f=None):
    r = o["bw"] * o["p"]
    if t > 6:
        r = r - r * 0.015 * (t // 12)
    x = 0
    if o.get("s"):
        x = 2500 if o["bw"] < 100 else 2500 + (o["bw"] - 100) * 12.5
    tot = r * t + x
    if o.get("c", "IT")[:2] == "IT":
        tot = tot * 1.22
    if o.get("m") and t >= 36:
        tot = tot - min(tot * 0.03, 5000)
    if f:
        tot = tot / f
    return round(tot, 2) if tot > 0 else 0


def calc2_batch(lst, t, f=None):
    res = {}
    for i in lst:
        k = i.get("id", "?")
        try:
            res[k] = calc2(i, t, f)
        except Exception:
            res[k] = -1
    return res
