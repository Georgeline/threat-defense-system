from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv
import json

load_dotenv()

llm = ChatAnthropic(model="claude-sonnet-4-6", temperature=0)

def predict_threat(logs: str) -> dict:
    """Reads logs and predicts if an attack is happening"""
    
    messages = [
        SystemMessage(content="""You are an elite cybersecurity threat analyst. 
        Analyze the network logs provided. Look for patterns like:
        - Many failed login attempts (brute force)
        - Unusual SQL-like strings (SQL injection)
        - Port scanning patterns
        
        Respond ONLY with a JSON object like this:
        {
            "threat_detected": true or false,
            "threat_type": "brute_force" or "sql_injection" or "none",
            "suspicious_ip": "the IP address or null",
            "confidence": a number from 0 to 100,
            "explanation": "one sentence explaining what you saw"
        }
        """),
        HumanMessage(content=f"Analyze these logs:\n\n{logs}")
    ]
    
    response = llm.invoke(messages)
    
    # Clean and parse the JSON response
    text = response.content.strip()
    # Remove markdown code blocks if present
    text = text.replace("```json", "").replace("```", "").strip()
    result = json.loads(text)
    return result