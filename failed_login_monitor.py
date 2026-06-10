log_file = "auth.log"

failed_attempts = 0
ips = []

with open(log_file, "r") as file:
   for line in file:
       if "Failed password" in line:
          failed_attempts += 1

          words = line.split()
          ip = words[-1]
          ips.append(ip)

print(f"Failed login attempts detected: {failed_attempts}")

unique_ips = set(ips)

print("Source IP addresses:")

for ip in unique_ips:
    print(ip)

if failed_attempts > 5:
   print("ALERT: Possible brute-force attack detected!")
