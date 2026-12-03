
# Drone Security Analyst Agent
## Project Report

### 1. Project Overview
This project is a prototype for monitoring security events using simulated drone data.

### 2. Objective
To identify objects, detect suspicious activities, generate alerts, and store security events.

### 3. Technologies Used
- Python
- Streamlit
- Pandas
- SQLite
- CSV
- Git and GitHub

### 4. Implementation
- Created simulated drone frame data.
- Processed telemetry information.
- Identified trucks and people using text-based rules.
- Generated predefined security alerts.
- Stored events in SQLite.
- Created a Streamlit dashboard.
- Added search and Security Assistant features.

### 5. Testing
Automated tests passed for:
- Truck detection
- Person detection
- Midnight alert generation

### 6. Assumptions
- Drone frames are represented by simulated CSV descriptions.
- Telemetry values are sample values.
- Alerts are generated using predefined rules.

### 7. Limitations
- No real drone connection.
- No real video processing.
- No computer vision model or VLM integrated.
- Security Assistant uses simple keyword-based filtering, not an LLM agent.

### 8. Future Improvements
- Integrate a Vision-Language Model.
- Add real-time video processing.
- Integrate LangChain.
- Improve contextual event analysis.
- Connect real drone telemetry.

### 9. AI Assistance
AI assistance was used for guidance, code development, debugging, and project documentation.
