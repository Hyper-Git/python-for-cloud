thresholds = {"cpu": 90, "memory": 85, "disk": 80}
current = {"cpu": 72, "memory": 91, "disk": 80}

for metric, limit in thresholds.items():
    value = current[metric]
    if value >= limit:
        print(f"ALERT {metric}: {value}% (limit {limit}%)")
    else:
        print(f"OK {metric}: {value}%")

# Loop inside a loop 

security_groups = [
    {"GroupName": "web-sg", "Ports": [80, 443]},
    {"GroupName": "admin-sg", "Ports": [22, 3389, 443]},
]

for sg in security_groups:
    print(f"{sg['GroupName']}:")
    for port in sg["Ports"]:
        if port == 22 or port == 3389:
            print(f"  {port} WARNING admin port")
        else:
            print(f"  {port} ok")

print("Audit done")