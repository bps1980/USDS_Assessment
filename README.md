# eCFR Analysis System

This system loads, analyzes, and presents key insights from the Electronic Code of Federal Regulations (eCFR).

## Features
- Word count per agency
- Checksum for regulation tracking
- Custom metric: Regulatory Density (words per section)
- Clean frontend dashboard
- Live API endpoints

## Instructions
1. Clone repo
2. Run:
   ```bash
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py download_ecfr
   python manage.py runserver

* Do this from the root folder. 

# Visit
[127.0.0.1/dashboard/](http://127.0.0.1:8000/dashboard/) once server is running

# What was done
"I built a full Django-based regulatory analytics tool that processes structured legal data from the eCFR. I implemented a backend snapshot system that tracks changes over time, computed custom metrics like regulatory density, and built both API endpoints and a visual dashboard. The system is modular, easy to extend with new metrics, and ideal for analyzing regulatory trends in government or legal data."