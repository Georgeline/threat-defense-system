from tools.firewall import block_ip, isolate_port

# Memory - tracks what's already been blocked
blocked_ips = set()
blocked_ports = set()

def respond_to_threat(prediction: dict) -> str:
    """Takes action based on the predictor's findings"""
    
    if not prediction.get("threat_detected"):
        return "✅ No threat detected. Network is safe."
    
    confidence = prediction.get("confidence", 0)
    suspicious_ip = prediction.get("suspicious_ip")
    threat_type = prediction.get("threat_type")
    
    if confidence >= 80 and suspicious_ip:
        actions_taken = []
        
        print(f"\n⚠️  THREAT CONFIRMED: {threat_type.upper()}")
        print(f"   Confidence: {confidence}%")
        print(f"   Attacking IP: {suspicious_ip}")
        
        # Only block IP if not already blocked
        if suspicious_ip not in blocked_ips:
            result = block_ip(suspicious_ip)
            blocked_ips.add(suspicious_ip)
            actions_taken.append(f"Blocked IP {suspicious_ip}")
        else:
            actions_taken.append(f"IP {suspicious_ip} already blocked ✋")
        
        # Handle each threat type specifically
        if "sql_injection" in threat_type or threat_type == "both":
            if 80 not in blocked_ports:
                isolate_port(80)
                blocked_ports.add(80)
                actions_taken.append("Port 80 isolated")
            else:
                actions_taken.append("Port 80 already isolated ✋")
        
        if "brute_force" in threat_type or threat_type == "both":
            if 22 not in blocked_ports:
                isolate_port(22)
                blocked_ports.add(22)
                actions_taken.append("Port 22 (SSH) isolated")
            else:
                actions_taken.append("Port 22 already isolated ✋")
        
        return f"🛡️ Actions: {' | '.join(actions_taken)}"
    
    elif confidence >= 50:
        return f"👀 Suspicious activity (confidence {confidence}%). Monitoring..."
    
    else:
        return "✅ Activity looks normal."