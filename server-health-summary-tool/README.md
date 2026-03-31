# Server Health Summary Tool

## Overview
This is a beginner-friendly Python project designed for system administrators and infrastructure learners.

The tool reads server health data from a JSON file and generates a simple operational summary showing:
- CPU usage
- RAM usage
- Disk usage
- Uptime
- Backup status
- Overall server health

---

## Why I Built This
I built this project to strengthen my Python fundamentals while applying them to practical system administration use cases.

This project reflects how basic infrastructure health checks can be summarized in a structured and human-readable format.

---

## Features
- Reads server health data from JSON input
- Evaluates CPU, RAM, and Disk usage
- Checks backup health
- Assigns overall server health
- Generates a clean text report
- Saves output to a file

---

## Project Structure
server-health-summary-tool/
│
├── server_health.py
├── sample_input.json
├── sample_output.txt
└── README.md

---

## Sample Input
```json
{
  "server_name": "web01",
  "cpu": 42,
  "ram": 68,
  "disk": 81,
  "uptime_days": 12,
  "backup_status": "Success"
}