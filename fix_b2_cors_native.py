from b2sdk.v2 import *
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

info = InMemoryAccountInfo()
b2_api = B2Api(info)

# B2 Native API uses keyID and applicationKey
application_key_id = os.getenv('S3_ACCESS_KEY') # keyID (005...)
application_key = os.getenv('S3_SECRET_KEY')    # applicationKey (K005...)
bucket_name = os.getenv('S3_BUCKET')

if not all([application_key_id, application_key, bucket_name]):
    print("Error: Missing required environment variables")
    exit(1)

print(f"Authorizing B2 Native API with KeyID: {application_key_id[:10]}...")
try:
    b2_api.authorize_account("production", application_key_id, application_key)
    bucket = b2_api.get_bucket_by_name(bucket_name)

    # Set CORS using CorsRule objects
    cors_rules = [
        CorsRule(
            cors_rule_name="allow-all-s3",
            allowed_origins=["*"],
            allowed_methods=["s3_put", "s3_post", "s3_get", "s3_head", "s3_delete"],
            allowed_headers=["*"],
            expose_headers=["ETag"],
            max_age_seconds=3600
        )
    ]

    bucket.update(cors_rules=cors_rules)
    print(f"✅ Successfully updated CORS rules for bucket '{bucket_name}' via Native API")
except Exception as e:
    print(f"❌ Error updating CORS rules: {str(e)}")
