#!/usr/bin/env python3
"""Week 15 (Grok Block 21): Ryan's actual card (TEN, BAL, CLE dogs; BUF; 11 favorites) vs all-chalk and sub-vectors,
under the fitted room, a 'Nolan locks to 100% favorites' regime, a whole-room-chalk regime, and a rho=0.5 copula room.
Thursday SF@LAC is finished (Ryan blank) and enters through live standings. Paired draws, 3 seeds x 40k.
Run: python3 analysis_week15_block21.py > dashboard/week15_block21.txt"""
import csv, json, sys, os, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import engine_b as eb
SIMS, SEEDS = 40000, (1, 2, 3)
games = eb.load_games("data/games.csv"); season = 2026
rem = sorted([g for g in games if int(g["season"]) == season and g["game_type"] == "REG" and g["result"] == ""], key=lambda g: (int(g["week"]), g["gameday"]))
week = min(int(g["week"]) for g in rem); mask = np.array([int(g["week"]) == week for g in rem]); idx = list(np.where(mask)[0])
fam = json.load(open("family.json")); st = eb.live_standings(json.load(open("standings.json")), games, season, week)
print(f"Week {week}: {len(rem)} REG games remain (weeks {min(int(g['week']) for g in rem)}-{max(int(g['week']) for g in rem)}); live standings {st}")
ph = np.array([eb.home_prob(g) for g in rem]); pfav = np.maximum(ph, 1 - ph); fav_home = ph >= 0.5
fav_team = [g["home_team"] if fh else g["away_team"] for g, fh in zip(rem, fav_home)]
dog_team = [g["away_team"] if fh else g["home_team"] for g, fh in zip(rem, fav_home)]
def gid(code): return [i for i in idx if rem[i]["game_id"].endswith(code)][0]
TEN, BAL, CLE, CHI = gid("IND_TEN"), gid("BAL_PIT"), gid("CLE_NYG"), gid("CHI_BUF")
for i in (TEN, BAL, CLE, CHI): print(f"  {rem[i]['away_team']}@{rem[i]['home_team']}: favorite {fav_team[i]} {pfav[i]:.3f}, dog {dog_team[i]}")
VECTORS = {"all chalk": [], "TEN only": [TEN], "BAL only": [BAL], "CLE only": [CLE], "TEN+BAL": [TEN, BAL],
           "TEN+BAL+CLE (Ryan's card)": [TEN, BAL, CLE], "Ryan's card + CHI": [TEN, BAL, CLE, CHI]}
def P_opp_for(family): return np.array([[eb.opponent_pick_fav_prob(m, g, pf, ft) for m in family] for g, pf, ft in zip(rem, pfav, fav_team)])
def norm_cdf(z):
    from math import erf; return 0.5 * (1 + np.vectorize(erf)(z / np.sqrt(2)))
def simulate(family, rho, seed):
    rng = np.random.default_rng(seed); G, N = len(rem), len(family); P = P_opp_for(family)
    fav_wins = rng.random((SIMS, G)) < pfav[None, :]
    if rho == 0: U = rng.random((SIMS, G, N))
    else:
        S = rng.standard_normal((SIMS, G)); U = norm_cdf(np.sqrt(rho) * S[:, :, None] + np.sqrt(1 - rho) * rng.standard_normal((SIMS, G, N)))
    opp_fav = U < P[None, :, :]
    opp_pts = np.array([st.get(m["name"], 0) for m in family], float); user_pts = float(st["Ryan"])
    opp_scores = opp_pts[None, :] + (opp_fav == fav_wins[:, :, None]).sum(1)
    omax = opp_scores.max(1); ntop = (opp_scores == omax[:, None]).sum(1); tie_val = 1.0 / (ntop + 1)
    out = {}
    for name, dogs in VECTORS.items():
        uf = np.ones(G, bool)
        for d in dogs: uf[d] = False
        us = user_pts + (uf[None, :] == fav_wins).sum(1)
        out[name] = np.where(us > omax, 1.0, np.where(us == omax, tie_val, 0.0))
    return out
def table(title, family, rho=0.0):
    per = [simulate(family, rho, s) for s in SEEDS]
    print(f"\n{title}  [40k sims x 3 seeds, paired]")
    print(f"  {'vector':28s} {'P(first)':>9s} {'dP vs chalk':>12s} {'SE(dP)':>7s}")
    for name in VECTORS:
        pooled = np.mean([ps[name].mean() for ps in per]); d = np.concatenate([ps[name] - ps["all chalk"] for ps in per])
        print(f"  {name:28s} {pooled:9.4f} {d.mean():+12.4f} {d.std(ddof=1)/np.sqrt(len(d)):7.4f}")
nolan_chalk = [dict(m, dog_rate={"tossup": 0.0, "close": 0.0, "other": 0.0}, bias_strength=0.0) if m["name"] == "Nolan" else m for m in fam]
room_chalk = [dict(m, dog_rate={"tossup": 0.0, "close": 0.0, "other": 0.0}, bias_strength=0.0) for m in fam]
table("A. fitted room (production)", fam)
table("B. Nolan locks to 100% favorites, others fitted", nolan_chalk)
table("C. whole room 100% favorites", room_chalk)
table("D. fitted marginals, copula rho 0.5", fam, 0.5)
