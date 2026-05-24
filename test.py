daily_returns = [0.02, -0.01, 0.03, -0.005, 0.015]

# Write your list comprehension here
result = [p*252 for p in daily_returns if p > 0]


# Print result
print("Annualized positive returns:", result)