# Dictionaries 
instance = {
    "InstanceId": "i-0abc123",
    "InstanceType": "t3.micro",
    "State": "running",
    "CpuCount": 2,
}

print(instance["InstanceId"])
print(instance["CpuCount"] * 2)
print(f"{instance['InstanceId']} is {instance['State']}")
print(len(instance))


bucket = {"Name": "cornel-logs", "Region": "eu-west-2"}

bucket["Versioning"] = "Enabled"
bucket["Region"] = "eu-west-1"

print(bucket["Region"])
print(len(bucket))
print(bucket.get("Encryption", "not set"))
print(bucket.get("Name", "not set"))


server = {
    "InstanceId": "i-0def456",
    "SecurityGroups": ["sg-web", "sg-ssh", "sg-monitoring"],
    "Tags": [
        {"Key": "Name", "Value": "db-01"},
        {"Key": "Env", "Value": "staging"},
    ],
}

print(server["SecurityGroups"][1])
print(len(server["SecurityGroups"]))
print(server["Tags"][1]["Value"])
print(server["Tags"][0])
