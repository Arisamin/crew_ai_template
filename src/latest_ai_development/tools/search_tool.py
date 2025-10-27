"""
Tool for performing Google searches and extracting structured data from financial websites.
"""

import json
import os
from typing import Dict, List, Optional, Union
import re

# Import wrapper for easier mocking
def _google_search(query: str, **kwargs):
    from googlesearch import search
    return search(query, **kwargs)
import requests
from bs4 import BeautifulSoup
import yfinance as yf
import pandas as pd

class SearchTool:
    """Tool for performing financial research via Google and web scraping."""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

    def search_company_data(self, ticker: str) -> Dict[str, Union[str, List[Dict]]]:
        """
        Search for company financial data across multiple sources.
        
        Args:
            ticker: The stock ticker symbol
        
        Returns:
            Dict containing search results and sources
        """
        search_query = f"{ticker} stock financial statements fundamentals analysis 2025"
        results = []
        sources = []

        try:
            # Perform Google search through our wrapper
            search_results = list(_google_search(search_query, num=5, stop=5))
            print(f"Search results: {search_results}")
            
            for url in search_results:
                print(f"Processing URL: {url}")
                # Skip certain domains that block scraping
                if any(domain in url.lower() for domain in ['youtube.com', 'twitter.com', 'facebook.com']):
                    print(f"Skipping blocked domain: {url}")
                    continue
                    
                try:
                    response = requests.get(url, headers=self.headers, timeout=10)
                    print(f"Response status for {url}: {response.status_code}")
                    if response.status_code == 200:
                        soup = BeautifulSoup(response.text, 'html.parser')
                        
                        # Extract relevant financial data
                        metrics = self._extract_financial_metrics(soup)
                        print(f"Extracted metrics for {url}: {metrics}")
                        
                        financial_data = {
                            'url': url,
                            'title': soup.title.string if soup.title else '',
                            'metrics': metrics,
                        }
                        
                        if financial_data['metrics']:  # Only add if we found some metrics
                            print(f"Adding {url} to results")
                            results.append(financial_data)
                            sources.append(url)
                            
                except Exception as e:
                    print(f"Error processing {url}: {str(e)}")
                    continue

        except Exception as e:
            print(f"Search error: {str(e)}")

        return {
            "results": results,
            "sources": sources
        }

    def _extract_financial_metrics(self, soup: BeautifulSoup) -> Dict[str, Union[float, str]]:
        """
        Extract financial metrics from HTML content.
        Looks for common patterns in financial websites.
        """
        metrics = {}
        
        # Look for tables with financial data
        tables = soup.find_all('table')
        print(f"Found {len(tables)} tables")
        
        for table in tables:
            print(f"Table contents: {table.get_text()}")
            if self._is_financial_table(table):
                print("Found financial table!")
                self._process_financial_table(table, metrics)
                
        # Look for specific financial metrics in text
        text_metrics = self._find_metrics_in_text(soup)
        print(f"Text metrics found: {text_metrics}")
        metrics.update(text_metrics)
        
        print(f"Final metrics: {metrics}")
        return metrics

    def _is_financial_table(self, table) -> bool:
        """Check if a table contains financial data."""
        keywords = ['revenue', 'income', 'earnings', 'eps', 'ebitda', 'margin', 
                   'profit', 'cash flow', 'balance sheet', 'assets', 'liabilities']
        
        text = table.get_text().lower()
        print(f"Checking table text: '{text}'")
        matches = [keyword for keyword in keywords if keyword in text]
        print(f"Found keywords: {matches}")
        return bool(matches)

    def _process_financial_table(self, table, metrics: Dict) -> None:
        """Extract metrics from a financial table."""
        rows = table.find_all('tr')
        print(f"Processing {len(rows)} rows in financial table")
        
        for row in rows:
            cols = row.find_all(['td', 'th'])
            if len(cols) >= 2:  # Need at least a label and a value
                label = cols[0].get_text().strip().lower()
                value = cols[1].get_text().strip()
                print(f"Found row: {label} = {value}")
                
                # Try to convert to float if it's a number
                try:
                    value = float(value.replace('$', '').replace(',', '').replace('B', '000000000').replace('M', '000000').replace('%', ''))
                    print(f"Converted value to float: {value}")
                except ValueError:
                    print(f"Could not convert to float: {value}")
                    pass
                
                if label:  # Only add if we have a valid label
                    print(f"Adding metric: {label} = {value}")
                    metrics[label] = value

    def _find_metrics_in_text(self, soup: BeautifulSoup) -> Dict[str, Union[float, str]]:
        """Look for financial metrics mentioned in text content."""
        metrics = {}
        text = soup.get_text().lower()
        
        def extract_value(match) -> Optional[float]:
            """Extract and normalize numeric values from regex matches."""
            try:
                # Extract the numeric part
                num = re.search(r'\d+\.?\d*', match.group()).group()
                value = float(num)
                
                # Apply multiplier based on units
                if 'billion' in match.group().lower() or 'b' in match.group().lower():
                    value *= 1e9
                elif 'million' in match.group().lower() or 'm' in match.group().lower():
                    value *= 1e6
                    
                return value
            except Exception:
                return None
        
        # Pattern matching for common financial metrics
        patterns = {
            'revenue': r'\$?\d+\.?\d*\s*(?:billion|million|b|m)?\s*(?:in\s+)?revenue',
            'eps': r'eps\s+of\s+\$?\d+\.?\d*',
            'pe_ratio': r'p/e(?:\s+ratio)?\s+of\s+\d+\.?\d*',
            'market_cap': r'market\s+cap(?:italization)?\s+of\s+\$?\d+\.?\d*\s*(?:billion|million|b|m)?'
        }
        
        # Find all metric matches
        for metric_name, pattern in patterns.items():
            matches = re.finditer(pattern, text)
            for match in matches:
                value = extract_value(match)
                if value is not None:
                    metrics[metric_name] = value
                    
        return metrics