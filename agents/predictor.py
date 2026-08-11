from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
import json
import os

load_dotenv()

provider = os.getenv("AI_PROVIDER", "ollama")

if provider == "anthropic":
    from langchain_anthropic import ChatAnthropic
    llm = ChatAnthropic(model="claude-sonnet-4-6", temperature=0)
elif provider == "ollama":
    from langchain_ollama import ChatOllama
    llm = ChatOllama(model="llama3.2:1b", temperature=0)
else:
    from langchain_openai import ChatOpenAI
    llm = ChatOpenAI(model="gpt-4o", temperature=0)

def predict_threat(logs: str) -> dict:
    """Reads logs and predicts if an attack is happening"""
    
    messages = [
        SystemMessage(content="""You are an elite cybersecurity threat analyst. 
        Analyze the network logs provided. Look for patterns like:
        - Many failed login attempts (brute force)
        - Unusual SQL-like strings (SQL injection)
        - Both brute force AND SQL injection happening together
        - Port scanning patterns
        
        IMPORTANT: If you see BOTH brute force AND SQL injection, 
        set threat_type to "both" not just one of them.
        
        Respond ONLY with a JSON object like this:
        {
            "threat_detected": true or false,
            "threat_type": "brute_force" or "sql_injection" or "both" or "none",
            "suspicious_ip": "the IP address or null",
            "confidence": a number from 0 to 100,
            "explanation": "one sentence explaining what you saw"
        }
        """),
        HumanMessage(content=f"Analyze these logs:\n\n{logs}")
    ]
    
    response = llm.invoke(messages)
    text = response.content.strip()
    text = text.replace("```json", "").replace("```", "").strip()
    result = json.loads(text)
    return result