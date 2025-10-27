"""Example custom tool stub.

This module shows how to structure a tool for use by agents. Replace the
implementation with your real tool logic when adapting the template.
"""

from typing import Any


class MyCustomTool:
    """Minimal example tool interface used for documentation/tests.

    The real project should subclass `crewai.tools.BaseTool` and provide
    a proper Pydantic `args_schema`.
    """

    name = "example_custom_tool"
    description = "Replace this tool with a real implementation."

    def run(self, *args: Any, **kwargs: Any) -> Any:
        return {"result": "stub"}
