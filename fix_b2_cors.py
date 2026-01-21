import boto3
import os
from dotenv import load_dotenv

# Try to load environment variables from the frontend folder
env_path = os.path.join('ai-podcast-clipper-frontend', '.env')
if os.path.exists(env_path):
    load_dotenv(env_path)
    print(f"Loaded environment from {env_path}")
else:
    load_dotenv()
    print("Loaded environment from default .env")

# Get credentials
endpoint_url = os.getenv('S3_ENDPOINT')
access_key = os.getenv('S3_ACCESS_KEY')
secret_key = os.getenv('S3_SECRET_KEY')
bucket_name = os.getenv('S3_BUCKET')
region = os.getenv('S3_REGION')

if not all([endpoint_url, access_key, secret_key, bucket_name]):
    print("Error: Missing required environment variables (S3_ENDPOINT, S3_ACCESS_KEY, S3_SECRET_KEY, S3_BUCKET)")
    exit(1)

print(f"Connecting to: {endpoint_url}")
print(f"Target Bucket: {bucket_name}")

# Initialize S3 client
s3 = boto3.client(
    's3',
    endpoint_url=endpoint_url,
    aws_access_key_id=access_key,
    aws_secret_access_key=secret_key,
    region_name=region
)

# CORS Configuration
cors_configuration = {
    'CORSRules': [
        {
            'AllowedHeaders': ['*'],
            'AllowedMethods': ['GET', 'PUT', 'POST', 'OPTIONS'],
            'AllowedOrigins': ['*'],
            'ExposeHeaders': ['ETag'],
            'MaxAgeSeconds': 3600
        }
    ]
}

try:
    s3.put_bucket_cors(Bucket=bucket_name, CORSConfiguration=cors_configuration)
    print(f"✅ Successfully updated CORS rules for bucket '{bucket_name}'")
    
    # Verification
    print("Verifying CORS rules...")
    response = s3.get_bucket_cors(Bucket=bucket_name)
    print("Current CORS Configuration:")
    for rule in response.get('CORSRules', []):
        print(f" - Origins: {rule.get('AllowedOrigins')}")
        print(f" - Methods: {rule.get('AllowedMethods')}")
except Exception as e:
    print(f"❌ Error updating CORS rules: {str(e)}")
