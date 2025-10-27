from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List, Dict, Any
from .tools.finance_tool import get_fundamentals
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class LatestAiDevelopment():
    """LatestAiDevelopment crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def financial_researcher(self) -> Agent:
        # The researcher agent can call the finance helper during execution.
        return Agent(
            config=self.agents_config['financial_researcher'], # type: ignore[index]
            verbose=True
        )

    @agent
    def financial_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['financial_analyst'], # type: ignore[index]
            verbose=True
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'], # type: ignore[index]
        )


    @task
    def reporting_task(self) -> Task:
        return Task(
            config=self.tasks_config['reporting_task'], # type: ignore[index]
            output_file='report.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the LatestAiDevelopment crew configured via env vars"""
        import os
        """Minimal Crew template module.

        This file provides a lightweight skeleton showing where to define agents
        and tasks. Replace the placeholders with your project-specific logic.
        """

        from crewai import Agent, Crew, Process, Task
        from crewai.project import CrewBase, agent, crew, task
        from typing import Dict, Any


        @CrewBase
        class CrewTemplate:
            """A minimal CrewBase-derived class for you to extend.

            Replace or extend the example `agent` and `task` methods below with
            your own roles and tasks. Standard patterns (YAML config, tools)
            are supported by crewAI; these stubs just illustrate the shape.
            """

            @agent
            def example_agent(self) -> Agent:
                """Return an Agent built from `agents_config['example_agent']`.

                Update `src/crew_template/config/agents.yaml` with an `example_agent`
                entry and add tools as required.
                """
                return Agent(config=self.agents_config.get('example_agent', {}), verbose=True)

            @task
            def example_task(self) -> Task:
                """Return a Task object for `tasks_config['example_task']`.

                Edit `src/crew_template/config/tasks.yaml` to define the task's
                prompt and expected outputs.
                """
                return Task(config=self.tasks_config.get('example_task', {}))

            @crew
            def crew(self) -> Crew:
                """Create and return the Crew instance.

                Load `.env` or other configuration here if your project needs it.
                """
                # Example: load env with python-dotenv if you use it
                # from dotenv import load_dotenv
                # load_dotenv('.env')

                return Crew(agents=self.agents, tasks=self.tasks, process=Process.sequential, verbose=True)

            def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
                """Kickoff the crew with `inputs` and return the results.

                This method is intentionally minimal; call `crew().kickoff(inputs=...)`
                or extend to add pre/post processing.
                """
                crew = self.crew()
                return crew.kickoff(inputs=inputs)
