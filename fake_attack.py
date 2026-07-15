import time

# Simulates a brute force + SQL injection attack
attack_logs = [
    "192.168.1.100 - - Failed password for admin",
    "192.168.1.100 - - Failed password for root",
    "192.168.1.100 - - Failed password for user",
    "192.168.1.100 - - Failed password for admin",
    "192.168.1.100 - - Failed password for root",
    "192.168.1.100 - - SELECT * FROM users WHERE '1'='1",
    "192.168.1.100 - - Failed password for admin",
    "192.168.1.100 - - Connection attempt on port 22",
    "192.168.1.100 - - DROP TABLE users;--",
    "192.168.1.100 - - Failed password for administrator",
]

print("💀 Attack simulation starting...")
print("=" * 50)

with open("logs/network.log", "a") as f:
    for log in attack_logs:
        f.write(log + "\n")
        print(f"   Writing: {log}")
        time.sleep(0.5)

print("\n✅ Attack simulation complete.")