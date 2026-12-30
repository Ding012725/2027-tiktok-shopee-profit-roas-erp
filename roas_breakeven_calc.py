def breakeven_roas(price, cogs_and_fees):
    margin = price - cogs_and_fees
    be_roas = (price / margin) if margin > 0 else 0
    print(f"Unit Profit: ${margin:.2f} | Break-Even ROAS: {be_roas:.2f}x")

if __name__ == "__main__":
    breakeven_roas(39.0, 14.5)
