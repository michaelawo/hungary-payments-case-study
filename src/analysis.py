"""Hungarian payments case study: analysis and charts.

Reads the sourced CSVs in data/, prints the key metrics and saves charts to charts/.
Run: python src/analysis.py
"""
from pathlib import Path
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA, CHARTS = ROOT / "data", ROOT / "charts"
CHARTS.mkdir(exist_ok=True)

NAVY, GREY, INK, MUTED = "#1F3864", "#B8BEC8", "#1A1A1A", "#5A6270"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 12, "axes.edgecolor": MUTED,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED,
})


def read(name):
    with open(DATA / name, newline="") as f:
        return list(csv.DictReader(f))


ind = read("hungary_payments_indicators.csv")
def series(key):
    return {int(r["year"]): float(r["value"]) for r in ind if r["indicator"] == key}


def cagr(start, end, years):
    return (end / start) ** (1 / years) - 1


# ---- Key metrics ----------------------------------------------------------
cards_n, cards_v = series("card_purchases_domestic_number"), series("card_purchases_domestic_value")
qvik_n = series("qvik_qr_nfc_deeplink_payments_number")[2024]
metrics = {
    "Card purchases CAGR 2019-24 (number)": cagr(cards_n[2019], cards_n[2024], 5),
    "Card purchases CAGR 2019-24 (value)": cagr(cards_v[2019], cards_v[2024], 5),
    "qvik QR/NFC/link payments as share of card purchases, 2024": qvik_n / cards_n[2024],
    "Smallest-merchant cost vs largest-merchant cost (x)": 3.4 / 0.6,
}
for k, v in metrics.items():
    print(f"{k}: {v:.4%}" if "x)" not in k else f"{k}: {v:.1f}x")


def finish(ax, title, subtitle, fname, source):
    ax.set_title(title, loc="left", fontsize=15, fontweight="bold", color=INK, pad=28)
    ax.text(0, 1.02, subtitle, transform=ax.transAxes, fontsize=11, color=MUTED)
    ax.figure.text(0.01, 0.01, "Source: " + source, fontsize=9, color=MUTED)
    ax.figure.tight_layout(rect=(0, 0.04, 1, 1))
    ax.figure.savefig(CHARTS / fname, dpi=200)
    plt.close(ax.figure)


def bars(ax, labels, values, colors, fmt):
    b = ax.bar(labels, values, color=colors, width=0.55, edgecolor="white", linewidth=2)
    for rect, v in zip(b, values):
        ax.text(rect.get_x() + rect.get_width() / 2, v, fmt(v), ha="center", va="bottom",
                fontsize=12, color=INK, fontweight="bold")
    ax.set_yticks([]); ax.tick_params(axis="x", length=0)
    ax.set_ylim(0, max(values) * 1.18)


# 1. Acceptance cost for the smallest merchants is rising, away from the target
cost = series("acceptance_cost_smallest_merchants")
fig, ax = plt.subplots(figsize=(8, 4.5))
yrs = sorted(cost)
bars(ax, [str(y) for y in yrs] + ["2030 target"], [cost[y] for y in yrs] + [1.5],
     [GREY] * (len(yrs) - 1) + [NAVY, "white"], lambda v: f"{v:.1f}%")
ax.patches[-1].set_edgecolor(NAVY); ax.patches[-1].set_linestyle("--"); ax.patches[-1].set_linewidth(1.5)
finish(ax, "Small merchants pay more each year to accept cards",
       "Acceptance cost as % of turnover, merchants with HUF 0–1m quarterly electronic turnover",
       "01_small_merchant_cost_trend.png", "MNB Payment Systems Reports 2024 and 2025")

# 2. Cost by merchant size
seg = read("acceptance_cost_by_merchant_size_2024.csv")
fig, ax = plt.subplots(figsize=(8, 4.5))
bars(ax, [f"{r['merchant_segment']}\n({r['quarterly_electronic_turnover']}/qtr)" for r in seg],
     [float(r["acceptance_cost_pct"]) for r in seg], [NAVY, GREY, GREY], lambda v: f"{v:.1f}%")
finish(ax, "The smallest merchants pay almost 6x the largest",
       "Average card acceptance cost as % of turnover, 2024", "02_cost_by_merchant_size.png",
       "MNB Payment Systems Report 2025")

# 3. Electronic share by ticket size
fig, ax = plt.subplots(figsize=(8, 4.5))
tk = read("electronic_share_by_ticket_size_2024.csv")
bars(ax, ["Under HUF 5,000", "HUF 5,000 and above"], [float(r["electronic_share_pct_low"]) for r in tk], [NAVY, GREY],
     lambda v: f"{v:.0f}%")
ax.text(1, float(tk[1]["electronic_share_pct_low"]) + 6, "(55–67% across bands)", ha="center", fontsize=10, color=MUTED)
finish(ax, "Small purchases are where cash still dominates",
       "Share of in-store purchases paid electronically, by purchase value, 2024",
       "03_electronic_share_by_ticket.png", "MNB Payment Systems Report 2025")

# 4. Electronic share over time
es = series("electronic_share_all_transactions")
fig, ax = plt.subplots(figsize=(8, 4.5))
bars(ax, [str(y) for y in sorted(es)], [es[y] for y in sorted(es)],
     [GREY] * (len(es) - 1) + [NAVY], lambda v: f"{v:.0f}%")
finish(ax, "Electronic payments are rising but still a minority",
       "Electronic share of all payment transactions, by number", "04_electronic_share_trend.png",
       "MNB Payment Systems Reports 2024 and 2025")

# 5. Merchant cost model
a = {r["parameter"]: float(r["value"]) for r in read("merchant_cost_model_assumptions.csv")}
annual = a["quarterly_electronic_turnover"] * 4
scen = [("Card today", a["card_cost_today"]), ("Card at 1.5%\n(MNB 2030 target)", a["card_cost_mid_merchant_rate"]),
        ("qvik scenario\n(assumed 0.5%)", a["qvik_cost_scenario"])]
costs = [annual * p / 100 for _, p in scen]
print("\nMerchant cost model, annual electronic turnover HUF {:,.0f}".format(annual))
for (n, p), c in zip(scen, costs):
    print(f"  {n.splitlines()[0]:<14} {p:.1f}% -> HUF {c:,.0f} per year")
print(f"  Saving card today -> 1.5%: HUF {costs[0]-costs[1]:,.0f}")
fig, ax = plt.subplots(figsize=(8, 4.5))
bars(ax, [n for n, _ in scen], [c / 1000 for c in costs], [NAVY, GREY, GREY],
     lambda v: f"HUF {v:.0f}k")
finish(ax, "What payment acceptance costs a small café per year",
       "Illustrative: HUF 4m annual electronic turnover. qvik fee is an assumption, not a published price",
       "05_merchant_cost_model.png", "MNB Payment Systems Report 2025; own assumptions (see data/)")
print("\nCharts saved to", CHARTS)
