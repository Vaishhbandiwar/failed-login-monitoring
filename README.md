# Failed Login Monitoring Tool

## Overview

This is a beginner SOC Analyst project that analyses Linux authentication logs and detects failed login attempts.

## What It Does

- Reads an auth.log file
- Counts failed login attempts
- Extracts source IP addresses
- Raises an alert if failed attempts exceed a threshold

## Skills Practiced

- Linux Terminal
- Python Scripting
- Log Analysis
- Basic SOC Alert Logic
- Brute-Force Attack Detection

## Technologies Used

- Python
- Ubuntu Linux
- Git
- GitHub
- VirtualBox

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
