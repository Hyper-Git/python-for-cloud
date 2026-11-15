instances = [
    {"InstanceId": "i-0a1", "Name": "web-01", "State": "running"},
    {"InstanceId": "i-0b2", "Name": "web-02", "State": "running"},
    {"InstanceId": "i-0c3", "Name": "db-01", "State": "running"},
    {"InstanceId": "i-0d4", "Name": "cache-01", "State": "stopped"},
    {"InstanceId": "i-0e5", "Name": "worker-01", "State": "pending"},
]

stopped_names = []
running_count = 0

for instance in instances:
    if instance['State'] == "stopped":
        stopped_names.append(instance['Name'])
    elif instance['State'] == "running":
        running_count = running_count + 1 

print(f"Checked {len(instances)} instances")
print(f"Running: {running_count}")
print(f"Stopped: {stopped_names}")
