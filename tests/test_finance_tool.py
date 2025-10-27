"""Tests for the finance tool module."""
import unittest
from unittest.mock import patch, MagicMock
import json
import pandas as pd
from datetime import datetime
from bs4 import BeautifulSoup

from latest_ai_development.tools.finance_tool import get_fundamentals
from latest_ai_development.tools.search_tool import SearchTool

class TestFinanceTool(unittest.TestCase):
    """Test cases for the finance tool."""

    def setUp(self):
        """Set up test fixtures."""
        # Mock yfinance data
        self.mock_ticker_info = {
            'shortName': 'Netflix, Inc.',
            'sector': 'Communication Services',
            'marketCap': 100000000000,
            'trailingEps': 12.96,
            'trailingPE': 63.42,
            'enterpriseToEbitda': 15.93,
            'freeCashflow': 5448000000
        }
        
        # Mock financial statements
        self.mock_financials = pd.DataFrame({
            datetime(2022, 12, 31): {
                'Total Revenue': 34640000000,
                'Net Income': 5120000000
            }
        })
        
        self.mock_quarterly_financials = pd.DataFrame({
            datetime(2023, 6, 30): {
                'Total Revenue': 12350000000,
                'Net Income': 2830000000
            }
        })

    @patch('yfinance.Ticker')
    def test_get_fundamentals_success(self, mock_yf_ticker):
        """Test successful retrieval of fundamentals."""
        # Configure mock
        mock_ticker = MagicMock()
        mock_ticker.info = self.mock_ticker_info
        mock_ticker.financials = self.mock_financials
        mock_ticker.quarterly_financials = self.mock_quarterly_financials
        mock_yf_ticker.return_value = mock_ticker

        # Execute
        result = get_fundamentals('NFLX')

        # Assert basic structure
        self.assertIsInstance(result, dict)
        self.assertEqual(result['ticker'], 'NFLX')
        self.assertEqual(result['shortName'], 'Netflix, Inc.')
        
        # Assert metrics
        self.assertEqual(result['marketCap'], 100000000000)
        self.assertEqual(result['trailingEPS'], 12.96)
        self.assertEqual(result['peRatio'], 63.42)
        self.assertEqual(result['evEbitda'], 15.93)
        
        # Assert financials
        self.assertIn('2022', result['annuals'])
        self.assertEqual(result['annuals']['2022']['revenue'], 34640000000)
        self.assertEqual(result['annuals']['2022']['netIncome'], 5120000000)
        
        # Assert sources are included
        self.assertIsInstance(result['sources'], list)
        self.assertTrue(any('yahoo.com' in src for src in result['sources']))

    def test_get_fundamentals_no_yfinance(self):
        """Test fallback behavior when yfinance is not available."""
        with patch('latest_ai_development.tools.finance_tool.HAS_YFINANCE', False):
            result = get_fundamentals('NFLX')
            
            # Assert fallback structure
            self.assertIsInstance(result, dict)
            self.assertEqual(result['ticker'], 'NFLX')
            self.assertEqual(result['shortName'], 'NFLX Inc.')
            self.assertIsNone(result['marketCap'])
            self.assertIsNone(result['trailingEPS'])
            self.assertEqual(result['annuals'], {})
            self.assertEqual(result['quarterlies'], {})

class TestSearchTool(unittest.TestCase):
    """Test cases for the search tool."""

    def setUp(self):
        """Set up test fixtures."""
        self.search_tool = SearchTool()

    @patch('requests.get')
    @patch('latest_ai_development.tools.search_tool._google_search')
    def test_search_company_data(self, mock_search, mock_requests_get):
        """Test company data search functionality."""
        # Mock Google search with direct URLs
        mock_search.return_value = [
            'https://example.com/nflx-financials',
            'https://youtube.com/watch?v=123',  # Should be filtered out
            'https://finance.example.com/nflx'
        ]
        
        # Create response mocks for each URL
        responses = {}
        for url in ['https://example.com/nflx-financials', 'https://finance.example.com/nflx']:
            mock_response = MagicMock()
            mock_response.status_code = 200
            mock_response.text = f'''
            <html>
                <head><title>NFLX Financial Data</title></head>
                <body>
                    <table>
                        <thead>
                            <tr>
                                <th>Financial Metrics</th>
                                <th>Value</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr><td>Revenue</td><td>$34.64B</td></tr>
                            <tr><td>Net Income</td><td>$5.12B</td></tr>
                            <tr><td>EPS</td><td>$12.96</td></tr>
                        </tbody>
                    </table>
                    <p>Financial Summary and cash flow information:</p>
                    <table>
                        <tr><td>Free Cash Flow</td><td>$5.65B</td></tr>
                        <tr><td>P/E Ratio</td><td>63.42</td></tr>
                    </table>
                </body>
            </html>
            '''
            responses[url] = mock_response

        # Mock webpage response for youtube.com
        youtube_response = MagicMock()
        youtube_response.status_code = 200
        youtube_response.text = '<html><body>YouTube Video</body></html>'
        responses['https://youtube.com/watch?v=123'] = youtube_response
        
        def mock_get_response(url, headers=None, timeout=None):
            return responses.get(url) or mock_response

        mock_requests_get.side_effect = mock_get_response

        # Execute
        result = self.search_tool.search_company_data('NFLX')

        # Assert structure
        self.assertIsInstance(result, dict)
        self.assertIn('results', result)
        self.assertIn('sources', result)
        
        # Assert content filtering
        sources = result['sources']
        self.assertNotIn('youtube.com', str(sources))
        self.assertIn('example.com', str(sources))

    def test_metric_extraction(self):
        """Test financial metric extraction from HTML."""
        html = '''
        <table>
            <tr><td>Revenue</td><td>$34.64B</td></tr>
            <tr><td>EPS</td><td>$12.96</td></tr>
            <tr><td>P/E Ratio</td><td>63.42</td></tr>
        </table>
        '''
        soup = BeautifulSoup(html, 'html.parser')
        metrics = self.search_tool._extract_financial_metrics(soup)
        
        self.assertIsInstance(metrics, dict)
        self.assertGreater(len(metrics), 0)
        
if __name__ == '__main__':
    unittest.main()