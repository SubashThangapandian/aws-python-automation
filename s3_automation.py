import boto3
from botocore.exceptions import ClientError

s3 = boto3.client('s3', region_name='us-east-1')

BUCKET_NAME = 'subash-python-automation-bucket'  # unga bucket பேர் இங்க போடுங்க

def upload_file(local_path, s3_key):
    """Upload a file to S3"""
    try:
        s3.upload_file(local_path, BUCKET_NAME, s3_key)
        print(f"Uploaded {local_path} to s3://{BUCKET_NAME}/{s3_key}")
    except ClientError as e:
        print(f"Upload failed: {e}")

def download_file(s3_key, local_path):
    """Download a file from S3"""
    try:
        s3.download_file(BUCKET_NAME, s3_key, local_path)
        print(f"Downloaded s3://{BUCKET_NAME}/{s3_key} to {local_path}")
    except ClientError as e:
        print(f"Download failed: {e}")

def list_objects():
    """List all objects in the bucket"""
    try:
        response = s3.list_objects_v2(Bucket=BUCKET_NAME)
        if 'Contents' not in response:
            print("Bucket is empty.")
            return
        for obj in response['Contents']:
            print(f"{obj['Key']} - {obj['Size']} bytes")
    except ClientError as e:
        print(f"List failed: {e}")

if __name__ == "__main__":
    print("Uploading test file...")
    upload_file('test.txt', 'test.txt')
    
    print("\nListing bucket contents:")
    list_objects()
    
    print("\nDownloading test file as copy...")
    download_file('test.txt', 'test_downloaded.txt')