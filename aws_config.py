import os
import boto3

# Use environment variables, or fallback defaults
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")  # default region
S3_BUCKET = os.getenv("S3_BUCKET_NAME", "my-default-bucket")  # fallback bucket name

# Initialize AWS clients
s3_client = boto3.client("s3", region_name=AWS_REGION)
lambda_client = boto3.client("lambda", region_name=AWS_REGION)
bedrock_client = boto3.client("bedrock-runtime", region_name=AWS_REGION)

# Optional: Print to confirm setup
print(f"AWS_REGION: {AWS_REGION}, S3_BUCKET: {S3_BUCKET}")

