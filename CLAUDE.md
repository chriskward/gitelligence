# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Project Does

`gitelligence` is a natural language Git interface. The user types a plain-English instruction; the tool uses AWS Bedrock (via LangChain) to translate it into a plan, then into shell/Git commands, confirms with the user at each step, and executes the commands.

## Setup

```bash
# Python 3.12 (see .python-version)
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# AWS credentials must be configured (both access key + secret)
aws configure
```

## Running

```bash
python GE.py "your natural language git instruction"
python GE.py --display-model
python GE.py --set-model <aws-bedrock-model-id>
python GE.py --display-cost
```

## Architecture

Three files, each with a distinct role:

- **`GE.py`** — CLI entrypoint. Uses `argparse` to handle flags (`--display-cost`, `--display-model`, `--set-model`) and the positional `instruction` argument. Calls into `db_manager` and `gitelligence`.

- **`gitelligence.py`** — Core two-phase LLM pipeline:
  1. Sends user instruction to AWS Bedrock → receives a plain-English step-by-step plan
  2. Sends that plan back to Bedrock → receives raw bash/git commands
  At each phase the user can approve (`Y`), refine (`N` + feedback), or quit (`Q`). Approved commands are joined with `&&` and executed via `subprocess.run(shell=True)`.

- **`db_manager.py`** — SQLite persistence (`data.db`, gitignored). Tracks per-session token usage in a `usage` table and stores the active model name in a single-row `model` table. `initialise()` is called on every run to create tables if missing.

## Known Issues

- The `model` table stores only one model (enforced by `CHECK (id = 1)`); calling `--set-model` overwrites it.
