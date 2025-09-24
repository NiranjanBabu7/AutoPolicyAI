import json
from agent.policy_agent import AutoPolicyAgent
import os

MODEL_ID = os.getenv("BEDROCK_MODEL_ID")
agent = AutoPolicyAgent(model_id=MODEL_ID)

def lambda_handler(event, context):
    body = json.loads(event.get("body", "{}"))
    name = body.get("name")
    industry = body.get("industry")
    location = body.get("location")
    profile = {"name": name, "industry": industry, "location": location}

    policy_text = agent.create_policy(profile)
    s3_url = agent.save_policy_to_s3(policy_text, name)

    return {
        "statusCode": 200,
        "body": json.dumps({"policy_text": policy_text, "s3_url": s3_url})
    }
