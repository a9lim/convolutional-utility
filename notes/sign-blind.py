"""Checks for notes/sign-blind.md: agents that feel only the size of utility, additive reading.
Run: python notes/sign-blind.py

Agent sign s = +1 ("Nietzschean", felt utility |.|) or -1 ("Buddhist", -|.|), in two placements:
  base:  e = s|u| + K e     (linear echoes: the canonical model run on base utility s|u|)
  whole: e = s|u + K e|     (the whole felt moment is sign-blind)
Foreseen lives, no news. K: anticipation a al^j forward; memory m mu^j - c g^j back, the second
term biphasic memory's adaptation lobe of mass h = c g/(1 - g) (notes/adaptation.md).
"""
import numpy as np

LIFE = dict(a=0.064, al=0.7, m=0.4, mu=0.3)     # calibration.md, a week
G = 1 - 1 / 52                                  # a year's adaptation
A = LIFE["a"] * LIFE["al"] / (1 - LIFE["al"])
B = LIFE["m"] * LIFE["mu"] / (1 - LIFE["mu"])


def report(name, err, tol):
    print(f"{'PASS' if err < tol else 'FAIL'}  {name}  (max err {err:.2e})")


def K(T, h=0.0, a=LIFE["a"], al=LIFE["al"], m=LIFE["m"], mu=LIFE["mu"], g=G):
    i, j = np.meshgrid(np.arange(T), np.arange(T), indexing="ij")
    c = h * (1 - g) / g
    d = np.abs(j - i).astype(float)
    return np.where(j > i, a * al ** d, 0) + np.where(j < i, m * mu ** d - c * g ** d, 0)


def base(u, s, h=0.0):
    return np.linalg.solve(np.eye(len(u)) - K(len(u), h), s * np.abs(u))


def whole(u, s, h=0.0, it=500):
    """Sign-regime iteration: given the signs sig of x = u + K e, e = s sig x is one linear system;
    repeat until the signs are consistent."""
    Km = K(len(u), h)
    sig = np.where(u >= 0, 1.0, -1.0)
    for _ in range(it):
        D = s * sig
        e = np.linalg.solve(np.eye(len(u)) - D[:, None] * Km, D * u)
        x = u + Km @ e
        new = np.where(x > 0, 1.0, np.where(x < 0, -1.0, sig))
        if np.array_equal(new, sig):
            assert np.allclose(e, s * np.abs(x), atol=1e-9)
            return e
        sig = new
    raise RuntimeError("signs did not settle")


def whole_iter(u, s, h=0.0, start=None, tol=1e-12, it=100000):
    """Plain fixed-point iteration e <- s|u + K e|, for the uniqueness check."""
    Km = K(len(u), h)
    e = np.zeros(len(u)) if start is None else start
    for _ in range(it):
        new = s * np.abs(u + Km @ e)
        if np.max(np.abs(new - e)) < tol:
            return new
        e = new
    raise RuntimeError("no convergence")


def causal_whole(u, s, h, g=G, m=LIFE["m"], mu=LIFE["mu"]):
    """Memory only, causal: e_t = s|u_t + sum_j k_j e_{t-j}|."""
    T = len(u)
    c = h * (1 - g) / g
    j = np.arange(1, T + 1)
    k = m * mu ** j - c * g ** j
    e = np.zeros(T)
    for t in range(T):
        e[t] = s * abs(u[t] + k[:t][::-1] @ e[:t])
    return e


def life_sum(f, u, s, h):
    return f(u, s, h).sum()


rng = np.random.default_rng(0)
print(f"life calibration: A = {A:.3f}, B (afterglow) = {B:.3f}, A + B = {A + B:.3f}; adaptation reach 52 weeks\n")

# 1. Base placement: exact antagonists, pathwise.
u = rng.normal(size=300)
report("base: e_B = -e_N on every path (h = 0, 1/2)",
       max(np.max(np.abs(base(u, -1, h) + base(u, 1, h))) for h in (0.0, 0.5)), 1e-12)

# 2. Whole placement: mirrors, B(u) = -N(-u).
report("whole: e_B(u) = -e_N(-u) (h = 0, 1/2)",
       max(np.max(np.abs(whole(u, -1, h) + whole(-u, 1, h))) for h in (0.0, 0.5)), 1e-10)

# 3. Whole placement is a contraction at the calibration: sum |k| < 1, so one felt path; plain
#    iteration from two starts lands on the sign-regime solution.
j = np.arange(1, 2000)
c = 0.5 * (1 - G) / G
L = A + np.abs(LIFE["m"] * LIFE["mu"] ** j - c * G ** j).sum()
print(f"     sum |k| at h = 1/2: {L:.3f} (contraction iff < 1); net mass M = {A + B - 0.5:+.3f}")
u = rng.normal(size=200)
err = 0.0
for s in (1, -1):
    e = whole(u, s, 0.5)
    for start in (None, 10 * rng.normal(size=200)):
        err = max(err, np.max(np.abs(whole_iter(u, s, 0.5, start) - e)))
report("whole: unique felt path at h = 1/2 (iteration from two starts)", err, 1e-9)

# 4. Sustained outcomes, whole placement: |e| = |c|/(1 - s sig M) mid-life, sig the outcome's sign.
#    (A long life: in the flipped regime the resolvent reaches far, 3e-4 off at T = 1200.)
T = 2400
err = 0.0
print("     sustained +1 / -1, mid-life felt state (whole):")
for h in (0.0, A + B, 0.5):
    M = A + B - h
    r = {(s, sg): whole(sg * np.ones(T), s, h)[T // 2] for s in (1, -1) for sg in (1, -1)}
    err = max(err, *(abs(abs(r[s, sg]) - 1 / (1 - s * sg * M)) for s in (1, -1) for sg in (1, -1)))
    print(f"       h = {h:.3f}, M = {M:+.3f}: N {r[1, 1]:.3f} / {r[1, -1]:.3f},"
          f"  B {r[-1, 1]:.3f} / {r[-1, -1]:.3f}")
report("whole: sustained felt state = |c|/(1 - s sig M), h = 0, A + B, 1/2", err, 1e-6)

# 5. Both agents prefer the sustained outcome with the sign of M (grid of h on both sides of A + B).
bad = 0
for h in np.linspace(0, 0.9, 10):
    M = A + B - h
    if abs(M) < 1e-9:
        continue
    for s in (1, -1):
        pl, pa = (whole(sg * np.ones(600), s, h).sum() for sg in (1, -1))
        bad += (np.sign(pl - pa) != np.sign(M))
report("whole: both prefer sustained sign(M), h on [0, 0.9] (count of failures)", bad, 0.5)

# 6. Base placement, biphasic: life weights stay positive at every length, so the Buddhist's
#    life-sum -w'|u| is negative for every life that feels anything.
wmin = min(np.linalg.solve(np.eye(T) - K(T, 0.5).T, np.ones(T)).min() for T in (1, 2, 5, 20, 100, 400, 1200))
T = 1200
w0 = np.linalg.solve(np.eye(T) - K(T, 0.0).T, np.ones(T))
w5 = np.linalg.solve(np.eye(T) - K(T, 0.5).T, np.ones(T))
print(f"     life weights birth / interior / death: h = 0 {w0[0]:.2f} / {w0[T//2]:.2f} / {w0[-1]:.2f};"
      f" h = 1/2 {w5[0]:.2f} / {w5[T//2]:.2f} / {w5[-1]:.2f}")
report("base: life weights positive at h = 1/2, lengths 1..1200 (min weight below 0)", max(0.0, -wmin), 1e-12)

# 7. Death dates: 100 weeks of intensity (|u| = 1), then calm (u = 0); the planner picks D >= 100.
print("\n7. Death dates after 100 intense weeks (planner, foreseen):")
Ds = np.arange(100, 700, 5)
for h in (0.0, 0.5):
    WN = np.array([life_sum(base, np.r_[np.ones(100), np.zeros(D - 100)], 1, h) for D in Ds])
    e = base(np.r_[np.ones(100), np.zeros(600)], 1, h)
    S = sum(LIFE["a"] * LIFE["al"] ** k * e[99 + k] for k in range(1, 400))   # momentary exit rule
    print(f"   base h = {h}: N best D {Ds[WN.argmax()]} (W {WN[0]:.1f} at 100, {WN[-1]:.1f} at 695);"
          f" B best D {Ds[(-WN).argmax()]} (W {-WN[0]:.1f} at 100, {-WN[-1]:.1f} at 695);"
          f" calm felt state for N {e[100:].min():+.3f}..{e[100:].max():+.3f}; momentary S at week 99:"
          f" N {S:+.4f}, B {-S:+.4f}")
for h in (0.0, 0.5):
    for sg, nm in ((1, "pleasure"), (-1, "pain")):
        WN = np.array([life_sum(whole, np.r_[sg * np.ones(100), np.zeros(D - 100)], 1, h) for D in Ds])
        WB = np.array([life_sum(whole, np.r_[sg * np.ones(100), np.zeros(D - 100)], -1, h) for D in Ds])
        print(f"   whole h = {h}, {nm}: N best D {Ds[WN.argmax()]} (W {WN[0]:.1f} at 100, {WN[-1]:.1f} at 695);"
              f" B best D {Ds[WB.argmax()]} (W {WB[0]:.1f} at 100, {WB[-1]:.1f} at 695)")

# 8. Shape: a 600-week ramp of size 0 -> 2, rising against falling.
print("\n8. Ramps (life-sums), rising / falling:")
up = np.linspace(0, 2, 600)
for h in (0.0, 0.5):
    r = [life_sum(base, p, 1, h) for p in (up, up[::-1])]
    print(f"   base h = {h}: N {r[0]:.1f} / {r[1]:.1f};  B {-r[0]:.1f} / {-r[1]:.1f}")
    for sg, nm in ((1, "pleasure"), (-1, "pain")):
        r = [life_sum(whole, sg * p, s, h) for s in (1, -1) for p in (up, up[::-1])]
        print(f"   whole h = {h}, {nm}: N {r[0]:.1f} / {r[1]:.1f};  B {r[2]:.1f} / {r[3]:.1f}")

# 9. One event of size 5 in week 400 of a neutral 1200-week life.
print("\n9. One event of size 5 in a neutral life (life-sums):")
for h in (0.0, 0.5):
    out = []
    for f in (whole, base):
        for sg in (1, -1):
            u = np.zeros(1200); u[400] = 5 * sg
            out.append(life_sum(f, u, 1, h))
    print(f"   h = {h}: whole N +5 {out[0]:.2f}, -5 {out[1]:.2f};  base N {out[2]:.2f}")

# 10. Runaway, memory only, causal, whole placement: the flipped regime needs h < 1 + B.
print(f"\n10. Runaway (memory only), Nietzschean under sustained pain; threshold 1 + B = {1 + B:.3f}:")
T = 3000
for h in (0.5, 1.0, 1.1, 1.25, 1.5):
    e = causal_whole(-np.ones(T), 1, h)
    th = f"{1 / (1 + B - h):.2f}" if h < 1 + B else "none"
    print(f"   h = {h}: e at weeks 100, 1000, 3000 = {e[99]:.3g}, {e[999]:.3g}, {e[-1]:.3g}  (steady state {th})")
e = causal_whole(-np.ones(20000), 1, 1.0)
report("runaway: bounded below threshold, steady state 1/(1 + B - h) at h = 1", abs(e[-1] - 1 / (1 + B - 1.0)), 1e-6)
for sh in (100, 150):
    u = np.ones(T); u[500] = sh
    print(f"   h = 1.5, sustained pleasure with one shock of {sh}: e at week 3000 = {causal_whole(u, 1, 1.5)[-1]:.3g}")

# 11. With anticipation (foreseen), the threshold is 1 + A + B: sustained pain mid-life.
print(f"\n11. With anticipation, threshold 1 + A + B = {1 + A + B:.3f}; Nietzschean, sustained pain, mid-life:")
for h in (1.1, 1.25):
    e = whole(-np.ones(2400), 1, h)
    print(f"   h = {h}: {e[1200]:.2f} (steady state {1 / (1 + A + B - h):.2f})")
