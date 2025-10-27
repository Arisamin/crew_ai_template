"""Tests for the crew module and agent interactions."""
import unittest
from unittest.mock import patch, MagicMock
import json

from latest_ai_development.crew import LatestAiDevelopment
from crewai import Task, Agent

class TestCrew(unittest.TestCase):
    """Test cases for the crew module."""

    def setUp(self):
        """Set up test fixtures."""
        self.crew = LatestAiDevelopment()

    def test_crew_initialization(self):
        """Test crew initialization and configuration loading."""
        # Test basic crew attributes
        self.assertIsNotNone(self.crew.agents_config)
        self.assertIsNotNone(self.crew.tasks_config)
        
        # Test agent creation
        researcher = self.crew.financial_researcher()
        self.assertIsInstance(researcher, Agent)
        self.assertTrue(hasattr(researcher, 'goal'))

    @patch('latest_ai_development.tools.finance_tool.get_fundamentals')
    def test_research_task_creation(self, mock_get_fundamentals):
        """Test research task creation and configuration."""
        # Mock finance tool response
        mock_get_fundamentals.return_value = {
            'ticker': 'NFLX',
            'shortName': 'Netflix, Inc.',
            'marketCap': 100000000000,
            'sources': ['https://finance.yahoo.com/quote/NFLX']
        }

        # Get research task
        task = self.crew.research_task()
        
        # Verify task attributes
        self.assertIsInstance(task, Task)
        self.assertTrue(hasattr(task, 'description'))
        self.assertIn('structured_output', str(task.description).lower())

    def test_task_dependencies(self):
        """Test proper task sequencing and dependencies."""
        research_task = self.crew.research_task()
        reporting_task = self.crew.reporting_task()
        
        # Verify tasks exist
        self.assertIsNotNone(research_task)
        self.assertIsNotNone(reporting_task)
        
        # Verify they are Task instances
        self.assertIsInstance(research_task, Task)
        self.assertIsInstance(reporting_task, Task)

    @patch('latest_ai_development.tools.finance_tool.get_fundamentals')
    def test_full_workflow(self, mock_get_fundamentals):
        """Test the entire crew workflow."""
        # Mock finance data
        mock_get_fundamentals.return_value = {
            'ticker': 'NFLX',
            'shortName': 'Netflix, Inc.',
            'marketCap': 100000000000,
            'sources': ['https://finance.yahoo.com/quote/NFLX']
        }

        # Run the crew
        result = self.crew.run('NFLX')
        
        # Verify result structure
        self.assertIsInstance(result.raw, str)
        self.assertIn('Executive Summary', result.raw)
        self.assertIn('Financial Summary', result.raw)
        self.assertIn('json', result.raw.lower())

        # Parse and verify JSON output
        json_str = result.raw[result.raw.find('{'):result.raw.rfind('}')+1]
        json_data = json.loads(json_str)
        
        self.assertIn('fair_value', json_data)
        self.assertIn('assumptions', json_data)

if __name__ == '__main__':
    unittest.main()