"""Truss bridge design study — ENGRD 2020 Fall 2026.
General 2D pin-jointed truss solver (method of joints in matrix form),
unit-load deflection, and grouped member sizing from a tube catalog.
"""
import numpy as np, itertools, json

g = 9.81
SPAN, NPAN = 12.0, 6
PANEL = SPAN / NPAN
W_TOTAL = 30e3            # N, whole bridge
W_TRUSS = W_TOTAL / 2     # N, per truss (symmetric transfer)
FOS = 2.0
DEFL_MAX = 0.025          # m

IN = 0.0254
MATERIALS = {
    "Al 6061-T6": dict(E=68.9e9, Sy=276e6, rho=2700.0),
    "Steel A500 Gr.C": dict(E=200e9, Sy=317e6, rho=7850.0),
}
# Round tube catalog: (OD in, wall in) — common stock sizes
ODS = [1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0]
WALLS = [0.065, 0.083, 0.120, 0.125, 0.188, 0.250]
CAT = []
for D in ODS:
    for t in WALLS:
        if t <= D / 6:
            Do = D * IN; Di = Do - 2 * t * IN
            A = np.pi / 4 * (Do**2 - Di**2)
            I = np.pi / 64 * (Do**4 - Di**4)
            CAT.append(dict(name=f'{D:g}" OD x {t:.3f}" wall', D=Do, t=t * IN, A=A, I=I))
CAT.sort(key=lambda s: s["A"])


def geometry(kind, h):
    bot = [(i * PANEL, 0.0) for i in range(NPAN + 1)]          # L0..L6
    nodes, names, members, groups = [], [], [], []
    for i, p in enumerate(bot):
        nodes.append(p); names.append(f"L{i}")
    def add(a, b, grp):
        members.append((names.index(a), names.index(b))); groups.append(grp)
    if kind in ("Pratt", "Howe"):
        for i in range(1, NPAN):
            nodes.append((i * PANEL, h)); names.append(f"U{i}")
        for i in range(NPAN): add(f"L{i}", f"L{i+1}", "bottom chord")
        for i in range(1, NPAN - 1): add(f"U{i}", f"U{i+1}", "top chord")
        add("L0", "U1", "end posts"); add(f"L{NPAN}", f"U{NPAN-1}", "end posts")  # end posts
        for i in range(1, NPAN): add(f"L{i}", f"U{i}", "verticals")
        mid = NPAN // 2
        for i in range(1, mid):
            if kind == "Pratt":
                add(f"U{i}", f"L{i+1}", "diagonals"); add(f"U{NPAN-i}", f"L{NPAN-i-1}", "diagonals")
            else:
                add(f"L{i}", f"U{i+1}", "diagonals"); add(f"L{NPAN-i}", f"U{NPAN-i-1}", "diagonals")
    elif kind == "Warren":
        for i in range(NPAN):
            nodes.append(((i + 0.5) * PANEL, h)); names.append(f"U{i+1}")
        for i in range(NPAN): add(f"L{i}", f"L{i+1}", "bottom chord")
        for i in range(1, NPAN): add(f"U{i}", f"U{i+1}", "top chord")
        for i in range(NPAN):
            add(f"L{i}", f"U{i+1}", "diagonals"); add(f"U{i+1}", f"L{i+1}", "diagonals")
    return np.array(nodes), names, members, groups


def solve(nodes, members, loads):
    """loads: (nnode,2) array of applied forces. Pin at node 0, roller (vertical) at last bottom node."""
    n = len(nodes); m = len(members)
    roller = NPAN
    ncols = m + 3
    A = np.zeros((2 * n, ncols))
    L = np.zeros(m)
    for k, (i, j) in enumerate(members):
        d = nodes[j] - nodes[i]; L[k] = np.hypot(*d); c, s = d / L[k]
        # tension positive: force on node i points toward j
        A[2*i, k] += c; A[2*i+1, k] += s
        A[2*j, k] -= c; A[2*j+1, k] -= s
    A[0, m] = 1; A[1, m+1] = 1; A[2*roller+1, m+2] = 1  # Ax, Ay, By
    x = np.linalg.solve(A, -loads.flatten())
    return x[:m], x[m:], L


def live_loads(nodes):
    P = np.zeros((len(nodes), 2))
    for i in range(NPAN + 1):
        P[i, 1] = -W_TRUSS / NPAN * (0.5 if i in (0, NPAN) else 1.0)
    return P


def self_weight_loads(nodes, members, A_mem, L, rho):
    P = np.zeros((len(nodes), 2))
    for k, (i, j) in enumerate(members):
        w = rho * g * A_mem[k] * L[k]
        P[i, 1] -= w / 2; P[j, 1] -= w / 2
    return P


def design(kind, h, matname):
    mat = MATERIALS[matname]
    nodes, names, members, groups = geometry(kind, h)
    gnames = sorted(set(groups), key=groups.index)
    gidx = np.array([gnames.index(gr) for gr in groups])
    mid = NPAN // 2
    Pu = np.zeros((len(nodes), 2)); Pu[mid, 1] = -1.0   # unit load at midspan L3
    f, _, L = solve(nodes, members, Pu)
    A_mem = np.full(len(members), CAT[0]["A"])
    choice = None
    for it in range(20):
        P = live_loads(nodes) + self_weight_loads(nodes, members, A_mem, L, mat["rho"])
        F, R, L = solve(nodes, members, P)
        # per group, list catalog sections that pass strength for every member in group
        ok_lists = []
        for gi, gn in enumerate(gnames):
            mask = gidx == gi
            ok = []
            for si, s in enumerate(CAT):
                good = True
                for k in np.where(mask)[0]:
                    if F[k] >= 0:
                        cap = mat["Sy"] * s["A"]
                    else:
                        Pcr = np.pi**2 * mat["E"] * s["I"] / L[k]**2
                        cap = min(mat["Sy"] * s["A"], Pcr)
                        if s["D"] / s["t"] > 0.11 * mat["E"] / mat["Sy"]:
                            cap = 0.0   # wall too thin: local buckling governs
                    if cap / max(abs(F[k]), 1e-9) < FOS:
                        good = False; break
                if good: ok.append(si)
            ok_lists.append(ok[:14])   # lightest 14 that pass are enough to search
        best = None
        coef = np.array([np.sum((F * f * L)[gidx == gi]) for gi in range(len(gnames))])
        glen = np.array([np.sum(L[gidx == gi]) for gi in range(len(gnames))])
        for combo in itertools.product(*ok_lists):
            Ag = np.array([CAT[c]["A"] for c in combo])
            d = np.sum(coef / (mat["E"] * Ag))
            if d > DEFL_MAX: continue
            wt = np.sum(mat["rho"] * Ag * glen)
            if best is None or wt < best[0]: best = (wt, combo, d)
        if best is None: return None
        newA = np.array([CAT[best[1][gi]]["A"] for gi in gidx])
        if choice == best[1]: break
        choice = best[1]; A_mem = newA
    wt, combo, d = best
    return dict(kind=kind, h=h, mat=matname, mass=wt, defl=d, combo=combo,
                gnames=gnames, nodes=nodes, names=names, members=members,
                groups=groups, F=F, f=f, L=L, R=R, A=A_mem, P=P)


if __name__ == "__main__":
    rows = []
    for mat in MATERIALS:
        for kind in ("Pratt", "Howe", "Warren"):
            for h in (2.0, 2.25, 2.5, 2.75, 3.0):
                r = design(kind, h, mat)
                if r:
                    rows.append((mat, kind, h, r["mass"], r["defl"] * 1000))
                    print(f"{mat:16s} {kind:7s} h={h:.2f}  mass/truss={r['mass']:7.1f} kg  "
                          f"defl={r['defl']*1000:5.1f} mm  " +
                          " | ".join(f"{gn}: {CAT[c]['name']}" for gn, c in zip(r["gnames"], r["combo"])))
    json.dump(rows, open("study.json", "w"))
