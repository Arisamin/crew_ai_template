# Development Guide

## Setup and Installation

1. **Environment Setup**
```bash
# Create virtual environment
python -m venv .venv

# Activate environment
# Windows
.\.venv\Scripts\activate.ps1
# Unix
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

2. **Environment Variables**
```bash
# Required environment variables
OPENAI_API_KEY=your_key_here
OPENAI_API_BASE=your_base_url  # For Groq integration
```

## Running the Project

1. **Basic Usage**
```bash
# Run analysis for a stock
python -m latest_ai_development.main TICKER

# Example
python -m latest_ai_development.main NFLX
```

2. **Output Files**
- Main report: `report.md`
  - Contains structured financial analysis
  - Includes financial metrics tables
  - Shows DCF and comparables analysis
  - Has machine-readable JSON output block

- Raw output (Coming Soon): `outputs/TICKER_raw.json`
  - Stores complete LLM responses
  - Preserves all numeric tables
  - Contains full source citations
  - Enables output auditability

3. **Output Format Requirements**
- All numeric values must have source citations
- No hallucinated/estimated numbers allowed
- JSON must follow strict schema (see TECHNICAL_ARCHITECTURE.md)
- Fair value ranges must include low/median/high values
- All assumptions must be explicitly documented

## Reference Implementation

### Validated Test Case (NFLX)
The NFLX analysis has been validated and serves as a reference implementation:
```json
{
  "fair_value": {
    "low": 190,
    "median": 272,
    "high": 360
  },
  "assumptions": {
    "fcf_growth_rate": {"low": 3, "high": 7},
    "long_term_fcf_growth": 5
  }
}
```
- Full output in `report.md`
- Demonstrates proper source citations
- Shows correct numeric table formatting
- Examples of valid assumptions documentation

## Development Workflow

### 1. Making Changes

#### Adding New Metrics
1. Update `finance_tool.py`:
```python
def get_fundamentals(ticker: str) -> Dict:
    # Add new metric
    metrics['new_metric'] = calculate_new_metric()
    
    # Include source
    sources.append('https://source.com')
```

2. Update tests:
```python
def test_new_metric(self):
    result = get_fundamentals('TICKER')
    self.assertIn('new_metric', result)
```

### 2. Running Tests
```bash
# Run all tests
python -m pytest

# Run specific test file
python -m pytest tests/test_finance_tool.py

# Run with coverage
python -m pytest --cov=src
```

### 3. Code Quality Checks
- Follow PEP 8 style guide
- Add docstrings to all functions
- Include type hints
- Update tests for new features

## Key Guidelines

### 1. Data Quality
- Always include source URLs
- Never hallucinate/estimate missing data
- Validate numeric values

### 2. Error Handling
- Graceful fallbacks for missing data
- Clear error messages
- Structured error responses

### 3. Testing
- Mock external services
- Test edge cases
- Validate output formats

### 4. Documentation
- Update docs for new features
- Include example usage
- Document data structures

## Common Tasks

### Adding a New Agent
1. Update `config/agents.yaml`:
```yaml
new_agent:
  goal: "Agent goal description"
  backstory: "Agent backstory"
```

2. Update `crew.py`:
```python
@agent
def new_agent(self) -> Agent:
    return Agent(
        config=self.agents_config['new_agent'],
        verbose=True
    )
```

### Modifying Output Format
1. Update `config/tasks.yaml`:
```yaml
reporting_task:
  expected_output: >
    Updated output format description
```

2. Update tests to validate new format

### Adding New Data Sources
1. Implement fetcher in `tools/`
2. Add source URL tracking
3. Update unit tests
4. Document in technical architecture