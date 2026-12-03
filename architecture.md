
# Drone Security Analyst Architecture

```text
       Simulated Drone Data
                |
                v
          CSV Dataset
                |
                v
        Telemetry Processing
                |
                v
        Object Identification
                |
                v
          Alert Generation
                |
                v
          SQLite Database
                |
                v
       Streamlit Dashboard
                |
                v
       Search and Assistant
```

## Description

1. CSV Dataset: Stores simulated drone frame descriptions.
2. Telemetry Processing: Reads time, location, and altitude.
3. Object Identification: Identifies trucks and people using text rules.
4. Alert Generation: Checks predefined security conditions.
5. SQLite Database: Stores detected events.
6. Streamlit Dashboard: Displays events and alerts.
7. Search and Assistant: Helps users find recorded events.
