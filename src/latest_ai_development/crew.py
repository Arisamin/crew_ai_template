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
        from dotenv import load_dotenv
        import litellm

        # Load Groq configuration that maps to OpenAI format
        load_dotenv('.env.groq')

        # Configure default model settings
        litellm.set_verbose = True
        litellm.default_api_base = os.getenv('OPENAI_API_BASE')
        litellm.api_key = os.getenv('OPENAI_API_KEY')

        return Crew(
            agents=self.agents,      # Automatically created by the @agent decorator
            tasks=self.tasks,        # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True
        )

    def run(self, ticker: str) -> Dict[str, Any]:
        """
        Run the crew to analyze a stock.
        
        Args:
            ticker: Stock ticker symbol to analyze
        
        Returns:
            Dict containing the analysis results
        """
        crew = self.crew()
        return crew.kickoff(inputs={'ticker': ticker})
