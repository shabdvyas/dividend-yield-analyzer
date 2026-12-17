# Dividend Yield Analyzer
def dividend_yield(annual_dividend,price):return annual_dividend/price
def payout_ratio(dividend_per_share,eps):return dividend_per_share/eps if eps else float("inf")
def cagr(start,end,years):return (end/start)**(1/years)-1
def drip_projection(shares,price,dividend_per_share,price_growth,div_growth,years):
    rows=[]
    for y in range(1,years+1):
        dps=dividend_per_share*(1+div_growth)**(y-1)
        income=shares*dps;price*=1+price_growth;shares+=income/price
        rows.append((y,round(shares,2),round(income,2),round(shares*price,2)))
    return rows
def safety(payout,yield_pct):
    if payout>1:return "Unsafe: paying more than earnings"
    if payout>0.8:return "Stretched payout"
    if yield_pct>0.08:return "Very high yield - check for a dividend trap"
    return "Comfortable"
if __name__=="__main__":
    price,dps,eps=850,34,68
    y=dividend_yield(dps,price);p=payout_ratio(dps,eps)
    print(f"Yield: {y:.2%}  Payout ratio: {p:.1%}  Verdict: {safety(p,y)}")
    print(f"5-year dividend CAGR (20 -> 34): {cagr(20,34,5):.2%}")
    print("Year Shares DividendIncome PortfolioValue")
    for row in drip_projection(100,price,dps,0.08,0.06,5):print(row)
