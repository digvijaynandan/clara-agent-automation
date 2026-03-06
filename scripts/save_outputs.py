import os
import json

def save_outputs(account_id, memo, agent_spec, version):

    base_path = f"outputs/accounts/{account_id}/{version}"
    os.makedirs(base_path, exist_ok=True)

    with open(f"{base_path}/memo.json", "w") as f:
        json.dump(memo, f, indent=4)

    with open(f"{base_path}/agent_spec.json", "w") as f:
        json.dump(agent_spec, f, indent=4)

    print(f"Saved outputs for {account_id} {version}")