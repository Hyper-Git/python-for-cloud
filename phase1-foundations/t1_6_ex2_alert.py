# The business problem: most services alert at 80% disk, but the database team wants 90%, because their disks always run fuller.
# One function should handle both.

# Target output:
# ALERT web-01: 85%
# OK web-02: 70%
# OK db-01: 85%
# ALERT db-02: 92%

# Function that will alert if the threshold is above 80 for web servers,
# and above 90 for data base

def disk_alert(name, percent, threshold=80):
    if percent >= threshold:
        return f"ALERT {name}: {percent}%"
    return f"OK {name}: {percent}%"

# Print the status and disk percentage 
print(disk_alert("web-01", 85))
print(disk_alert("web-02", 70))
print(disk_alert("db-01", 85, 90))
print(disk_alert("db-02", 92, 90))
