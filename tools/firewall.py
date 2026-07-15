import subprocess

def block_ip(ip_address: str):
    """Blocks a suspicious IP address"""
    print(f"🚨 BLOCKING IP: {ip_address}")
    # In a real Linux system this would run:
    # subprocess.run(["iptables", "-A", "INPUT", "-s", ip_address, "-j", "DROP"])
    
    # For now, we log it to simulate the action
    with open("logs/blocked_ips.txt", "a") as f:
        f.write(f"BLOCKED: {ip_address}\n")
    return f"IP {ip_address} has been blocked successfully"

def isolate_port(port_number: int):
    """Closes down a compromised port"""
    print(f"🔒 ISOLATING PORT: {port_number}")
    with open("logs/blocked_ips.txt", "a") as f:
        f.write(f"PORT CLOSED: {port_number}\n")
    return f"Port {port_number} has been isolated"