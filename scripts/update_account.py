import json
from extract_onboarding_updates import extract_onboarding_updates
from generate_prompt import generate_prompt
from generate_agent_spec import generate_agent_spec
from save_outputs import save_outputs

# Load existing memo
with open("outputs/accounts/account_001/v1/memo.json") as f:
    memo = json.load(f)

# Read onboarding transcript
with open("dataset/onboarding_calls/onboarding_1.txt") as f:
    transcript = f.read()

updates = extract_onboarding_updates(transcript)

# Apply updates
memo.update(updates)

# Generate new prompt
prompt = generate_prompt(memo)

# Generate v2 agent
agent_spec = generate_agent_spec(memo, prompt)
agent_spec["version"] = "v2"

# Save outputs
save_outputs("account_001", memo, agent_spec, "v2")

print("v2 generated")