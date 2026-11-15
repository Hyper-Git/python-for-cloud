# Loops
regions = ["eu-west-1", "eu-west-2", "us-east-1"]

for region in regions:
    print(f"Scanning {region}...")
    print("---")

print(f"Scanned {len(regions)} regions")

#Loops and if's 

services = ["nginx", "sshd", "postgres", "redis"]
down = "postgres"

for service in services:
    if service == down:
        print(f"{service}: DOWN")
    else:
        print(f"{service}: running")

print("Service check complete")

# Filter alerts 

disk_usage = [55, 91, 78, 96, 82, 40]
critical = []
warning_count = 0

for disk in disk_usage:
    if disk >= 90:
        critical.append(disk)
    elif disk >= 80:
        warning_count = warning_count + 1

print(f"Critical: {critical}")
print(f"Warnings: {warning_count}")
print(f"Checked: {len(disk_usage)}")