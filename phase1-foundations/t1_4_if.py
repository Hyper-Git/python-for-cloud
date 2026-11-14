state = "stopped"

if state == "running":
    print("Instance is healthy")
else:
    print("ALERT: instance is not running")

print("Check done")

disk = 85

if disk >= 80:
    print("Disk warning")
    print("Clean up logs")

print(f"Disk at {disk}%")

memory = 82

if memory >= 95:
    print("CRITICAL: memory")
elif memory >= 80:
    print("WARNING: memory")
elif memory >= 60:
    print("NOTICE: memory")
else:
    print("OK: memory")

security_groups = []
volume = {"VolumeId": "vol-001", "Encrypted": True}
owner = volume.get("Owner")

if security_groups:
    print("Has security groups")
else:
    print("No security groups attached")

if not volume["Encrypted"]:
    print("ALERT: unencrypted volume")
else:
    print("Volume encrypted")

if owner:
    print(f"Owner: {owner}")
else:
    print("No owner set")
