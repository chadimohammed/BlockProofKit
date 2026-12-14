# test_blockproofkit.py
"""
Tests for BlockProofKit module.
"""

import unittest
from blockproofkit import BlockProofKit

class TestBlockProofKit(unittest.TestCase):
    """Test cases for BlockProofKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockProofKit()
        self.assertIsInstance(instance, BlockProofKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockProofKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
