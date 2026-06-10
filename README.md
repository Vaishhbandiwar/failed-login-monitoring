# Failed Login Monitoring Tool

## Overview

This project is a beginner-friendly Security Operations Centre (SOC) monitoring tool developed in Python. It analyzes Linux authentication logs, detects failed login attempts, extracts source IP addresses, and generates alerts when suspicious activity exceeds a defined threshold. 

## What It Does

- Reads an auth.log file
- Counts failed login attempts
- Extracts source IP addresses
- Raises an alert if failed attempts exceed a threshold

## Skills Practiced

- Linux Log Analysis
- Python Scripting
- Threat Detection
- Security Monitoring
- SOC Analyst Fundamentals
- Brute-Force Attack Detection

## Technologies Used

- Python
- Linux
- Git
- GitHub
- VirtualBox

## How to Run

1. Open a Linux terminal
2. Navigate to the project directory
3. Run the script:

```bash
python3 failed_login_monitor.py
```

## Sample Output

```text
Failed login attempts detected: 6

Source IP addresses:
192.168.1.10
192.168.1.15

ALERT: Possible brute-force attack detected!
```
## Demo

![Failed Login Monitor Demo](Screenshot%20.png)

## Future Improvements

- Detect top offending IP addresses
- Export results to CSV
- Send email alerts for suspicious activity
- Visualize failed login attempts with charts
- Integrate with SIEM platforms such as Splunk or ELK

## Author

**Vaishnavi Bandiwar**

MSc Cyber Security Graduate | University of Roehampton, London

GitHub: https://github.com/Vaishhbandiwar

LinkedIn: https://www.linkedin.com/in/vaishnavi-bandiwar/
