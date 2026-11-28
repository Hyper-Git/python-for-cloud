# Task: Finance wants to know how much money unattached EBS volumes are wasting each month. 
# An "available" volume isn't attached to anything, so you're paying for storage nobody's using.


volumes = [
    {"VolumeId": "vol-01", "Size": 100, "State": "in-use"},
    {"VolumeId": "vol-02", "Size": 250, "State": "available"},
    {"VolumeId": "vol-03", "Size": 50, "State": "available"},
    {"VolumeId": "vol-04", "Size": 500, "State": "in-use"},
]

price_per_gb = 0.0928

# Target output :
# Unattached volumes: [list of IDs]
# Wasted storage: ___ GB
# Monthly waste: $___.__

unused_volumes_in_gb = 0
unattached_volumes = []

# Create a list with unattached volumes
# Calculate the storage that is not used in GB
# Calculate the montly cost of the unused volumes 

for volume in volumes:
    if volume["State"] == "available":
        unattached_volumes.append(volume["VolumeId"])
        unused_volumes_in_gb = unused_volumes_in_gb + volume["Size"]

monthly_waste = unused_volumes_in_gb * price_per_gb

# Prints the unattached volumes list 
# total unused volumes in GB 
# and momtly cost of the unused volumes 

print(f"Unattached volumes: {unattached_volumes}")
print(f"Wasted storage: {unused_volumes_in_gb} GB")
print(f"Monthly waste: ${monthly_waste:.2f}")
