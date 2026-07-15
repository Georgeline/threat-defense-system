import time
import os
from agents.predictor import predict_threat
from agents.responder import respond_to_threat

def read_latest_logs():
    """Reads the last 20 lines of the network log"""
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
    
    cycle = 1
    while True:
        print(f"\n🔍 Scan #{cycle} — Reading network logs...")
        
        # Step 1: Read logs
        logs = read_latest_logs()
        
        # Step 2: Predictor analyses the logs
        prediction = predict_threat(logs)
        print(f"   Detective says: {prediction['explanation']}")
        
        # Step 3: Responder takes action
        action = respond_to_threat(prediction)
        print(f"   Guard says: {action}")
        
        cycle += 1
        time.sleep(2)

if __name__ == "__main__":
    main()