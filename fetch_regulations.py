def fetch_regulations(industry, location):
    """
    Fetch regulations based on industry & location.
    Currently returns dummy data for testing purposes.
    """
    # Dummy regulations
    regulations = [
        {
            "title": "Data Protection Act",
            "description": f"Companies in {industry} operating in {location} must secure all sensitive data."
        },
        {
            "title": "Workplace Safety Guidelines",
            "description": f"{industry} companies in {location} must follow standard safety protocols."
        },
        {
            "title": "Environmental Compliance",
            "description": f"{industry} firms in {location} must comply with environmental regulations."
        }
    ]
    return regulations
