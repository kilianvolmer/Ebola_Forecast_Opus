"""Forecast model for the 2026 DRC Bundibugyo virus disease (BVD) outbreak.

Produces all five deliverables from one set of named, documented parameters
(see `params_<forecast_date>.py`).  Run:

    python3 reasoning/code/forecast_model.py 2026-09-30

Design (details in reasoning/<forecast_date>_all-forecast-full.md):

1. NUMBERS - daily stochastic simulation of REPORTED confirmed cases and deaths.
   * log weekly growth r follows a random walk: r_0 ~ N(R0_MEAN, R0_SD),
     r_{w+1} = R_REVERSION * r_w + N(0, R_WEEK_SD)   (per epi week)
   * daily expected cases  lam_t = LEVEL * exp(r(t) * t / 7) * dow_t
     with LEVEL ~ lognormal(LEVEL_MEDIAN, LEVEL_SD) (anchor-week mean daily count)
   * reported daily cases ~ NegBin(mean=lam_t, dispersion=NB_K_CASES), plus rare
     backlog pulses (prob P_BACKLOG per week, size BACKLOG_FRAC x weekly mean)
   * deaths: daily expected = rho_t * lam_{t-DEATH_LAG}; rho starts at
     RHO_MEDIAN (lognormal RHO_SD) and random-walks by RHO_WEEK_SD per week;
     reported deaths ~ NegBin(NB_K_DEATHS)
   * cumulative = anchor + running sum on every path -> quantiles.
2. TURNING POINTS - every simulated path is classified by the net change in its
   7-day reported count at horizon k vs the 7-day count ending at the anchor.
3. SPILLOVER - per-neighbour Poisson hazard of an exported case, scaled on each
   path by the simulated DRC incidence relative to the anchor week and by a
   shared (common-shock) lognormal frailty; local transmission needs an import
   plus onward spread with probability P_LOCAL_GIVEN_IMPORT, lagged one week.
4. UNDERREPORTING - logit-normal pooling of named signals into ONE reporting-rate
   distribution per metric; the other two quantities are monotone transforms.
5. LATE REPORTING - scenarios over the onset->report delay (gamma body +
   long-tail backlog mixture) applied to the 7-day cohort ending
   current_week_ending; fractions derived on each scenario, then quantiles.
"""
import csv
import importlib.util
import math
import os
import sys
from datetime import date, timedelta

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))

QLEVELS = [("lo90", 0.05), ("lo80", 0.10), ("lo70", 0.15), ("lo60", 0.20),
           ("lo50", 0.25), ("lo40", 0.30), ("lo30", 0.35), ("lo20", 0.40),
           ("lo10", 0.45), ("median", 0.50), ("hi10", 0.55), ("hi20", 0.60),
           ("hi30", 0.65), ("hi40", 0.70), ("hi50", 0.75), ("hi60", 0.80),
           ("hi70", 0.85), ("hi80", 0.90), ("hi90", 0.95)]
QNAMES = [q for q, _ in QLEVELS]
QPROBS = np.array([p for _, p in QLEVELS])


def load_params(fdate):
    path = os.path.join(HERE, f"params_{fdate.replace('-', '_')}.py")
    spec = importlib.util.spec_from_file_location("params", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def nb(rng, mean, k):
    """Negative binomial draw with mean `mean` and dispersion k (var = m + m^2/k)."""
    mean = np.maximum(mean, 1e-9)
    p = k / (k + mean)
    return rng.negative_binomial(k, p)


def quantiles(x):
    return np.quantile(x, QPROBS, method="linear")


# --------------------------------------------------------------------- numbers
def simulate_numbers(P, rng):
    n = P.N_SIMS
    anchor = P.ANCHOR_DATE
    hdates = P.HORIZON_DATES
    ndays = (hdates[-1] - anchor).days
    days = [anchor + timedelta(days=i + 1) for i in range(ndays)]

    level = P.LEVEL_MEDIAN * np.exp(rng.normal(0, P.LEVEL_SD, n))
    r = rng.normal(P.R0_MEAN, P.R0_SD, n)
    rho = P.RHO_MEDIAN * np.exp(rng.normal(0, P.RHO_SD, n))

    # expected daily cases incl. DEATH_LAG days of history before anchor
    lag = P.DEATH_LAG
    lam_hist = np.outer(level, np.ones(lag))  # flat history at anchor level
    lam = np.zeros((n, ndays))
    rho_t = np.zeros((n, ndays))
    logm = np.zeros(n)
    week_idx_prev = None
    for i, d in enumerate(days):
        # epi-week boundary (Monday) -> update growth and ratio random walks
        wk = (d - anchor).days // 7 if P.WEEK_ALIGNED_TO_ANCHOR else d.isocalendar()[1]
        if week_idx_prev is not None and wk != week_idx_prev:
            r = P.R_REVERSION * r + rng.normal(0, P.R_WEEK_SD, n)
            rho = rho * np.exp(rng.normal(0, P.RHO_WEEK_SD, n))
        week_idx_prev = wk
        logm = logm + r / 7.0
        lam[:, i] = level * np.exp(logm)
        rho_t[:, i] = rho

    dow_c = np.array([P.DOW_CASES[d.weekday()] for d in days])
    dow_d = np.array([P.DOW_DEATHS[d.weekday()] for d in days])
    mean_c = lam * dow_c
    cases = nb(rng, mean_c, P.NB_K_CASES)

    # backlog pulses: a one-day dump of extra confirmed cases (lab/data catch-up
    # or reconciliation, as in the 22 Jul WHO reconciliation); half of them also
    # carry post-mortem-confirmed deaths at BACKLOG_DEATH_SHARE of the case dump.
    death_extra = np.zeros((n, ndays), dtype=int)
    for i, d in enumerate(days):
        if d.weekday() == 2:  # one chance per epi week (Wednesday)
            hit = rng.random(n) < P.P_BACKLOG
            size = np.round(rng.uniform(0, P.BACKLOG_FRAC, n) * lam[:, i] * 7)
            cases[:, i] += np.where(hit, size, 0).astype(int)
            dhit = hit & (rng.random(n) < 0.5)
            death_extra[:, i] = np.where(dhit, np.round(size * P.BACKLOG_DEATH_SHARE), 0).astype(int)

    lam_full = np.concatenate([lam_hist, lam], axis=1)
    lam_lagged = lam_full[:, :ndays]  # lam_{t-lag}
    mean_d = rho_t * lam_lagged * dow_d
    deaths = nb(rng, mean_d, P.NB_K_DEATHS) + death_extra

    # one-off step revisions (added 2026-11-04): a known pending reclassification
    # (e.g. INSP's Ituri death "harmonisation" published 30 Oct and withdrawn 31 Oct)
    # that may be (re)adopted.  Each entry: metric, size_median, size_logsd and a
    # list WEEK_HAZARD[w] = P(adopted in horizon week w+1 | not before).  The step
    # is added on the Wednesday of the adoption week; at most one adoption per path.
    for rev in getattr(P, "STEP_REVISIONS", []):
        arr = cases if rev["metric"] == "cases" else deaths
        done = np.zeros(n, dtype=bool)
        size = np.round(rev["size_median"] * np.exp(rng.normal(0, rev["size_logsd"], n))).astype(int)
        for w, h in enumerate(rev["week_hazard"]):
            hit = (~done) & (rng.random(n) < h)
            day = 7 * w + 2  # Wednesday of horizon week w+1 (anchor is a Sunday)
            if day < ndays:
                arr[:, day] += np.where(hit, size, 0)
            done |= hit

    # observed post-anchor days (added 2026-11-11): reports already published by the
    # information cutoff for dates after the anchor (e.g. INSP N-0179 for 9 Nov when the
    # anchor is the Sunday 8 Nov) replace the simulated values on every path, so the
    # +1 bridging interval conditions on what is already known.  Optional; earlier runs
    # do not define OBS_POST_ANCHOR and are unchanged.
    for metric, arr in (("cases", cases), ("deaths", deaths)):
        for i, v in enumerate(getattr(P, "OBS_POST_ANCHOR", {}).get(metric, [])):
            arr[:, i] = v

    # horizon windows
    out = {"cases": {}, "deaths": {}}
    for metric, arr in (("cases", cases), ("deaths", deaths)):
        cum = np.cumsum(arr, axis=1)
        for k, hd in enumerate(hdates, start=1):
            end = (hd - anchor).days  # index end (exclusive) = end
            if k == 1:
                new = cum[:, end - 1]
            else:
                new = cum[:, end - 1] - cum[:, end - 8]
            if end >= 8:
                last7 = cum[:, end - 1] - cum[:, end - 8]
            else:  # 7-day window straddles the anchor: add observed pre-anchor days
                obs = P.OBS_LAST_DAYS[metric]  # reported daily counts, oldest first
                last7 = cum[:, end - 1] + sum(obs[len(obs) - (7 - end):])
            out[metric][k] = {"new": new, "cum": P.ANCHOR[metric] + cum[:, end - 1],
                              "last7": last7}
    return out, lam, days


def classify(last7, base7, g_now, P):
    """Regime of each path at a horizon from the net log change of the 7-day count."""
    L = np.log((last7 + 0.5) / (base7 + 0.5))
    d = P.TP_PLATEAU_BAND
    regime = P.CURRENT_REGIME
    cls = np.empty(L.shape, dtype=object)
    if regime == "decline":
        steep = P.TP_STEEP_EXTRA
        cls[:] = "continued_trend"
        cls[np.abs(L) <= d] = "plateau"
        cls[L > d] = "reacceleration"
        cls[L < g_now * P._k - steep] = "peak_decline"  # a new, much steeper collapse
    elif regime == "growth":
        cls[:] = "continued_trend"
        cls[np.abs(L) <= d] = "plateau"
        cls[L < -d] = "peak_decline"
        cls[L > g_now * P._k + P.TP_STEEP_EXTRA] = "reacceleration"
    else:  # plateau
        cls[:] = "continued_trend"
        cls[L > d] = "reacceleration"
        cls[L < -d] = "peak_decline"
    return cls


# --------------------------------------------------------------- underreporting
def reporting_rate_draws(P, rng, metric):
    sig = P.REPORTING_SIGNALS[metric]
    # precision-weighted pooling in logit space, then inflate by a structural sd
    mus = np.array([math.log(s["rate"] / (1 - s["rate"])) for s in sig])
    sds = np.array([s["logit_sd"] for s in sig])
    w = 1 / sds**2
    mu = float(np.sum(w * mus) / np.sum(w))
    sd = math.sqrt(1 / np.sum(w) + P.REPORTING_STRUCT_SD[metric] ** 2)
    z = rng.normal(mu, sd, P.N_SIMS)
    return 1 / (1 + np.exp(-z)), mu, sd


# -------------------------------------------------------------- late reporting
def late_reporting_draws(P, rng, metric):
    L = P.LATE[metric]
    n = P.N_SIMS
    mean = L["mean_days"] * np.exp(rng.normal(0, L["mean_logsd"], n))
    cv = L["cv"]
    shape = 1 / cv**2
    tail_p = np.clip(rng.beta(*L["tail_beta"], n), 0, 1)
    tail_mean = L["tail_mean_days"] * np.exp(rng.normal(0, 0.3, n))
    # cohort: onset uniform over the 7 days ending current_week_ending, weighted by
    # the within-week incidence trend (weekly log growth g)
    g = P.COHORT_WEEKLY_GROWTH
    off = np.arange(7)  # 0 = last day of week ... 6 = first day
    wday = np.exp(-g * off / 7.0)
    wday = wday / wday.sum()
    from scipy.stats import gamma
    res = {"u0": np.zeros(n), "late": {k: np.zeros(n) for k in range(1, 5)},
           "still": {k: np.zeros(n) for k in range(1, 5)}}
    # time available from onset (mid-day) to end of week: off + 0.5
    for j, o in enumerate(off):
        t0 = o + 0.5
        def cdf(t):
            body = gamma.cdf(t, shape, scale=mean / shape)
            tail = gamma.cdf(t, 1.5, scale=tail_mean / 1.5)
            return (1 - tail_p) * body + tail_p * tail
        c0 = cdf(t0)
        res["u0"] += wday[j] * (1 - c0)
        prev = c0
        for k in range(1, 5):
            ck = cdf(t0 + 7 * k)
            res["late"][k] += wday[j] * (ck - prev)
            res["still"][k] += wday[j] * (1 - ck)
            prev = ck
    return res


# -------------------------------------------------------------------- spillover
def spillover(P, rng, sims):
    n = P.N_SIMS
    base7 = sims["cases"][1]["base7"]
    rel = {k: sims["cases"][k]["last7"] / np.maximum(base7, 1) for k in range(1, 5)}
    common = np.exp(rng.normal(-0.5 * P.SPILL_COMMON_SD**2, P.SPILL_COMMON_SD, n))
    res = {}
    imp_any = np.zeros((n, 4), dtype=bool)
    loc_any = np.zeros((n, 4), dtype=bool)
    for c, cfg in P.SPILL.items():
        own = np.exp(rng.normal(-0.5 * cfg["sd"]**2, cfg["sd"], n))
        lam_w = []
        for k in range(1, 5):
            dur = (P.HORIZON_DATES[k - 1] - (P.HORIZON_DATES[k - 2] if k > 1 else P.ANCHOR_DATE)).days / 7.0
            # hazard scales with the DRC pressure on this border (elasticity) and trend
            pressure = rel[k] ** cfg.get("elasticity", 1.0)
            lam_w.append(cfg["weekly_hazard"] * dur * pressure * common * own)
        lam_w = np.array(lam_w).T  # n x 4
        cumlam = np.cumsum(lam_w, axis=1)
        u = rng.random(n)
        # first-import time via inverse transform on the cumulative hazard
        p_imp = 1 - np.exp(-cumlam)
        imported = u[:, None] < p_imp
        # local: needs onward transmission; seeded imports mostly by k-1
        onward = rng.random(n) < cfg["p_local_given_import"]
        lam_prev = np.concatenate([np.zeros((n, 1)), cumlam[:, :-1]], axis=1)
        eff = cfg["local_lag_weight"] * lam_prev + (1 - cfg["local_lag_weight"]) * cumlam
        p_seed = 1 - np.exp(-eff)
        local = (u[:, None] < p_seed) & onward[:, None]
        # one-off exposure events (e.g. a symptomatic traveller transiting the
        # country): >=1 confirmed infection acquired in-country with probability p,
        # confirmed by horizon k with probability cdf[k]; such a case is both an
        # officially confirmed case and local transmission.
        ev = getattr(P, "SPILL_EXTRA_EVENTS", {}).get(c)
        if ev is not None:
            happens = rng.random(n) < ev["p"]
            t = rng.random(n)
            by_k = np.array([t < ev["cdf"][k] for k in range(4)]).T & happens[:, None]
            imported |= by_k
            local |= by_k
        res[c] = {"imported_case": imported.mean(axis=0),
                  "local_transmission": local.mean(axis=0)}
        imp_any |= imported
        loc_any |= local
    res["ANY_NEIGHBOUR"] = {"imported_case": imp_any.mean(axis=0),
                            "local_transmission": loc_any.mean(axis=0)}
    return res


# ------------------------------------------------------------------ writing
def fmt_int(v):
    return str(int(round(v)))


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def monotone(q):
    return np.maximum.accumulate(np.asarray(q, dtype=float))


def main(fdate):
    P = load_params(fdate)
    rng = np.random.default_rng(P.SEED)
    F = P.FORECAST_DATE.isoformat()
    A = P.ANCHOR_DATE.isoformat()
    hd = [h.isoformat() for h in P.HORIZON_DATES]
    dfa = [(h - P.ANCHOR_DATE).days for h in P.HORIZON_DATES]
    suffix = getattr(P, "SUFFIX", "")
    diag = {}

    sims, lam, days = simulate_numbers(P, rng)
    for m in ("cases", "deaths"):
        for k in range(1, 5):
            sims[m][k]["base7"] = np.full(P.N_SIMS, P.BASE7[m])

    # ---- numbers
    rows = []
    for m in ("cases", "deaths"):
        for typ in ("new", "cumulative"):
            prev = None
            for k in range(1, 5):
                x = sims[m][k]["new"] if typ == "new" else sims[m][k]["cum"]
                q = monotone(np.round(quantiles(x)))
                if typ == "cumulative":
                    q = np.maximum(q, P.ANCHOR[m])
                    if prev is not None:
                        q = np.maximum(q, prev)
                    prev = q
                rows.append([F, A, dfa[k - 1], P.COUNTRY, m, typ, f"+{k}", hd[k - 1]]
                            + [fmt_int(v) for v in q])
                diag[(m, typ, k)] = q
    write_csv(os.path.join(REPO, f"forecasts/all/numbers/{F}_full{suffix}.csv"),
              ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
               "type", "horizon", "horizon_date"] + QNAMES, rows)

    # ---- turning points
    rows = []
    tp = {}
    for m in ("cases", "deaths"):
        g_now = P.G_NOW[m]
        for k in range(1, 5):
            P._k = k
            last7 = sims[m][k]["last7"]  # 7-day reported count ending horizon_date
            cls = classify(last7, P.BASE7[m], g_now, P)
            probs = {e: float(np.mean(cls == e)) for e in
                     ("continued_trend", "plateau", "peak_decline", "reacceleration")}
            # round the three components, derive the rest so identities hold exactly
            pl, pd, ra = (round(probs[e], 2) for e in ("plateau", "peak_decline", "reacceleration"))
            anyc = round(pl + pd + ra, 2)
            ct = round(1 - anyc, 2)
            tp[(m, k)] = dict(continued_trend=ct, any_substantial_change=anyc,
                              plateau=pl, peak_decline=pd, reacceleration=ra)
            for e in ("continued_trend", "any_substantial_change", "plateau",
                      "peak_decline", "reacceleration"):
                rows.append([F, A, dfa[k - 1], P.COUNTRY, m, e, f"+{k}", hd[k - 1],
                             f"{tp[(m, k)][e]:.2f}"])
    write_csv(os.path.join(REPO, f"forecasts/all/turning_points/{F}_full{suffix}.csv"),
              ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
               "event", "horizon", "horizon_date", "probability"], rows)

    # ---- spillover
    sp = spillover(P, rng, sims)
    rows = []
    for c in list(P.SPILL.keys()) + ["ANY_NEIGHBOUR"]:
        for e in ("imported_case", "local_transmission"):
            v = np.maximum.accumulate(sp[c][e])
            if e == "local_transmission":
                v = np.minimum(v, np.maximum.accumulate(sp[c]["imported_case"]))
            if c == "ANY_NEIGHBOUR":
                # keep the simulated union inside the Frechet bounds of the ROUNDED
                # per-country values (rounding can break them for tiny probabilities)
                per = np.array([np.round(sp[x][e], 3) for x in P.SPILL])
                v = np.clip(v, per.max(axis=0), np.minimum(1, per.sum(axis=0)))
                v = np.maximum.accumulate(v)
            sp[c][e] = v
            for k in range(1, 5):
                rows.append([F, A, dfa[k - 1], P.COUNTRY, c, e, f"+{k}", hd[k - 1],
                             f"{v[k - 1]:.3f}"])
    write_csv(os.path.join(REPO, f"forecasts/all/spread/{F}_full{suffix}.csv"),
              ["forecast_date", "anchor_date", "days_from_anchor", "source_countries",
               "neighbour_country", "event", "horizon", "horizon_date", "probability"], rows)

    # ---- underreporting
    rows = []
    rr_med = {}
    for m in ("cases", "deaths"):
        rr, mu, sd = reporting_rate_draws(P, rng, m)
        q = quantiles(rr)
        rr_med[m] = float(q[9])
        diag[("rr", m)] = (q, mu, sd)
        if getattr(P, "TRANSFORM_FROM_ROUNDED", False):
            # (added 2026-11-18) transform the 3-dp rounded reporting rate so the
            # published factor equals 1 / published rate to within 0.005
            q = np.round(q, 3)
        ur = 1 - q[::-1]
        uf = 1 / q[::-1]
        rows.append([F, A, P.COUNTRY, m, "reporting_rate"] + [f"{v:.3f}" for v in q])
        rows.append([F, A, P.COUNTRY, m, "underreporting_rate"] + [f"{v:.3f}" for v in ur])
        rows.append([F, A, P.COUNTRY, m, "underreporting_factor"] + [f"{v:.2f}" for v in uf])
    write_csv(os.path.join(REPO, f"forecasts/all/underreporting/{F}_full{suffix}.csv"),
              ["forecast_date", "anchor_date", "country", "metric", "quantity"] + QNAMES, rows)

    # ---- late reporting
    rows = []
    cw = P.CURRENT_WEEK_ENDING
    for m in ("cases", "deaths"):
        L = late_reporting_draws(P, rng, m)
        diag[("late", m)] = L
        rows.append([F, A, cw.isoformat(), P.COUNTRY, m, "unreported_this_week", "0",
                     cw.isoformat()] + [f"{v:.3f}" for v in quantiles(L["u0"])])
        for k in range(1, 5):
            rows.append([F, A, cw.isoformat(), P.COUNTRY, m, "late_report_fraction",
                         f"+{k}", (cw + timedelta(days=7 * k)).isoformat()]
                        + [f"{v:.3f}" for v in quantiles(L["late"][k])])
        for k in range(1, 5):
            rows.append([F, A, cw.isoformat(), P.COUNTRY, m, "still_unreported_fraction",
                         f"+{k}", (cw + timedelta(days=7 * k)).isoformat()]
                        + [f"{v:.3f}" for v in quantiles(L["still"][k])])
    write_csv(os.path.join(REPO, f"forecasts/all/future_underreporting/{F}_full{suffix}.csv"),
              ["forecast_date", "anchor_date", "current_week_ending", "country", "metric",
               "quantity", "horizon", "horizon_week_ending"] + QNAMES, rows)

    # ---- diagnostics for the reasoning file
    print("=== NUMBERS (median [lo90, lo50, hi50, hi90])")
    for (m, typ, k), q in [(kk, v) for kk, v in diag.items() if isinstance(kk[0], str) and kk[0] in ("cases", "deaths")]:
        print(f"{m:6s} {typ:10s} +{k}: {q[9]:.0f} [{q[0]:.0f}, {q[4]:.0f}, {q[14]:.0f}, {q[18]:.0f}]")
    print("=== TURNING POINTS")
    for (m, k), v in tp.items():
        print(m, k, v)
    print("=== SPILLOVER (+1..+4)")
    for c, v in sp.items():
        print(f"{c:26s} imp {np.round(v['imported_case'], 3)} loc {np.round(v['local_transmission'], 3)}")
    print("=== UNDERREPORTING")
    for m in ("cases", "deaths"):
        q, mu, sd = diag[("rr", m)]
        print(m, "logit mu %.3f sd %.3f" % (mu, sd), "median %.3f lo90 %.3f hi90 %.3f" % (q[9], q[0], q[18]))
    print("=== LATE REPORTING (medians) and implied share of true cohort reported by +k")
    for m in ("cases", "deaths"):
        L = diag[("late", m)]
        u0 = np.median(L["u0"])
        print(m, "u0 %.3f" % u0,
              "late", [round(float(np.median(L["late"][k])), 3) for k in range(1, 5)],
              "still", [round(float(np.median(L["still"][k])), 3) for k in range(1, 5)],
              "implied rr*(1-still)", [round(rr_med[m] * (1 - float(np.median(L["still"][k]))), 3) for k in range(1, 5)])
        # identity check on scenarios
        err = np.max(np.abs(L["u0"] - sum(L["late"][k] for k in range(1, 5)) - L["still"][4]))
        print("   max scenario identity error", err)
    # death/case ratio and CFR paths
    for k in range(1, 5):
        rc = np.median(sims["deaths"][k]["new"]) / np.median(sims["cases"][k]["new"])
        cfr = np.median(sims["deaths"][k]["cum"] / sims["cases"][k]["cum"])
        print(f"+{k}: median deaths/cases new {rc:.3f}; median cumulative CFR {cfr:.4f}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "2026-09-30")
