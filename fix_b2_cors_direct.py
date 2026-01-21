import requests
import os
from dotenv import load_dotenv
import base64

# Try to load environment variables from the frontend folder
env_path = os.path.join('ai-podcast-clipper-frontend', '.env')
if os.path.exists(env_path):
    load_dotenv(env_path)
    print(f"Loaded environment from {env_path}")
else:
    load_dotenv()
    print("Loaded environment from default .env")

key_id = os.getenv('S3_ACCESS_KEY') # keyID
app_key = os.getenv('S3_SECRET_KEY')    # applicationKey
bucket_name = os.getenv('S3_BUCKET')

if not all([key_id, app_key, bucket_name]):
    print("Error: Missing required environment variables")
    exit(1)

print(f"Attempting to fix CORS for bucket: {bucket_name}")

try:
    # 1. Authorize
    auth_url = 'https://api.backblazeb2.com/b2api/v2/b2_authorize_account'
    auth_header = 'Basic ' + base64.b64encode(f"{key_id}:{app_key}".encode()).decode()
    resp = requests.get(auth_url, headers={'Authorization': auth_header})
    resp.raise_for_status()
    auth_data = resp.json()

    api_url = auth_data['apiUrl']
    auth_token = auth_data['authorizationToken']
    accountId = auth_data['accountId']
    
    # Try to get bucketId from restricted key info
    bucket_id = auth_data.get('allowed', {}).get('bucketId')
    
    if not bucket_id:
        print("Key is not restricted to a bucket. Listing buckets to find ID...")
        # 2. Get Bucket ID
        list_buckets_url = f"{api_url}/b2api/v2/b2_list_buckets"
        resp = requests.post(list_buckets_url, json={'accountId': accountId}, headers={'Authorization': auth_token})
        resp.raise_for_status()
        buckets = resp.json()['buckets']
        
        for b in buckets:
            if b['bucketName'] == bucket_name:
                bucket_id = b['bucketId']
                break
    else:
        print(f"Using bucketId from restricted key: {bucket_id}")

    if not bucket_id:
        print(f"Error: Bucket '{bucket_name}' not found.")
        exit(1)

    # 3. Update Bucket with CORS
    update_bucket_url = f"{api_url}/b2api/v2/b2_update_bucket"
    cors_rules = [
        {
            "corsRuleName": "allow-all",
            "allowedOrigins": ["*"],
            "allowedMethods": ["b2_upload_file", "b2_upload_part", "b2_download_file_by_id", "b2_download_file_by_name"],
            "allowedHeaders": ["*"],
            "exposeHeaders": ["ETag"],
            "maxAgeSeconds": 3600
        }
    ]
    resp = requests.post(update_bucket_url, json={'bucketId': bucket_id, 'corsRules': cors_rules}, headers={'Authorization': auth_token})
    resp.raise_for_status()
    print(f"✅ Successfully fixed CORS for bucket '{bucket_name}' (ID: {bucket_id}) via Direct API!")

except Exception as e:
    print(f"❌ Error: {str(e)}")
    if hasattr(e, 'response') and e.response is not None:
        print(f"Response: {e.response.text}")
