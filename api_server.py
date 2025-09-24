# api/api_server.py

import sys
import os
from fastapi import FastAPI
from pydantic import BaseModel

# Add project root to sys.path to resolve relative imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent.policy_agent import AutoPolicyAgent
from agent.utils import format_company_profile  # make sure utils.py exists

# FastAPI app
app = FastAPI(title="AutoPolicy AI Agent")

# LLM Model ID from environment
MODEL_ID = os.getenv("BEDROCK_MODEL_ID", "dummy-model-id")
agent = AutoPolicyAgent(model_id=MODEL_ID)

# Pydantic model for POST request
class CompanyProfile(BaseModel):
    name: str
    industry: str
    location: str

@app.get("/")
def read_root():
    return {"message": "AutoPolicy AI Agent is running."}

@app.post("/generate_policy/")
def generate_policy(profile: CompanyProfile):
    """
    Generate a compliance policy for the company profile provided.
    """
    formatted_profile = format_company_profile(
        profile.name, profile.industry, profile.location
    )
    policy_text = agent.create_policy(formatted_profile)
    s3_url = agent.save_policy_to_s3(policy_text, profile.name)
    return {
        "policy_text": policy_text,
        "s3_url": s3_url
    }

