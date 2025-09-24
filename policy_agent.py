# agent/policy_agent.py
import os
import boto3
from botocore.exceptions import NoCredentialsError

AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
S3_BUCKET = os.getenv("S3_BUCKET_NAME", "my-default-bucket")

s3_client = boto3.client("s3", region_name=AWS_REGION)


class AutoPolicyAgent:
    def __init__(self, model_id="dummy-model"):
        self.model_id = model_id

    def create_policy(self, company_profile):
        """
        Simple placeholder for generating a policy text.
        (Later we can hook it to reasoning.py)
        """
        return (
            f"Policy for {company_profile['name']} "
            f"in {company_profile['industry']} industry, "
            f"located in {company_profile['location']}."
        )

    def save_policy_to_s3(self, policy_text, company_name):
        """
        Save policy to S3 if credentials are available.
        Otherwise, save locally.
        """
        filename = f"{company_name}_policy.txt"
        try:
            s3_client.put_object(
                Bucket=S3_BUCKET,
                Key=filename,
                Body=policy_text.encode("utf-8"),
            )
            return f"s3://{S3_BUCKET}/{filename}"

        except NoCredentialsError:
            os.makedirs("policies", exist_ok=True)
            local_path = os.path.join("policies", filename)
            with open(local_path, "w", encoding="utf-8") as f:
                f.write(policy_text)
            return f"file://{os.path.abspath(local_path)}"






