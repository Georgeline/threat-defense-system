from tools.firewall import block_ip, isolate_port

def respond_to_threat(prediction: dict) -> str:
    """Takes action based on the predictor's findings"""
    
    if not prediction.get("threat_detected"):
        return "✅ No threat detected. Network is safe."
    
    confidence = prediction.get("confidence", 0)
    suspicious_ip = prediction.get("suspicious_ip")
    threat_type = prediction.get("threat_type")
    
    if confidence >= 80 and suspicious_ip:
        print(f"\n⚠️  THREAT CONFIRMED: {threat_type}")
        print(f"   Confidence: {confidence}%")
        print(f"   Attacking IP: {suspicious_ip}")
        
        # Block the attacker
        result = block_ip(suspicious_ip)
        
        # If it's a web attack, also close port 80
        if threat_type == "sql_injection":
            isolate_port(80)
        
        return f"🛡️ Defense activated: {result}"
    
    elif confidence >= 50:
        return f"👀 Suspicious activity noted (confidence {confidence}%). Monitoring..."
    
    else:
        return "✅ Activity looks normal."