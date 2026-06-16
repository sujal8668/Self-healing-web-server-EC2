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

<p align="center">
  <img src="screenshots/architecture.png" width="900">
</p>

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

# 📸 Project Screenshots

## 🚀 Infrastructure Setup

<table>
<tr>
<td align="center">
<img src="screenshots/EC2-instance-running.png" width="500"><br>
<b>EC2 Instance Running</b>
</td>

<td align="center">
<img src="screenshots/ngnix-running.png" width="500"><br>
<b>Nginx Web Server Running</b>
</td>
</tr>
</table>

---

## 📊 Monitoring Setup

<table>
<tr>
<td align="center">
<img src="screenshots/cloudwatch-logs.png" width="500"><br>
<b>CloudWatch Logs</b>
</td>

<td align="center">
<img src="screenshots/Metric .png" width="500"><br>
<b>Metric Filter Configuration</b>
</td>
</tr>
</table>

---

## 🚨 Alarm Configuration

<table>
<tr>
<td align="center">
<img src="screenshots/Alarms.png" width="500"><br>
<b>CloudWatch Alarms</b>
</td>

<td align="center">
<img src="screenshots/Alarm-state.png" width="500"><br>
<b>Alarm State Triggered</b>
</td>
</tr>
</table>

---

## 📧 Notifications

<table>
<tr>
<td align="center">
<img src="screenshots/SNS.png" width="500"><br>
<b>SNS Topic Configuration</b>
</td>

<td align="center">
<img src="screenshots/Mail.png" width="500"><br>
<b>Email Alert Received</b>
</td>
</tr>
</table>

---

## ⚡ Automation & Self-Healing

<table>
<tr>
<td align="center">
<img src="screenshots/Lambda test.png" width="500"><br>
<b>Lambda Function Execution</b>
</td>

<td align="center">
<img src="screenshots/dashboard.png" width="500"><br>
<b>CloudWatch Dashboard</b>
</td>
</tr>
</table>

---

## 🔄 Workflow Diagram

<p align="center">
  <img src="screenshots/flowchart.png" width="1000">
</p>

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
