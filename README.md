# AWS Automation Using Python & Boto3

Python scripts to automate common AWS operational tasks using the Boto3 SDK.

## Tools Used
- Python
- Boto3 (AWS SDK for Python)
- AWS EC2, S3, IAM

## Scripts

### ec2_automation.py
- Lists EC2 instances tagged with `AutoStop=true`
- Starts/stops tagged instances based on current state
- Logs all actions to `automation.log`

### s3_automation.py
- Uploads files to an S3 bucket
- Downloads files from an S3 bucket
- Lists all objects in the bucket

## How to Run

1. Configure AWS credentials:
```bash
aws configure
```

2. Install dependencies:
```bash
pip install boto3
```

3. Run the scripts:
```bash
python ec2_automation.py
python s3_automation.py
```

## IAM Permissions
Scripts use an IAM user with EC2 and S3 permissions, credentials managed via
the AWS CLI credential chain (never hardcoded in the scripts).