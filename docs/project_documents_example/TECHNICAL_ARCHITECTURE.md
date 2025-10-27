# Technical Architecture

## System Architecture

### 1. Data Flow
```
[User Input (Ticker)] → [Financial Researcher Agent] → [Structured Data] → [Financial Analyst Agent] → [Final Report]
```

### 2. Component Interactions

#### A. Data Collection Layer
- **Finance Tool (`finance_tool.py`)**
  - Function: `get_fundamentals(ticker)`
  - Returns: Dict containing:
    - Company metrics
    - Annual/quarterly financials
    - Source URLs
  - Error handling for missing data
  - No data hallucination policy

- **Search Tool (`search_tool.py`)**
  - Function: `search_company_data(ticker)`
  - Web scraping with BeautifulSoup
  - Metric extraction from financial tables
  - Source URL tracking
  - Domain filtering (excludes social/video sites)

#### B. Agent Layer
1. **Financial Researcher**
   - Input: Company ticker
   - Tools: Finance tool, Search tool
   - Output: Structured JSON with metrics and sources

2. **Financial Analyst**
   - Input: Researcher's structured output
   - Analysis: DCF model + Comparables
   - Output: Fair value range with assumptions

#### C. Task Layer
1. **Research Task**
   ```yaml
   Description: Gather fundamentals with source tracking
   Output: Structured metrics + sources
   Agent: Financial Researcher
   ```

2. **Reporting Task**
   ```yaml
   Description: Generate valuation analysis
   Output: Full report + structured JSON
   Agent: Financial Analyst
   ```

### 3. Data Structures

#### Fundamental Data (from finance_tool.get_fundamentals)
```json
{
  "ticker": "string",
  "shortName": "string",
  "marketCap": "number",
  "trailingEPS": "number",
  "peRatio": "number",
  "evEbitda": "number",
  "annuals": {
    "2022": {
      "revenue": "number",
      "netIncome": "number"
    }
  },
  "quarterlies": {
    "2023Q2": {
      "revenue": "number",
      "netIncome": "number"
    }
  },
  "sources": ["https://finance.yahoo.com/quote/TICKER"]
}
```

#### Research Task Output (LLM Generated)
```json
{
  "metrics": {
    "revenue": [
      {"period": "FY2022", "value": 33340000000, "source": "Netflix, Inc. - Annual Filings (Form 10-K) [2023]"},
      {"period": "FY2021", "value": 29700000000, "source": "Netflix, Inc. - Annual Filings (Form 10-K) [2022]"}
    ],
    "net_income": [
      {"period": "FY2022", "value": 11770000000, "source": "Netflix, Inc. - Annual Filings (Form 10-K) [2023]"},
      {"period": "FY2021", "value": 5150000000, "source": "Netflix, Inc. - Annual Filings (Form 10-K) [2022]"}
    ]
  },
  "filings": {
    "q2_2023": {"date": "17 July 2023", "source": "Netflix, Inc. - Q2 2023 Earnings Release [2023]"},
    "fy2022": {"date": "28 February 2023", "source": "Netflix, Inc. - FY2022 Annual Report [2023]"}
  },
  "sources": [
    {"url": "https://www.sec.gov/Archives/edgar/data/1000338/000100033823000004/nfx-ex20230229x10k.htm", "name": "Netflix, Inc. - Annual Filings (Form 10-K) [2023]"}
  ]
}
```

#### Fair Value Output
```json
{
  "fair_value": {
    "low": "number",
    "median": "number",
    "high": "number"
  },
  "assumptions": {
    "fcf_growth_rate": {
      "low": "number",
      "high": "number"
    }
  }
}
```

## Code-Test Map

### Implementation and Test File Pairs
```
Implementation File           Test File                  Purpose
-------------------         -----------                 ---------
finance_tool.py       <->   test_finance_tool.py       Data fetching & structuring
search_tool.py        <->   test_finance_tool.py       Web search & extraction
crew.py              <->   test_crew.py               Agent orchestration
main.py              <->   (validated via NFLX run)   Entry point
```

### Key Test Cases to Check First
1. `test_get_fundamentals_success`: Shows correct data structure
2. `test_search_company_data`: Shows source citation format
3. `test_full_workflow`: Shows complete system integration

## Testing Architecture

### 1. Mock Framework
- Uses Python's unittest.mock
- Mocks for web requests and searches
- Structured test data in fixtures

### 2. Test Coverage
- Unit tests for tools
- Integration tests for crew workflow
- Validation of output formats

### 3. Test Cases
```python
# Example test structure
@patch('requests.get')
@patch('latest_ai_development.tools.search_tool._google_search')
def test_search_company_data(self, mock_search, mock_requests_get):
    # Test setup
    mock_search.return_value = [...]
    
    # Execute
    result = self.search_tool.search_company_data('TICKER')
    
    # Assert
    self.assertIsInstance(result, dict)
    self.assertIn('sources', result)
```