import time
import os
import threading
import dashboard
from agents.predictor import predict_threat
from agents.responder import respond_to_threat, blocked_ips

def read_latest_logs():
    log_path = "logs/network.log"
    if not os.path.exists(log_path):
        return "No logs yet."
    with open(log_path, "r") as f:
        lines = f.readlines()
        if not lines:
            return "Log file is empty."
        return "".join(lines[-20:])

def main():
    print("🚀 Threat Defense System is ONLINE")
    print("=" * 50)

    # Start dashboard in background
    t = threading.Thread(target=dashboard.start_dashboard, daemon=True)
    t.start()

    cycle = 1
    already_handled = set()

    while True:
        print(f"\n🔍 Scan #{cycle} — Reading network logs...")
        dashboard.scan_count = cycle

        logs = read_latest_logs()
        prediction = predict_threat(logs)
        suspicious_ip = prediction.get("suspicious_ip")
        threat_type = prediction.get("threat_type", "none")
        explanation = prediction.get("explanation", "")

        threat_key = f"{suspicious_ip}_{threat_type}"

        if suspicious_ip and threat_key in already_handled:
            msg = f"Scan #{cycle} — ✋ Threat from {suspicious_ip} already handled. Monitoring..."
            dashboard.threat_log.append(msg)
            print(f"   ✋ Threat from {suspicious_ip} already handled. Monitoring for new threats...")
        else:
            print(f"   Detective says: {explanation}")
            action = respond_to_threat(prediction)
            print(f"   Guard says: {action}")

            if prediction.get("threat_detected"):
                msg = f"Scan #{cycle} — ⚠️ THREAT CONFIRMED: {threat_type.upper()} from {suspicious_ip} | {action}"
                already_handled.add(threat_key)
            else:
                msg = f"Scan #{cycle} — ✅ {explanation}"

            dashboard.threat_log.append(msg)

        cycle += 1
        time.sleep(2)

if __name__ == "__main__":
    main()