instance = {
    "InstanceId": "i-0abc123",
    "State": {"Name": "stopped"},
    "Tags": [{"Key": "Name", "Value": "web-01"}],
}

instance_id = instance["InstanceId"]
instance_state = instance["State"]["Name"]

if instance["Tags"]:
    print(f"{instance_id}: tagged")
else:
    print(f"{instance_id}: WARNING no tags")

if instance_state == "running":
    print(f"{instance_id}: running")
else:
    print(f"{instance_id}: ALERT state is {instance_state}")
