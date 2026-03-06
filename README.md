# Clara AI Agent Automation

## Project Overview

This project automates the onboarding process for Clara voice agents by converting call transcripts into structured agent configurations.

Businesses often provide information through demo calls and onboarding calls. This system extracts business rules from those transcripts and generates a structured AI agent configuration that can be used to deploy a Clara receptionist.

The system supports versioning so that onboarding updates can modify the existing agent configuration.

Pipeline:

Demo Call → Extract Business Data → Generate Agent Configuration (v1)
Onboarding Call → Extract Updates → Generate Updated Configuration (v2)

---

# Architecture and Data Flow

The system follows this pipeline:

Upload Transcript / Audio / Video
↓
Transcription (Whisper + FFmpeg)
↓
Extract Business Information
↓
Generate Agent Prompt
↓
Generate Agent Specification JSON
↓
Save Versioned Outputs
↓
Process Onboarding Updates
↓
Generate Updated Agent Configuration (v2)

The workflow diagram is included in:

```
workflows/n8n_workflow_diagram.png
```

---

# Project Structure

```
clara-agent-automation
│
├── dataset
│   ├── demo_calls
│   └── onboarding_calls
│
├── scripts
│   extract_demo_data.py
│   extract_onboarding_updates.py
│   generate_prompt.py
│   generate_agent_spec.py
│   save_outputs.py
│   run_full_pipeline.py
│   transcribe_media.py
│
├── outputs
│   accounts/
│
├── workflows
│   n8n_workflow_diagram.png
│   n8n_workflow.json
│
├── app.py
└── README.md
```

---

# How to Run the System Locally

## Install Dependencies

```
pip install streamlit openai-whisper
```

Ensure FFmpeg is installed:

```
ffmpeg -version
```

---

## Run the Web Interface

```
streamlit run app.py
```

This opens a frontend where you can upload:

* transcript (.txt)
* audio call recording (.mp3 / .wav)
* video call recording (.mp4)

The system will:

1. Transcribe audio/video
2. Extract business rules
3. Generate Clara agent configuration

---

## Web Dashboard

The system includes a simple dashboard for uploading transcripts or call recordings.

![Dashboard](docs/C:\Users\Digvijay\Desktop\clara-agent-automation\docs\image.png)

## Run the Full Automation Pipeline

To process all dataset files automatically:

```
python scripts/run_full_pipeline.py
```

This processes all demo and onboarding transcripts.

---

# Dataset Usage

Place dataset files in:

```
dataset/demo_calls/
dataset/onboarding_calls/
```

Example:

```
dataset/demo_calls/demo_1.txt
dataset/onboarding_calls/onboarding_1.txt
```

The pipeline processes each pair of demo + onboarding calls.

---

# Output Storage

Outputs are stored as versioned JSON files.

Example:

```
outputs/accounts/account_001/
```

Structure:

```
account_001
│
├── v1
│   memo.json
│   agent_spec.json
│
└── v2
    memo.json
    agent_spec.json
```

### memo.json

Contains structured business data extracted from transcripts.

### agent_spec.json

Contains the configuration for the Clara AI agent.

---

# Retell Agent Specification

The system generates an agent specification JSON that represents how the agent would be configured for Retell.

Example fields:

* agent name
* system prompt
* business hours
* routing rules
* emergency handling

If programmatic agent creation is unavailable, this JSON can be manually imported into the Retell dashboard.

---

# Prompt Hygiene

Generated agent prompts follow strict rules:

Business Hours Flow:

1. greet caller
2. ask purpose of call
3. collect name and phone number
4. route or transfer call
5. fallback if transfer fails
6. confirm next steps
7. ask if anything else is needed
8. close the call

After Hours Flow:

1. greet caller
2. confirm if issue is emergency
3. if emergency collect name, number, address
4. attempt transfer
5. fallback if transfer fails
6. assure quick follow up
7. ask if anything else is needed
8. close the call

The system avoids collecting unnecessary information.

Unknown fields are flagged under:

```
questions_or_unknowns
```

The system does not hallucinate missing information.

---

# Automation Orchestrator

A sample workflow diagram is included showing how this pipeline can be orchestrated using n8n.

Workflow export:

```
workflows/n8n_workflow.json
```

---

## LLM Usage

This project does not rely on any paid LLM APIs.

Extraction is implemented using rule-based parsing of transcripts and templated prompt generation.

This ensures the system runs at zero cost and satisfies the assignment constraint.

The only model used is Whisper for speech-to-text transcription, which runs locally and is open-source.

# Known Limitations

* extraction currently relies on rule-based parsing
* transcription accuracy depends on audio quality
* integration with Retell API is simulated through agent spec JSON
* advanced entity extraction could improve accuracy

---

# Production Improvements

With production access the system could include:

* direct Retell API integration
* LLM-powered extraction for higher accuracy
* database storage (Supabase)
* automated onboarding call ingestion
* monitoring and logging
* agent configuration UI dashboard

---

# Summary

This system demonstrates a complete onboarding automation pipeline for Clara AI agents.

It converts conversation transcripts into structured agent configurations while supporting updates and version control.
