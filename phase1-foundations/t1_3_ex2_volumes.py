# EBS volumes check

volumes = [
    {"VolumeId": "vol-001", "Size": 8, "State": "in-use", "Encrypted": True},
    {"VolumeId": "vol-002", "Size": 100, "State": "available", "Encrypted": True},
]

volumes.append({"VolumeId": "vol-003", "Size": 500, "State": "available"})

print(f"Volumes: {len(volumes)}")
print(f"First volume size: {volumes[0]['Size']} GB")
print(f"Newest volume: {volumes[-1]['VolumeId']} ({volumes[-1]['Size']} GB, {volumes[-1]['State']})")
print(f"Newest encrypted: {volumes[-1].get('Encrypted', 'unknown')}")
