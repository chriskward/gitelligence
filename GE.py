#!/usr/bin/env python3

import argparse
import db_manager as db
from tabulate import tabulate

# CLI Argument Defintions
parser = argparse.ArgumentParser(prog="GE", description="A Natural Language Git Interface")
parser.add_argument('--display-cost', action="store_true", help="Display useage since last reset")
parser.add_argument('--display-model', action="store_true", help="Display current LLM")
parser.add_argument('--display-key', action="store_true", help="Display current API Key")
parser.add_argument('--set-model', help="Select AWS Model")
parser.add_argument('--set-key', help="Set AWS Bedrock API Key")
parser.add_argument('instruction', help="Natural language instruction")

def main():
    args = parser.parse_args()
    print(args)


if __name__ == "__main__":
    main()

