"""Dividend projection with optional DRIP and withholding tax."""

def project(price, dividend, growth, years, shares, drip=True, tax=0.0):
    income = 0.0
    for y in range(1, years + 1):
        div = dividend * (1 + growth) ** (y - 1)
        cash = shares * div
        pay = cash * (1 - tax)
        income += pay
        if drip:
            shares += pay / price
        price *= 1 + growth * 0.6
    return {"shares_end": round(shares, 2), "income_total": round(income, 2),
            "yield_on_cost": round(dividend / price * 100.0, 2) if price else 0.0}
