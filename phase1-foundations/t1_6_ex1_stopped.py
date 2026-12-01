# Exercise 1: reusable stopped-instance finder

prod = [
    {"Id": "i-01", "State": "running"},
    {"Id": "i-02", "State": "stopped"},
    {"Id": "i-03", "State": "running"},
]
staging = [
    {"Id": "i-10", "State": "stopped"},
    {"Id": "i-11", "State": "stopped"},
]

# Target output

# Prod stopped: ['i-02']
# Staging stopped: ['i-10', 'i-11']

# Create a function that will filter for stopped Instances
# first create an empty list
# then loop through the State and attach stopped instances Ids to the list
# return the list

def find_stopped(instances):
    stopped_ids = []
    for instance in instances:
        if instance["State"] == "stopped":
            stopped_ids.append(instance["Id"])
    return stopped_ids

# call the function for both environments

stopped_prod = find_stopped(prod)
stopped_staging = find_stopped(staging)

# and print the results

print(f"Prod stopped: {stopped_prod}")
print(f"Staging stopped: {stopped_staging}")
