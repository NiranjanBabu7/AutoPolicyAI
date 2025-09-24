# tests/test_fetch.py

import sys
import os

# Add the project root to sys.path so Python can find the agent package
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent.fetch_regulations import fetch_regulations

def test_fetch_regulations():
    regulations = fetch_regulations("Tech", "USA")
    assert isinstance(regulations, list), "Regulations should be a list"
    assert "title" in regulations[0], "Each regulation should have a title"
    assert "description" in regulations[0], "Each regulation should have a description"

