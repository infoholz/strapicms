# test_strapicms.py
"""
Tests for strapicms module.
"""

import unittest
from strapicms import strapicms

class Teststrapicms(unittest.TestCase):
    """Test cases for strapicms class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = strapicms()
        self.assertIsInstance(instance, strapicms)
        
    def test_run_method(self):
        """Test the run method."""
        instance = strapicms()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
