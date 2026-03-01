# Serverless-job-alert-system-architecture
Cloud-native DevOps automation project that delivers daily AWS DevOps job alerts via a fully serverless AWS architecture.
#  Serverless AWS DevOps Job Alert System

A fully serverless job alert system built on AWS that automatically fetches AWS DevOps Engineer job postings daily and sends email notifications using Amazon SES.

This project demonstrates real-world cloud engineering skills including AWS Lambda, CloudWatch scheduling, IAM permissions, dependency packaging, and SES email automation.

---

##  Architecture Overview

This solution uses a fully serverless architecture:

1. **Amazon CloudWatch (EventBridge)** – Triggers the Lambda function daily
2. **AWS Lambda** – Fetches AWS DevOps job postings from job boards
3. **Amazon SES (Simple Email Service)** – Sends email notifications
4. **IAM Role** – Grants Lambda permission to send emails via SES

Workflow:

CloudWatch (Scheduled Cron Job)
        ↓
AWS Lambda (Fetch + Process Jobs)
        ↓
Amazon SES (Send Email)
        ↓
User Email Inbox

---

##  AWS Services Used

- AWS Lambda
- Amazon CloudWatch (EventBridge Scheduler)
- Amazon SES
- AWS IAM

---

##  Features

- Fully serverless (no servers to manage)
- Automated daily execution
- Fetches latest AWS DevOps Engineer jobs
- Sends formatted email alerts
- Lightweight and cost-efficient
- Easily extendable (Slack, DynamoDB, SNS, etc.)

---

## 🛠 Tech Stack

- Python 3.9+
- boto3
- requests
- BeautifulSoup4

---



