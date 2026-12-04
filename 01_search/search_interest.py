import csv, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "common"))
from style import new_axes, NAVY, LBLUE, GREY
os.makedirs(os.path.join(HERE, "output"), exist_ok=True)

rows = list(csv.DictReader(open(os.path.join(HERE, "data", "google_trends_monthly.csv"))))
months = [r["month"] for r in rows]
raw = {k: [int(r[k]) for r in rows] for k in ("clear_plus", "cancel_clear_membership")}

def avg(k, year, first=7, last=11):
    v = [x for m, x in zip(months, raw[k]) if m[:4] == str(year) and first <= int(m[5:]) <= last]
    return sum(v) / len(v)

base = {k: sum(x for m, x in zip(months, raw[k]) if m[:4] == "2024") / 12 for k in raw}
idx = {k: [x / base[k] * 100 for x in raw[k]] for k in raw}

print("July to November average, Google index (each term's own peak = 100)")
for k in raw:
    a25, a26 = avg(k, 2025), avg(k, 2026)
    print(f"  {k:26s} 2025 {a25:5.1f}   2026 {a26:5.1f}   change {a26 / a25 - 1:+.0%}")
print("November 2026, multiple of 2024 average:", {k: f"{idx[k][-1] / 100:.1f}x" for k in idx})
print("Peak, multiple of 2024 average:", {k: (f"{max(idx[k]) / 100:.1f}x", months[idx[k].index(max(idx[k]))]) for k in idx})

with open(os.path.join(HERE, "output", "search_index_2024_100.csv"), "w", newline="") as f:
    c = csv.writer(f, lineterminator="\n")
    c.writerow(["month", "clear_plus_index", "cancel_clear_membership_index"])
    for m, a, b in zip(months, idx["clear_plus"], idx["cancel_clear_membership"]):
        c.writerow([m, round(a, 1), round(b, 1)])

start = months.index("2023-01")
fig, ax = new_axes()
x = range(len(months) - start)
ax.plot(x, [v / 100 for v in idx["clear_plus"][start:]], color=NAVY, lw=1.75, label='"clear plus"')
ax.plot(x, [v / 100 for v in idx["cancel_clear_membership"][start:]], color=LBLUE, lw=1.75, label='"cancel clear membership"')
ticks = [i for i in x if months[start + i][5:] in ("01", "07")]
ax.set_xticks(ticks)
ax.set_xticklabels([months[start + i] for i in ticks])
ax.set_ylabel("Search interest, multiple of 2024 average", fontsize=8)
ax.set_yticks([0, 3, 6, 9, 12])
ax.set_yticklabels(["0x", "3x", "6x", "9x", "12x"])
ax.legend(frameon=False, fontsize=8, loc="upper left")
fig.tight_layout()
fig.savefig(os.path.join(HERE, "chart_search_interest.png"))
