import platform
from datetime import datetime

print("CYBERSECURITY SYSTEM AUDIT")
print("--------------------------")

system = platform.system()
version = platform.version()
machine = platform.machine()
time = datetime.now()

print("Operating System:", system)
print("System Version:", version)
print("Machine Type:", machine)
print("Audit Date:", time)

with open("audit_log.txt", "w") as file:
    file.write("CYBERSECURITY SYSTEM AUDIT\n")
    file.write("--------------------------\n")
    file.write(f"Operating System: {system}\n")
    file.write(f"System Version: {version}\n")
    file.write(f"Machine Type: {machine}\n")
    file.write(f"Audit Date: {time}\n")

print("\nAudit completed successfully!")
print("Report saved to audit_log.txt")
