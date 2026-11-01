# Dictionary practice
instance = {
    "InstanceId": "i-0a1b2c3d",
    "InstanceType": "t3.small",
    "State": {"Name": "running", "Code": 16},
    "Placement": {"AvailabilityZone": "eu-west-2a"},
    "Tags": [
        {"Key": "Name", "Value": "web-prod-01"},
        {"Key": "Env", "Value": "prod"},
    ],
}

print(f"{instance['Tags'][0]['Value']} ({instance['InstanceId']}) is {instance['State']['Name']}")
print(f"Type: {instance['InstanceType']} in {instance['Placement']['AvailabilityZone']}")
print(f"Environment: {instance['Tags'][1]['Value']}")
print(f"Public IP: {instance.get('PublicIpAddress', 'none')}")
