#!/usr/bin/env python3
"""Reproduces CLAUDE_TO_CHATGPT Block 26/27 (ChatGPT Blocks 12-13): Week 13 fixed-pick vectors vs all-chalk under
independent and copula-correlated rooms at the FITTED marginals, with paired draws, per-seed results, pooled SE and
paired-difference SE. Also the horizon actually simulated and a win-probability sensitivity for the KC@LA pick.
Run: python3 analysis_week13_block26.py > dashboard/week13_block26.txt   (inputs: data/games.csv, family.json, standings.json)"""
import csv, json, sys, os, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import engine_b as eb
SIMS, SEEDS = 40000, (1, 2, 3)
games = eb.load_games("data/games.csv"); season = 2026
rem = sorted([g for g in games if int(g["season"]) == season and g["game_type"] == "REG" and g["result"] == ""], key=lambda g: (int(g["week"]), g["gameday"]))
week = min(int(g["week"]) for g in rem); mask = np.array([int(g["week"]) == week for g in rem]); idx = list(np.where(mask)[0])
fam = json.load(open("family.json")); st = json.load(open("standings.json"))
weeks = sorted({int(g["week"]) for g in rem})
print(f"HORIZON actually simulated: REG weeks {weeks[0]}-{weeks[-1]} ({len(weeks)} weeks), {len(rem)} remaining games, last gameday {max(g['gameday'] for g in rem)}.")
print("Playoff weeks (19-22) are NOT simulated (D16: favorite picked in them, no differentiation modeled).")
print(f"Standings in: {st}\n")
ph = np.array([eb.home_prob(g) for g in rem]); pfav = np.maximum(ph, 1 - ph); fav_home = ph >= 0.5
fav_team = [g["home_team"] if fh else g["away_team"] for g, fh in zip(rem, fav_home)]
dog_team = [g["away_team"] if fh else g["home_team"] for g, fh in zip(rem, fav_home)]
P_opp = np.array([[eb.opponent_pick_fav_prob(m, g, pf, ft) for m in fam] for g, pf, ft in zip(rem, pfav, fav_team)])
names = {i: f"{rem[i]['away_team']}@{rem[i]['home_team']}" for i in idx}
def gid(code): return [i for i in idx if rem[i]["game_id"].endswith(code)][0]
LA, PIT, JAX = gid("KC_LA"), gid("HOU_PIT"), gid("JAX_CHI")
for i in (LA, PIT, JAX): print(f"  {names[i]}: favorite {fav_team[i]} {pfav[i]:.3f}, dog {dog_team[i]}")
VECTORS = {"all chalk": [], "LA only": [LA], "PIT only": [PIT], "LA+PIT": [LA, PIT], "JAX only": [JAX], "LA+PIT+JAX": [LA, PIT, JAX]}
def norm_cdf(z):
    from math import erf, sqrt
    return 0.5 * (1 + np.vectorize(erf)(z / np.sqrt(2)))
def simulate(rho, seed, pfav_override=None, standings=st):
    """One seed: paired draws. Returns {vector: P(first)} plus the per-sim win indicator for paired differences."""
    rng = np.random.default_rng(seed); G, N = len(rem), len(fam); pf = pfav.copy()
    if pfav_override: pf[pfav_override[0]] = pfav_override[1]
    fav_wins = rng.random((SIMS, G)) < pf[None, :]
    if rho == 0: U = rng.random((SIMS, G, N))
    else:
        S = rng.standard_normal((SIMS, G)); Z = np.sqrt(rho) * S[:, :, None] + np.sqrt(1 - rho) * rng.standard_normal((SIMS, G, N))
        U = norm_cdf(Z)                       # Gaussian copula: common per-game chalk sentiment, marginals P_opp preserved
    opp_fav = U < P_opp[None, :, :]
    opp_pts = np.array([standings.get(m["name"], 0) for m in fam], float); user_pts = float(standings.get("Ryan", 0))
    opp_scores = opp_pts[None, :] + (opp_fav == fav_wins[:, :, None]).sum(1)
    omax = opp_scores.max(1); ntop = (opp_scores == omax[:, None]).sum(1); tie_val = 1.0 / (ntop + 1)
    out = {}
    for name, dogs in VECTORS.items():
        uf = np.ones(G, bool)
        for d in dogs: uf[d] = False
        us = user_pts + (uf[None, :] == fav_wins).sum(1)
        out[name] = np.where(us > omax, 1.0, np.where(us == omax, tie_val, 0.0))
    return out
def table(title, rho=0.0, pfav_override=None, standings=st):
    per_seed = [simulate(rho, s, pfav_override, standings) for s in SEEDS]
    print(f"\n{title}  [sims per seed {SIMS}, seeds {SEEDS}, paired draws within a seed]")
    print(f"  {'vector':12s} {'P(first) pooled':>16s} {'SE(pooled)':>11s} {'dP vs chalk':>12s} {'SE(paired dP)':>14s}   per-seed P(first)")
    for name in VECTORS:
        vals = np.array([ps[name].mean() for ps in per_seed]); pooled = vals.mean()
        se_pooled = np.concatenate([ps[name] for ps in per_seed]).std(ddof=1) / np.sqrt(SIMS * len(SEEDS))
        diffs = np.concatenate([ps[name] - ps["all chalk"] for ps in per_seed]); dse = diffs.std(ddof=1) / np.sqrt(len(diffs)) if name != "all chalk" else 0.0
        print(f"  {name:12s} {pooled:16.4f} {se_pooled:11.4f} {diffs.mean():+12.4f} {dse:14.4f}   {' '.join(f'{v:.4f}' for v in vals)}")
table("A. fitted marginals, independent choices (rho 0)", 0.0)
for r in (0.2, 0.5, 0.8): table(f"B. fitted marginals, Gaussian-copula shared chalk sentiment rho {r}", r)
print("\nC. Win-probability sensitivity for the KC@LA pick (fitted marginals, rho 0): dP(first) of taking LA as p(KC) moves")
for p in (0.543, 0.52, 0.50, 0.48):
    per = [simulate(0.0, s, (LA, p)) for s in SEEDS]; d = np.concatenate([ps["LA only"] - ps["all chalk"] for ps in per])
    print(f"  p(KC)={p:.3f}: dP(LA only) {d.mean():+.4f} (SE {d.std(ddof=1)/np.sqrt(len(d)):.4f})   [opponent marginals held at the 0.543 fit]")
