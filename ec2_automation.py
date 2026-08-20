import boto3
import logging
from botocore.exceptions import ClientError

# Configure logging
logging.basicConfig(
    filename='automation.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

ec2 = boto3.client('ec2', region_name='us-east-1')

def get_tagged_instances():
    """Find all instances tagged with AutoStop=true"""
    response = ec2.describe_instances(
        Filters=[
            {'Name': 'tag:AutoStop', 'Values': ['true']}
        ]
    )
    instances = []
    for reservation in response['Reservations']:
        for instance in reservation['Instances']:
            instances.append({
                'id': instance['InstanceId'],
                'state': instance['State']['Name']
            })
    return instances

def stop_instances():
    """Stop all tagged instances that are currently running"""
    try:
        instances = get_tagged_instances()
        for inst in instances:
            if inst['state'] == 'running':
                print(f"Stopping instance {inst['id']}...")
                ec2.stop_instances(InstanceIds=[inst['id']])
                logging.info(f"Stopped instance {inst['id']}")
            else:
                print(f"Instance {inst['id']} is already {inst['state']}, skipping.")
    except ClientError as e:
        logging.error(f"Failed to stop instances: {e}")
        print(f"Error: {e}")

def start_instances():
    """Start all tagged instances that are currently stopped"""
    try:
        instances = get_tagged_instances()
        for inst in instances:
            if inst['state'] == 'stopped':
                print(f"Starting instance {inst['id']}...")
                ec2.start_instances(InstanceIds=[inst['id']])
                logging.info(f"Started instance {inst['id']}")
            else:
                print(f"Instance {inst['id']} is already {inst['state']}, skipping.")
    except ClientError as e:
        logging.error(f"Failed to start instances: {e}")
        print(f"Error: {e}")

def list_instance_status():
    """Print current status of all tagged instances"""
    instances = get_tagged_instances()
    if not instances:
        print("No tagged instances found.")
    for inst in instances:
        print(f"Instance {inst['id']} -> {inst['state']}")

if __name__ == "__main__":
    print("Current status:")
    list_instance_status()

    print("\nStarting instances...")
    start_instances()