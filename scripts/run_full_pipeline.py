import os

from extract_demo_data import extract_demo_data
from extract_onboarding_updates import extract_onboarding_updates
from generate_prompt import generate_prompt
from generate_agent_spec import generate_agent_spec
from save_outputs import save_outputs

demo_folder = "dataset/demo_calls"
onboarding_folder = "dataset/onboarding_calls"

demo_files = sorted(os.listdir(demo_folder))
onboarding_files = sorted(os.listdir(onboarding_folder))

for i in range(len(demo_files)):

    account_id = f"account_{i+1:03d}"

    # ---------- DEMO PIPELINE ----------
    with open(f"{demo_folder}/{demo_files[i]}") as f:
        transcript = f.read()

    memo = extract_demo_data(transcript)

    prompt = generate_prompt(memo)

    agent_spec = generate_agent_spec(memo, prompt)

    save_outputs(account_id, memo, agent_spec, "v1")

    # ---------- ONBOARDING PIPELINE ----------
    with open(f"{onboarding_folder}/{onboarding_files[i]}") as f:
        onboarding_text = f.read()

    updates = extract_onboarding_updates(onboarding_text)

    memo.update(updates)

    prompt = generate_prompt(memo)

    agent_spec = generate_agent_spec(memo, prompt)
    agent_spec["version"] = "v2"

    save_outputs(account_id, memo, agent_spec, "v2")

print("Full pipeline completed.")