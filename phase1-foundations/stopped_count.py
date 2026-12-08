fleet = [
    {"Id": "i-01", "State": "stopped"},
    {"Id": "i-02", "State": "running"},
    {"Id": "i-03", "State": "stopped"},
]

# target output :
# Stopped: 2 

# Function that counts the stopped instances from a list
# create a count variable 
# than a loop that will count the stopped instances
# return the number of stopped instances 

def count_stopped(instances):
    count_stopped = 0
    for instance in instances:
        if instance["State"] == "stopped":
            count_stopped = count_stopped + 1
    return count_stopped

# Call the function to record the number of stopped instance

result = count_stopped(fleet)

#Print the result 

print(f"Stopped: {result}")
