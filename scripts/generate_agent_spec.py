def generate_agent_spec(data, prompt):

    agent = {
        "agent_name": f"{data.get('company_name', 'Company')} AI Assistant",
        "voice_style": "professional calm",
        "version": "v1",

        "key_variables": {
            "company_name": data.get("company_name"),
            "business_hours": data.get("business_hours"),
            "services_supported": data.get("services_supported"),
            "emergency_definition": data.get("emergency_definition")
        },

        "call_transfer_protocol": {
            "timeout_seconds": 60,
            "retry_attempts": 1
        },

        "fallback_protocol": "If transfer fails, apologize and assure follow-up.",

        "system_prompt": prompt
    }

    return agent