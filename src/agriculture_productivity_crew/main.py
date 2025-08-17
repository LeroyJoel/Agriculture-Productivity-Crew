#!/usr/bin/env python
"""
Main entry point for the African Crop Advisor project
"""

import sys
import warnings
from datetime import datetime

from agriculture_productivity_crew.crew import AgricultureProductivityCrew

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Run the crew.
    """
    inputs = {
        'topic': 'African Crop Advisor',
        'current_year': str(datetime.now().year)
    }
    
    try:
        AgricultureProductivityCrew().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "African Crop Advisor",
        'current_year': str(datetime.now().year)
    }
    try:
        n_iterations = int(sys.argv[1])
        filename = sys.argv[2]
        AgricultureProductivityCrew().crew().train(n_iterations=n_iterations, filename=filename, inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")


def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        task_id = sys.argv[1]
        AgricultureProductivityCrew().crew().replay(task_id=task_id)
    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")


def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "African Crop Advisor",
        "current_year": str(datetime.now().year)
    }
    
    try:
        n_iterations = int(sys.argv[1])
        eval_llm = sys.argv[2]
        AgricultureProductivityCrew().crew().test(n_iterations=n_iterations, eval_llm=eval_llm, inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")
