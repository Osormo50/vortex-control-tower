def savings_pct(incumbent, bid):
    """Return the % saved vs the incumbent price (negative = more expensive)"""
    total_savings = (incumbent - bid) / incumbent * 100
    return total_savings

def big_spread_pct(prices):
    pass


