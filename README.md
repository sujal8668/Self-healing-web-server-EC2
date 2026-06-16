# 🚀 Self-Healing Web Server on AWS

<p align="center">
  <img src="https://img.shields.io/badge/AWS-Cloud-orange?style=for-the-badge&logo=amazonaws" />
  <img src="https://img.shields.io/badge/CloudWatch-Monitoring-blue?style=for-the-badge&logo=amazoncloudwatch" />
  <img src="https://img.shields.io/badge/Lambda-Automation-yellow?style=for-the-badge&logo=awslambda" />
  <img src="https://img.shields.io/badge/SNS-Alerting-red?style=for-the-badge&logo=amazonaws" />
  <img src="https://img.shields.io/badge/SSM-Self--Healing-green?style=for-the-badge&logo=amazonaws" />
</p>

<p align="center">
  <b>A production-inspired AWS monitoring and self-healing solution built using EC2, CloudWatch, SNS, Lambda, and Systems Manager.</b>
</p>

---

# 📖 Introduction

Modern web applications require continuous monitoring and automated recovery mechanisms to ensure high availability and minimize downtime.

This project demonstrates a **Self-Healing Web Server Architecture** hosted on AWS. The solution automatically detects Nginx service failures, generates CloudWatch alarms, sends email notifications, and restores the service using AWS Lambda and Systems Manager (SSM) without requiring manual intervention.

The project simulates a real-world DevOps workflow commonly used in production environments for infrastructure monitoring, incident management, and automated remediation.

---

# 🎯 Project Overview

The objective of this project is to build a monitoring and recovery system capable of:

* Monitoring a web server hosted on AWS EC2
* Collecting logs and infrastructure metrics
* Detecting Nginx failures automatically
* Triggering CloudWatch alarms
* Sending email alerts through SNS
* Automatically restarting failed services
* Reducing downtime through self-healing automation

---

# 🏗️ Architecture Diagram

> Add your architecture image below.

```markdown
![Architecture Diagram](architecture/architecture-diagram.png)
```

### Architecture Flow

```text
Internet
    │
    ▼
EC2 Instance (Ubuntu + Nginx)
    │
    ▼
CloudWatch Agent
    │
    ▼
CloudWatch Logs & Metrics
    │
    ▼
Metric Filter (ERROR)
    │
    ▼
CloudWatch Alarm
    │
    ▼
SNS Topic
   ├── Email Alert
   │
   └── Lambda Function
            │
            ▼
      AWS Systems Manager
            │
            ▼
      Restart Nginx Service
```

---

# ☁️ AWS Services Used

| Service             | Purpose                    |
| ------------------- | -------------------------- |
| Amazon EC2          | Hosts the Nginx web server |
| Ubuntu Server       | Operating system           |
| Nginx               | Web server                 |
| CloudWatch Agent    | Collects logs and metrics  |
| CloudWatch Logs     | Centralized log management |
| CloudWatch Metrics  | Infrastructure monitoring  |
| CloudWatch Alarms   | Failure detection          |
| Amazon SNS          | Email notifications        |
| AWS Lambda          | Automated remediation      |
| AWS Systems Manager | Remote command execution   |

---

# ⚙️ High-Level Setup Steps

### 1. Launch EC2 Instance

* Ubuntu Server
* Security Groups configured
* IAM Role attached

### 2. Install Nginx

```bash
sudo apt update
sudo apt install nginx -y
```

### 3. Install CloudWatch Agent

Configured to collect:

* Memory Metrics
* Disk Metrics
* Nginx Access Logs
* Nginx Error Logs

### 4. Configure CloudWatch

Created:

* Custom Metrics
* Metric Filters
* CloudWatch Alarms

### 5. Configure SNS

Created:

* ServerAlerts Topic
* Email Subscription

### 6. Create Lambda Function

Purpose:

```bash
sudo systemctl restart nginx
```

### 7. Integrate Systems Manager

Lambda invokes SSM Run Command to execute remediation actions on the EC2 instance.

---

# 🔄 Detailed Workflow

## Phase 1 — Application Hosting

Users access the Nginx web server running on Amazon EC2.

```text
User
  ↓
Nginx Server
  ↓
Web Response
```

---

## Phase 2 — Monitoring

CloudWatch Agent continuously collects:

* CPU Utilization
* Memory Usage
* Disk Usage
* Nginx Logs

and forwards them to CloudWatch.

```text
EC2
 ↓
CloudWatch Agent
 ↓
CloudWatch Logs & Metrics
```

---

## Phase 3 — Failure Detection

When Nginx generates:

```text
ERROR nginx stopped
```

CloudWatch Logs receives the event.

---

## Phase 4 — Metric Creation

Metric Filter:

```text
Pattern: ERROR
Namespace: WebServer
Metric: NginxErrors
```

creates a custom metric.

---

## Phase 5 — Alarm Trigger

CloudWatch Alarm monitors:

```text
WebServer → NginxErrors
```

Condition:

```text
NginxErrors >= 1
```

State changes:

```text
OK → ALARM
```

---

## Phase 6 — Notification

SNS receives the alarm event and sends:

* Email Alert
* Lambda Invocation

---

## Phase 7 — Automated Recovery

Lambda executes:

```python
sudo systemctl restart nginx
```

through AWS Systems Manager.

---

## Phase 8 — Service Recovery

Nginx automatically returns to:

```text
active (running)
```

without manual intervention.

---

# 🧪 Testing Procedure

## Verify Nginx Running

```bash
sudo systemctl status nginx
```

Expected:

```text
active (running)
```

---

## Simulate Failure

```bash
sudo systemctl stop nginx
```

Expected:

```text
inactive (dead)
```

---

## Generate Error Log

```bash
echo "ERROR nginx service stopped" | sudo tee -a /var/log/nginx/error.log
```

---

## Verify CloudWatch Logs

Check:

```text
CloudWatch → nginx-error
```

---

## Verify Alarm

Check:

```text
CloudWatch → Alarms
```

Expected:

```text
NginxErrorAlarm
State = ALARM
```

---

## Verify Email Notification

SNS sends:

```text
ALARM: NginxErrorAlarm
```

to subscribed users.

---

## Verify Self-Healing

Check:

```bash
sudo systemctl status nginx
```

Expected:

```text
active (running)
```

---

# 📸 Project Screenshots

## EC2 Instance Running

```markdown
![EC2](screenshots/01-ec2-instance.png)
```

## Nginx Running

```markdown
![Nginx](screenshots/02-nginx-running.png)
```

## CloudWatch Logs

```markdown
![Logs](screenshots/03-cloudwatch-logs.png)
```

## Metric Filter

```markdown
![Metric Filter](screenshots/04-metric-filter.png)
```

## Custom Metric

```markdown
![Custom Metric](screenshots/05-custom-metric.png)
```

## CloudWatch Alarm

```markdown
![Alarm](screenshots/06-cloudwatch-alarm.png)
```

## SNS Email Alert

```markdown
![SNS Email](screenshots/07-sns-email-alert.png)
```

## Lambda Function

```markdown
![Lambda](screenshots/08-lambda-function.png)
```

## Self-Healing Success

```markdown
![Self Healing](screenshots/09-self-healing-success.png)
```

---

# 📂 Repository Structure

```text
Self-healing-web-server-EC2/
│
├── README.md
│
├── lambda/
│   └── lambda_function.py
│
├── cloudwatch-agent/
│   └── amazon-cloudwatch-agent.json
│
├── architecture/
│   └── architecture-diagram.png
│
└── screenshots/
    ├── 01-ec2-instance.png
    ├── 02-nginx-running.png
    ├── 03-cloudwatch-logs.png
    ├── 04-metric-filter.png
    ├── 05-custom-metric.png
    ├── 06-cloudwatch-alarm.png
    ├── 07-sns-email-alert.png
    ├── 08-lambda-function.png
    └── 09-self-healing-success.png
```

---

# 🎓 Key Learnings

* AWS EC2 Administration
* Linux Server Management
* Nginx Configuration
* CloudWatch Monitoring
* CloudWatch Logs & Metrics
* SNS Notifications
* AWS Lambda Automation
* AWS Systems Manager (SSM)
* Incident Response
* Self-Healing Infrastructure

---

# 📈 Results

✅ Successfully monitored Nginx web server using CloudWatch

✅ Implemented centralized log collection

✅ Created custom metrics using Metric Filters

✅ Configured CloudWatch Alarms for failure detection

✅ Implemented SNS email notifications

✅ Automated incident response using Lambda and Systems Manager

✅ Successfully achieved automatic service recovery through self-healing workflows

---

## 👨‍💻 Author

**Sujal**

AWS | Cloud Computing | DevOps Enthusiast
