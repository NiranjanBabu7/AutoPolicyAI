# reasoning.py
import boto3
import os
from botocore.exceptions import NoCredentialsError, ClientError

AWS_REGION = os.getenv("AWS_REGION", "us-east-1")

try:
    # Try to initialize Bedrock client
    bedrock_client = boto3.client("bedrock-runtime", region_name=AWS_REGION)
except Exception:
    bedrock_client = None

def generate_policy_document(prompt, model_id="dummy-model"):
    """
    Generate policy text.
    - If AWS credentials are available → use Bedrock.
    - Otherwise → return a dummy local response.
    """
    if bedrock_client:
        try:
            response = bedrock_client.invoke_model(
                modelId=model_id,
                body=prompt,
                contentType="application/json",
                accept="application/json"
            )
            # Decode Bedrock response
            result = response["body"].read().decode("utf-8")
            return result
        except (NoCredentialsError, ClientError):
            pass  # Fallback to dummy
    
    # Dummy fallback (no AWS needed)
    return f"### Auto-Generated Policy Document\n\nPrompt:\n{prompt}\n\nThis is a dummy local policy (no AWS credentials found)."

