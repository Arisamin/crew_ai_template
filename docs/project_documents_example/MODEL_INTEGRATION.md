# AI Model Integration Guide

## Current Model Configuration

### Model Details
- **Provider**: Groq
- **Integration**: Via OpenAI-compatible API
- **Base Model**: LLaMA 3.1 8B Instant
- **Access Method**: API Key + Base URL

### Environment Configuration
```bash
# .env.groq file
OPENAI_API_KEY=your_groq_key_here
OPENAI_API_BASE=https://api.groq.com/openai/v1
```

### Package Dependencies
```toml
# pyproject.toml model-specific dependencies
litellm = "^1.0.0"  # For OpenAI-compatible API handling
crewai = "^0.1.0"   # Uses litellm for model interactions
```

## Integration Points

### 1. Model Configuration
**File**: `src/latest_ai_development/crew.py`
```python
def crew(self) -> Crew:
    import os
    from dotenv import load_dotenv
    import litellm

    # Load Groq configuration
    load_dotenv('.env.groq')

    # Configure default model settings
    litellm.set_verbose = True
    litellm.default_api_base = os.getenv('OPENAI_API_BASE')
    litellm.api_key = os.getenv('OPENAI_API_KEY')
```

### 2. Agent Configurations
**File**: `src/latest_ai_development/config/agents.yaml`
```yaml
financial_researcher:
  model: llama-3.1-8b-instant  # Model identifier
  temperature: 0.0             # Model parameters
  max_tokens: 4096

financial_analyst:
  model: llama-3.1-8b-instant
  temperature: 0.0
  max_tokens: 4096
```

### 3. Model-Specific Files
```plaintext
.env.groq                    # Environment configuration
.env.groq.example           # Example configuration template
```

## Model Output Handling

### 1. Response Format
```python
# Expected model response structure
{
    "id": "chatcmpl-...",
    "object": "chat.completion",
    "created": timestamp,
    "model": "llama-3.1-8b-instant",
    "choices": [{
        "index": 0,
        "message": {
            "role": "assistant",
            "content": "..."
        },
        "finish_reason": "stop"
    }]
}
```

### 2. Output Storage
```plaintext
outputs/
├── TICKER_raw.json         # Raw model outputs (planned)
└── report.md              # Processed outputs
```

## Replacing the Model

### 1. Checklist for Model Replacement
- [ ] Update environment variables (`.env.groq`)
- [ ] Update model identifiers in `agents.yaml`
- [ ] Verify API compatibility or update integration layer
- [ ] Update package dependencies if needed
- [ ] Test output format compatibility

### 2. Files to Update
1. **Required Updates**
   - `.env.groq` → New credentials
   - `agents.yaml` → New model identifiers
   - `crew.py` → API configuration

2. **Conditional Updates**
   - `pyproject.toml` if new dependencies needed
   - Integration layer if API differs
   - Output parsers if format changes

### 3. Data to Preserve
- `report.md` format
- JSON schema structures
- Test fixtures and mocks
- Source citation formats

### 4. Clean-up for Model Switch
```bash
# Remove old model artifacts
rm .env.groq
rm -rf outputs/*_raw.json  # Clear raw outputs

# Remove old model cache (if any)
rm -rf .cache/models/*
```

## Model Requirements

### 1. Functional Requirements
- Must support chat completion API
- Must handle context windows ≥ 4096 tokens
- Must support temperature setting
- Must handle structured output

### 2. Output Requirements
- Must generate valid JSON
- Must follow source citation format
- Must handle numeric precision
- Must support markdown formatting

### 3. Performance Requirements
- Response time suitable for financial analysis
- Consistent output formatting
- Reliable numeric calculations
- Stable API availability

## Testing Model Changes

### 1. Validation Script
```bash
# Run NFLX test case with new model
python -m latest_ai_development.main NFLX

# Verify output matches reference
diff report.md reference/NFLX_report.md
```

### 2. Test Cases to Run
1. Basic stock analysis (NFLX)
2. Missing data handling
3. Source citation format
4. JSON output structure
5. Numeric precision

### 3. Integration Tests
```bash
# Run full test suite
python -m pytest tests/
```

## Integration Challenges and Solutions

### 1. JSON Format Control
**Challenge**: Model sometimes produced invalid JSON with:
- Ranges using hyphens (e.g., "5 - 7" instead of {"low": 5, "high": 7})
- Inconsistent number formatting
- Missing commas in arrays

**Solution**:
```yaml
# In tasks.yaml
reporting_task:
  description: >
    ... Include a JSON code block with the following structure:
    {
      "fair_value": {
        "low": number,    # MUST be plain number, not range
        "median": number,
        "high": number
      },
      "assumptions": {
        "fcf_growth_rate": {"low": number, "high": number},  # NOT "5 - 7"
        ...
      }
    }
    Where number values are integers or decimals with NO ranges or text.
```

### 2. Source Citation Consistency
**Challenge**: Model would sometimes:
- Skip source URLs
- Reference non-existent documents
- Mix citation formats

**Solution**:
1. Inject source data structure:
```python
# In crew.py
fundamentals = get_fundamentals(ticker)
inputs = {
    'ticker': ticker,
    'fundamentals': fundamentals,  # Contains verified sources
    'sources': fundamentals['sources']  # Explicit source list
}
```

2. Enforce citation format in prompt:
```yaml
research_task:
  description: >
    Use ONLY the provided sources from fundamentals['sources'].
    For each number, cite source as [Source: URL].
    If data is missing, state "Data not available" - DO NOT ESTIMATE.
```

### 3. Context Window Management
**Challenge**: Large financial reports would exceed context limits, causing:
- Truncated analysis
- Incomplete source citations
- Missing JSON output blocks

**Solution**:
1. Structured chunking in agents.yaml:
```yaml
financial_researcher:
  max_tokens: 4096
  instructions: >
    1. First process fundamental metrics
    2. Then process annual data
    3. Finally process quarterly data
    Ensure JSON block is in final 1000 tokens
```

2. Explicit output location:
```yaml
tasks:
  reporting_task:
    description: >
      Place structured_output JSON AT THE END of your response,
      after all analysis sections.
```

### 4. Numerical Precision
**Challenge**: Model would sometimes:
- Round inconsistently
- Drop decimal places
- Mix number formats (e.g., 1B vs 1000000000)

**Solution**:
1. Format specification in prompts:
```yaml
tasks:
  research_task:
    description: >
      Format all numbers as:
      - Use full values (34640000000, not 34.64B)
      - Keep original decimal places
      - Do not round unless specified
```

2. Validation in code:
```python
# Planned addition to output processing
def validate_number_format(value: str) -> float:
    """Convert various number formats to consistent float."""
    # Remove currency and convert B/M
    value = value.replace('$', '').replace(',', '')
    if 'B' in value:
        value = float(value.replace('B', '')) * 1e9
    elif 'M' in value:
        value = float(value.replace('M', '')) * 1e6
    return float(value)
```

### 5. Testing Model Responses
**Challenge**: Traditional unit tests wouldn't catch model-specific issues:
- Response format variations
- Inconsistent source citations
- Hidden hallucinations

**Solution**:
1. Reference output validation:
```python
# In test_crew.py
def test_full_workflow(self):
    """Test the entire crew workflow."""
    result = self.crew.run('NFLX')
    
    # Verify result structure
    self.assertIsInstance(result.raw, str)
    self.assertIn('Executive Summary', result.raw)
    
    # Validate JSON structure
    json_str = result.raw[result.raw.find('{'):result.raw.rfind('}')+1]
    json_data = json.loads(json_str)
    
    # Check for required sections
    self.assertIn('fair_value', json_data)
    self.assertIn('assumptions', json_data)
    
    # Verify no hallucinated sources
    all_sources = extract_sources(result.raw)
    valid_sources = self.fundamentals['sources']
    for source in all_sources:
        self.assertIn(source, valid_sources)
```

2. Created source validation helpers:
```python
def extract_sources(text: str) -> List[str]:
    """Extract all source URLs from text."""
    matches = re.finditer(r'\[Source: (http[^\]]+)\]', text)
    return [m.group(1) for m in matches]
```