#!/usr/bin/env python
"""Simple runner for the `crew_template` package.

This file contains small helper entrypoints that demonstrate how to call
the Crew class. Replace or extend these functions with your project
inputs and logic.
"""
import sys
from typing import Any, Dict

from crew_template.crew import CrewTemplate


def run() -> None:
    """Run the crew with minimal example inputs.

    Customize `inputs` to match the tasks and agents you define in the
    project's YAML configuration.
    """
    inputs: Dict[str, Any] = {"example_input": "value"}

    try:
        CrewTemplate().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train() -> None:
    """Placeholder train entrypoint."""
    print("No training configured for template. Implement `train` if needed.")


def replay() -> None:
    """Placeholder replay entrypoint."""
    print("No replay configured for template. Implement `replay` if needed.")


def test() -> None:
    """Placeholder test entrypoint."""
    print("No test harness configured for template. Add tests under tests/ as needed.")
