for i in range(1, 4):
    print(f"Ping attempt {i}")

print("---")

regions = ["eu-west-1", "eu-west-2", "us-east-1"]

for number, region in enumerate(regions, start=1):
    print(f"{number}/{len(regions)}: scanning {region}")

print("---")

disk = 95

while disk >= 80:
    print(f"Disk at {disk}%, deleting old logs...")
    disk = disk - 6

print(f"Disk now at {disk}%")