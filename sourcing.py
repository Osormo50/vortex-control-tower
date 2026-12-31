import data

def savings_pct(incumbent, bid):
    """Return the % saved vs the incumbent price (negative = more expensive)"""
    total_savings = (incumbent - bid) / incumbent * 100
    return total_savings

def big_spread_pct(prices):
    """Return the % gap between the highest and lowest bid for one part."""
    max_bid = max(prices)
    min_bid = min(prices)
    bid_spread = (max_bid - min_bid)/min_bid * 100
    return bid_spread





