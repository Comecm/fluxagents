#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from fluxagents.crew import Fluxagents

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew.
    """
    progress_input = input("Project updates and findings: ")
    inputs = {
    'progress': progress_input
    }

    try:
        output = Fluxagents().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")
    print(f"\nToken Usage:\n{output.token_usage}\n")