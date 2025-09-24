# tests/test_policy_agent.py

import sys
import os

# Add project root to path so relative imports work
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent.policy_agent import AutoPolicyAgent

# Use a dummy model ID for testing
MODEL_ID = os.getenv("BEDROCK_MODEL_ID", "dummy-model-id")
agent = AutoPolicyAgent(model_id=MODEL_ID)

def test_policy_generation():
    """
    Test if AutoPolicyAgent can generate a policy for a sample company profile.
    """
    company_profile = {"name": "TestCorp", "industry": "Tech", "location": "USA"}
    
    # Generate policy (offline/dummy regulations)
    policy = agent.create_policy(company_profile)
    
    # Check basic expectations
    assert isinstance(policy, str), "Policy should be a string"
    assert "tech" in policy.lower() or "company" in policy.lower(), "Policy should mention industry or company"
