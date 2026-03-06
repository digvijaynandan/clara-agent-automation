from extract_demo_data import extract_demo_data
from generate_prompt import generate_prompt
from generate_agent_spec import generate_agent_spec
from save_outputs import save_outputs

with open("dataset/demo_1.txt") as f:
    transcript = f.read()

# Step 1: Extract data
data = extract_demo_data(transcript)

# Step 2: Generate prompt
prompt = generate_prompt(data)

# Step 3: Generate agent spec
agent_spec = generate_agent_spec(data, prompt)

# Step 4: Save outputs
account_id = "account_001"
save_outputs(account_id, data, agent_spec, "v1")

print("Pipeline complete.")