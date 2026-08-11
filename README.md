# AI-Driven Autonomous Threat Prediction and Adaptive Defense System

**Author:** Oluwafunke Georgeline Adefoluke  
**Matric:** 2023/52369  
**Institution:** Osun State University, Osogbo  
**Degree:** BSc Cybersecurity  

---

## Requirements

- Python 3.10+
- [Ollama](https://ollama.com) (for free local AI — recommended)
- Docker Desktop (optional, for full network simulation)

---

## About the Project

The **AI-Driven Autonomous Threat Prediction and Adaptive Defense System** is a cybersecurity system designed to monitor network activity, identify potentially malicious behaviour, predict emerging threats, and automatically initiate appropriate defensive actions.

The system combines artificial intelligence, network monitoring, threat prediction, and automated response mechanisms to provide a proactive approach to cybersecurity.

---


## Project Structure

```text
threat-defense-system/
│
├── setup.bat
├── setup.sh
├── run.bat
├── run.sh
├── requirements.txt
├── .env.example
├── .env
├── README.md
├── main.py
├── dashboard.py
├── fake_attack.py
├── docker-compose.yml
│
├── agents/
│   ├── __init__.py
│   ├── predictor.py
│   └── responder.py
│
├── tools/
│   ├── __init__.py
│   └── firewall.py
│
└── logs/
    ├── network.log
    └── blocked_ips.txt
```

---

## Installation

### Windows

Open the project folder and double-click:

```text
setup.bat
```

Alternatively, open a terminal in the project folder and run:

```powershell
setup.bat
```

The setup script creates the Python virtual environment and installs the required dependencies.

### macOS / Linux

Open a terminal in the project folder and run:

```bash
chmod +x setup.sh
./setup.sh
```

---

## Configuration

Create a `.env` file based on `.env.example`.

For the default local AI configuration:

```env
AI_PROVIDER=ollama
```

The system can also be configured to use other AI providers if the required API keys are available.

---

## Running the System

### Windows

Run:

```powershell
run.bat
```

### macOS / Linux

Run:

```bash
./run.sh
```

When the system starts successfully, the terminal should display:

```text
🚀 Threat Defense System is ONLINE
```

---

## Running the Attack Simulation

The project includes a simulated attack script for testing the threat detection and response capabilities of the system.

Keep the main system running and open a **second terminal**.

### Windows

Activate the virtual environment:

```powershell
venv\Scripts\activate
```

Then run:

```powershell
python fake_attack.py
```

### macOS / Linux

```bash
source venv/bin/activate
python fake_attack.py
```

The attack simulation generates sample malicious network activity that the system can analyse and respond to.

> **Note:** The attack simulation is intended strictly for testing within the project's controlled environment.

---

## Dashboard

After starting the system, open a web browser and navigate to:

```text
http://localhost:8888
```

The dashboard provides a visual interface for monitoring the system's threat detection and response activities.

---

## AI Provider

The system is configured to use **Ollama** by default, allowing the AI model to run locally without requiring a paid API.

The AI provider can be changed in the `.env` file:

```env
AI_PROVIDER=ollama
```

Other supported providers can be configured if their required API credentials are available.

---

## Security Notice

The `.env` file may contain sensitive API credentials and should **never be uploaded to GitHub or shared publicly**.

The `.env.example` file should be used as the template for configuring the project.

---

## How to Share the Project

### Option 1 — GitHub

Upload the project to GitHub and ensure that sensitive files such as `.env` are excluded using `.gitignore`.

A user can then clone the repository and follow the installation instructions in this README.

### Option 2 — ZIP File

Compress the entire project folder into a `.zip` file and share it with the recipient.

The recipient can extract the folder and run:

```text
setup.bat
```

followed by:

```text
run.bat
```

on Windows.


## Author

**Oluwafunke Georgeline Adefoluke**

Software Engineer | AI & Cybersecurity Developer

GitHub: https://github.com/Georgeline
