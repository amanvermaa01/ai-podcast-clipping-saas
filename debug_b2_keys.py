import boto3
import os
from dotenv import load_dotenv

env_path = os.path.join('ai-podcast-clipper-frontend', '.env')
load_dotenv(env_path)

k1 = os.getenv('S3_ACCESS_KEY')
k2 = os.getenv('S3_SECRET_KEY')
endpoint = os.getenv('S3_ENDPOINT')
bucket = os.getenv('S3_BUCKET')
region = os.getenv('S3_REGION')

combos = [
    ("Current (.env)", k1, k2),
    ("Swapped", k2, k1)
]

for label, access, secret in combos:
    print(f"\n--- Testing: {label} ---")
    print(f"Access Key: {access[:10]}...")
    print(f"Secret Key: {secret[:10]}...")
    
    s3 = boto3.client(
        's3',
        endpoint_url=endpoint,
        aws_access_key_id=access,
        aws_secret_access_key=secret,
        region_name=region
    )
    
    try:
        s3.list_objects_v2(Bucket=bucket, MaxKeys=1)
        print(f"✅ SUCCESS: {label} works!")
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
