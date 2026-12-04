import csv, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "common"))
from style import new_axes, NAVY, LBLUE, GREY
os.makedirs(os.path.join(HERE, "output"), exist_ok=True)

ENROLL_BENCHMARK, VERIFY_BENCHMARK = 300, 25000      # monthly benchmarks in the 2025 license exhibit
FORECAST_12M = 560000                                # CLEAR's projection in the June 2025 county staff report
FORECAST = FORECAST_12M / 12
rows = [r for r in csv.DictReader(open(os.path.join(HERE, "data", "sna_monthly.csv"))) if r["full_month"] == "1"]
months = [r["month"] for r in rows]
enr = [int(r["new_enrollments"]) for r in rows]
ver = [int(r["verifications"]) for r in rows]
a_e, a_v = sum(enr) / len(enr), sum(ver) / len(ver)
print(f"Full months: {months[0]} to {months[-1]} ({len(months)})")
print(f"Average monthly verifications {a_v:,.0f}  vs CLEAR forecast {FORECAST:,.0f}: {a_v / FORECAST - 1:+.1%}")
print(f"Best month ({months[ver.index(max(ver))]}) annualized {max(ver) * 12:,.0f}  vs forecast {FORECAST_12M:,}: {max(ver) * 12 / FORECAST_12M - 1:+.1%}")
print(f"Average monthly verifications {a_v:,.0f}  vs license benchmark {VERIFY_BENCHMARK:,}: {a_v / VERIFY_BENCHMARK - 1:+.1%}")
print("Months with verifications below the license benchmark:", sum(v < VERIFY_BENCHMARK for v in ver), "of", len(ver))
print(f"Average monthly enrollments   {a_e:,.0f}  vs license benchmark {ENROLL_BENCHMARK:,}: {a_e / ENROLL_BENCHMARK:.2f}x")

with open(os.path.join(HERE, "output", "share_of_benchmark.csv"), "w", newline="") as f:
    c = csv.writer(f, lineterminator="\n")
    c.writerow(["month", "enrollments_pct_of_benchmark", "verifications_pct_of_benchmark", "verifications_pct_of_forecast"])
    for m, e, v in zip(months, enr, ver):
        c.writerow([m, round(e / ENROLL_BENCHMARK * 100), round(v / VERIFY_BENCHMARK * 100), round(v / FORECAST * 100)])

fig, ax = new_axes()
x = range(len(months))
ax.plot(x, [v / 1000 for v in ver], color=NAVY, lw=1.75, marker="o", ms=4, label="Actual")
ax.plot(x, [FORECAST / 1000] * len(months), color=LBLUE, lw=1.25, ls="--", label="CLEAR forecast")
ax.annotate(f"{ver[-1] / 1000:.1f}", (len(months) - 1, ver[-1] / 1000), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=8)
ax.annotate(f"{FORECAST / 1000:.1f}", (len(months) - 3, FORECAST / 1000), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=8)
ax.set_xticks(list(x))
ax.set_xticklabels(months, rotation=0, fontsize=7)
ax.set_ylim(0, 60)
ax.set_ylabel("Verifications per month, 000s", fontsize=8)
ax.legend(frameon=False, fontsize=8, loc="upper left", ncol=2)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "chart_john_wayne.png"))
