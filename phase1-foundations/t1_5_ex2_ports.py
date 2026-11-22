security_groups = [
    {"GroupName": "web-sg", "Ports": [80, 443]},
    {"GroupName": "admin-sg", "Ports": [22, 3389, 443]},
    {"GroupName": "bastion-sg", "Ports": [22]},
    {"GroupName": "db-sg", "Ports": [5432, 3389]},
]

findings = []
ports_checked = 0

for sg in security_groups:
    for port in sg["Ports"]:
        ports_checked = ports_checked + 1
        if port == 22 or port == 3389:
            findings.append(f"{sg['GroupName']}:{port}")

print(f"Ports checked: {ports_checked}")
print(f"Admin ports exposed: {len(findings)}")
print(f"Findings: {findings}")
