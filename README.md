</>Markdown

Failed Login Monitoring Script

  Overview
This is a beginner SOC Analyst project that analyses Linux authentication logs and detects failed login attempts.
 
  What it does
- Reads an 'auth.log' file
- Counts failed login attempts
- Extracts source IP addresses
- Raises an alert if failed attempts are more than 5

  Skills Practiced
- Linux terminal
- Python scripting
- LOg analysis
- Basic SOC alert logic
- Brute-force attack detection

  Run the Script
```bash
python3 failed_login_monitor.py
