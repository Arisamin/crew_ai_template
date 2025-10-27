# AI Agent Instructions for LatestAiDevelopment Crew

This document provides essential context for AI agents working with this codebase.

## Project Overview

This is a crewAI-based project (https://crewai.com) that implements a multi-agent system for collaborative task execution. The project focuses on creating AI agent crews that can work together on complex tasks, particularly research and reporting.

## Architecture and Components

### Core Components

1. **Crew Definition** (`src/latest_ai_development/crew.py`):
   - Main class `LatestAiDevelopment` decorated with `@CrewBase`
   - Defines agents and tasks using decorators
   - Agents and tasks are configured via YAML files

2. **Configuration** (`src/latest_ai_development/config/`):
   - `agents.yaml`: Defines agent roles, goals, and backstories
   - `tasks.yaml`: Specifies task descriptions and expected outputs
   - Uses template variables like `{topic}` and `{current_year}`

### Key Patterns

1. **Agent Definition Pattern**:
```python
@agent
def researcher(self) -> Agent:
    return Agent(
        config=self.agents_config['researcher'],
        verbose=True
    )
```

2. **Task Definition Pattern**:
```python
@task
def research_task(self) -> Task:
    return Task(
        config=self.tasks_config['research_task'],
        output_file='report.md'  # Optional output file
    )
```

## Development Workflows

1. **Installation**:
   - Requires Python >=3.10 <3.14
   - Uses UV for dependency management
   - Install with: `crewai install`

2. **Configuration**:
   - Set `OPENAI_API_KEY` in `.env`
   - Customize agents in `config/agents.yaml`
   - Define tasks in `config/tasks.yaml`

3. **Running the Project**:
   - Execute from root: `crewai run`
   - Default output generates `report.md`

## Integration Points

1. **External Dependencies**:
   - OpenAI API integration through environment variables
   - crewAI framework for agent and task management

2. **Custom Tools**:
   - Custom tools can be added to agents (see `tools/custom_tool.py`)
   - Tools should be registered with agents in `crew.py`

## Best Practices

1. **Configuration**:
   - Keep agent and task configurations in YAML files
   - Use template variables for dynamic content
   - Follow the existing pattern for agent backstories and goals

2. **Task Management**:
   - Define clear expected outputs in task configurations
   - Use task dependencies when tasks build on each other
   - Implement task callbacks for complex workflows

3. **Error Handling**:
   - Use the `verbose=True` flag during development
   - Monitor task outputs and agent interactions

## Documentation References

- crewAI Documentation: https://docs.crewai.com
- GitHub Repository: https://github.com/joaomdmoura/crewai