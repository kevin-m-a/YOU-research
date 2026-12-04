import csv, os, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
LIST_PRICE = 219
rows = list(csv.DictReader(open(os.path.join(HERE, "data", "winback_emails.csv"))))
d = [datetime.date.fromisoformat(r["date"]) for r in rows]
offers = [r for r in rows if r["offer"] != "Cancelled"]
prices = [int(r["price_after_discount_usd"]) for r in rows if r["price_after_discount_usd"]]
print("Membership ended:", d[0])
print("Win-back offers received:", len(offers), "in", (d[-1] - d[0]).days, "days")
print("First offer:", offers[0]["date"], offers[0]["subject_line"])
print(f"Lowest price offered: ${min(prices)} ({1 - min(prices) / LIST_PRICE:.0%} below the ${LIST_PRICE} list price), first on",
      next(r["date"] for r in rows if r["price_after_discount_usd"] == str(min(prices))))
by_month = {}
for r in offers:
    by_month[r["date"][:7]] = by_month.get(r["date"][:7], 0) + 1
print("Offers by month:", by_month)
