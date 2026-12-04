import csv, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "common"))
from style import new_axes, NAVY, LBLUE, GREY
os.makedirs(os.path.join(HERE, "output"), exist_ok=True)

rows = list(csv.DictReader(open(os.path.join(HERE, "data", "sfo_alclear_sales.csv"))))
years = [int(r["calendar_year"]) for r in rows]
sales = [int(r["alclear_sales_usd"]) / 1e6 for r in rows]
growth = [None] + [sales[i] / sales[i - 1] - 1 if years[i] - years[i - 1] == 1 else None for i in range(1, len(sales))]
for y, s, g in zip(years, sales, growth):
    print(y, f"${s:.1f}M", "" if g is None else f"{g:+.1%}")

with open(os.path.join(HERE, "output", "sfo_sales_growth.csv"), "w", newline="") as f:
    c = csv.writer(f, lineterminator="\n")
    c.writerow(["calendar_year", "alclear_sales_usd_m", "growth"])
    for y, s, g in zip(years, sales, growth):
        c.writerow([y, round(s, 3), "" if g is None else round(g, 4)])

fig, ax = new_axes(4.5, 3.2)
bars = ax.bar([str(y) if g is None else f"{y} ({g:+.0%})" for y, g in zip(years, growth)], sales, color=NAVY, width=0.65)
for b, s in zip(bars, sales):
    ax.text(b.get_x() + b.get_width() / 2, s + 0.8, f"${s:.1f}", ha="center", fontsize=8)
ax.spines["left"].set_visible(False)
ax.set_yticks([])
ax.set_ylim(0, 55)
ax.tick_params(axis="x", labelsize=7)
ax.set_title("Sales CLEAR reports to SFO ($ millions)", fontsize=8, loc="left")
fig.tight_layout()
fig.savefig(os.path.join(HERE, "chart_sfo_sales.png"))
