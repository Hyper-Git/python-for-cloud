#prediction 1 
def show_divider():
    print("----------")

print("Report start")
show_divider()
print("web-01: OK")
print("db-01: OK")
show_divider()
print("Report end")

# Prediction 2 

def disk_status(name, percent):
    if percent >= 80:
        print(f"ALERT {name}: {percent}%")
    else:
        print(f"OK {name}: {percent}%")

disk_status("web-01", 72)
disk_status("db-01", 91)
disk_status("cache-01", 80)

# Prediction 3 

def alert_level(percent):
    if percent >= 90:
        return "CRITICAL"
    if percent >= 80:
        return "WARNING"
    return "OK"

level = alert_level(85)
print(f"Disk: {level}")
print(f"CPU: {alert_level(95)}")
print(alert_level(40))

result = print("hello")
print(result)

# Prediction 4 

def check(name, value, limit=80):
    if value >= limit:
        return f"ALERT {name}: {value}% (limit {limit}%)"
    return f"OK {name}: {value}%"

print(check("disk", 85))
print(check("cpu", 85, 90))
print(check("memory", 95, limit=90))

# Prediction 5 

def count_ports(ports):
    count = 0
    for port in ports:
        count = count + 1
    return count

web_ports = count_ports([80, 443])
print(f"Web ports: {web_ports}")
print(f"Count: {count}")