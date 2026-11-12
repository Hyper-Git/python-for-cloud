server = {"Name": "web-01", "DiskUsedPercent": 90}
disk = server['DiskUsedPercent']

if disk >= 90:
    print(f"CRITICAL: {server['Name']} disk at {disk}%")
elif disk >= 80:
    print(f"WARNING: {server['Name']} disk at {disk}%")
else:
    print(f"OK: {server['Name']} disk at {disk}%")
