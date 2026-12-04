import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, "output"), exist_ok=True)

rows = list(csv.DictReader(open(os.path.join(HERE, "data", "signups_marketing.csv"))))
out = [["period", "sign_ups_000", "sign_ups_ex_shutdown_000", "marketing_per_sign_up_usd"]]
print(f"{'period':8} {'sign-ups':>9} {'ex-shutdown':>12} {'S&M $M':>8} {'per sign-up':>12}")
for r in rows:
    start, net, ret = float(r["members_start_000"]), float(r["net_adds_000"]), float(r["retention_used"])
    lost = start * (1 - ret)                        # members who left during the year
    signups = net + lost                            # so sign-ups = net adds + members who left
    ex = signups - float(r["shutdown_joiners_000"])
    per = float(r["sales_and_marketing_usd_m"]) * 1000 / ex
    print(f"{r['period']:8} {signups:9,.0f} {ex:12,.0f} {float(r['sales_and_marketing_usd_m']):8.1f} {per:12.2f}")
    out.append([r["period"], round(signups), round(ex), round(per, 2)])
q = list(csv.DictReader(open(os.path.join(HERE, "data", "q3_2026.csv"))))[0]
s = float(q["net_adds_000"]) + float(q["members_lost_000"])
per = float(q["sales_and_marketing_usd_m"]) * 1000 / s
print(f"{q['period']:8} {s:9,.0f} {s:12,.0f} {float(q['sales_and_marketing_usd_m']):8.1f} {per:12.2f}")
out.append([q["period"], round(s), round(s), round(per, 2)])
with open(os.path.join(HERE, "output", "marketing_per_sign_up.csv"), "w", newline="") as f:
    csv.writer(f, lineterminator="\n").writerows(out)
