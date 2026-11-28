alerts = [
    {"Service": "payments-api", "Severity": "critical"},
    {"Service": "web-frontend", "Severity": "warning"},
    {"Service": "auth-service", "Severity": "critical"},
    {"Service": "search", "Severity": "info"},
]
# Target output:
# Critical alerts: 2
# Services affected: ['payments-api', 'auth-service']

# Create a count for alerts.
# and a list with the affected services.

critical_alerts = 0
affected_services = []

# Check the severity for critical errors,
# if critical add to the count, add the service to the list 

for alert in alerts:
    if alert["Severity"] == "critical":
        critical_alerts = critical_alerts + 1
        affected_services.append(alert["Service"])

# Print the alerts number. 
# and the affected services 

print(f"Critical alerts: {critical_alerts}")
print(f"Services affected: {affected_services}")
