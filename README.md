# AWS Cloud Governance: Automated Resource Tagger

## 🚀 Project Overview
This project solves a critical enterprise challenge: **untracked cloud spending and compliance risks due to untagged resources.** I engineered a serverless, event-driven automation solution using **Python (Boto3)** and **AWS Lambda** that instantly intercepts API calls made in the account. When any user launches an EC2 instance, the system automatically detects the event, extracts the creator's IAM identity, and applies standard organizational tags (`Owner` and `AuditStatus`) in real-time.

## 🛠️ Tech Stack & AWS Services
* **Language:** Python 3.x (Boto3 SDK)
* **Compute:** AWS Lambda (Serverless)
* **Event Orchestration:** Amazon EventBridge (CloudWatch Events)
* **Governance & Auditing:** AWS CloudTrail & CloudWatch Logs

## 💡 Key Engineering Problems Solved
* **Infrastructure Optimization:** Diagnosed and resolved standard Lambda 3-second timeout limitations by tuning general configurations to 10 seconds, ensuring flawless script execution.
* **Cost & Compliance Tracking:** Eliminated manual tagging errors, ensuring 100% accountability for newly provisioned infrastructure.
* **Security Best Practices:** Implemented zero-trust execution by assigning minimum-viable-product IAM roles to the Lambda function.

## 🔧 Deployment Architecture
1. **API Trigger:** User triggers a `RunInstances` API call.
2. **Event Capture:** **Amazon EventBridge** catches the CloudTrail log event.
3. **Execution:** EventBridge triggers the **AWS Lambda** function, passing the event metadata.
4. **Tagging:** Lambda parses the payload, extracts the `InstanceId` and `PrincipalId`, and executes a `create_tags` Boto3 API call to secure the asset.
