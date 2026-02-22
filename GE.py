#!/usr/bin/env python3

# argparser, update sqlite3 db and main entrypoint
# for langgraph agent

import argparse
import db_manager as db
import gitelligence as gi
from tabulate import tabulate

# CLI Argument Defintions
parser = argparse.ArgumentParser(prog="GE", description="A Natural Language Git Interface")
parser.add_argument('--display-cost', action="store_true", help="Display useage since last reset")
parser.add_argument('--display-model', action="store_true", help="Display current LLM")
parser.add_argument('--set-model', help="Select AWS Model")
parser.add_argument('instruction', nargs="?", help="Natural language Git instructions")

# Main program entrypoint, respond to command line flags
# and if positional 'instruction' argument has been passed
# invoke main program code in gitelligence.py
def main():
    db.initialise()
    args = parser.parse_args()
    flag_passed = False

    if args.display_cost:
        flag_passed = True
        rows, headers = db.report_usage()
        if rows:
            print(tabulate(rows, headers=headers, tablefmt="grid"))
        else:
            print("No recorded usage")
    
    if args.display_model:
        flag_passed = True
        model = db.report_model()
        print(model)

    if args.set_model:
        flag_passed = True
        db.update_model(args.set_model)
        print(f"Model set: {args.set_model}")

    if args.instruction and not flag_passed:
        model, = db.report_model()
        tokens_in, tokens_out = gi.instruction(args.instruction, model)



if __name__ == "__main__":
    main()

