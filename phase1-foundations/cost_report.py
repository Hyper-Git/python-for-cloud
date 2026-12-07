# Target output 
# web-01: $8.47 per month

# function that will calculate the monthly cost 

def cost_report(name, hourly):
    monthly_cost = hourly * 730
    return f"{name}: ${monthly_cost:.2f} per month"

cost = cost_report("web-01", 0.0116)

print(cost)
