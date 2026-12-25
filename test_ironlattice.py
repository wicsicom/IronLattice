# test_ironlattice.py
"""
Tests for IronLattice module.
"""

import unittest
from ironlattice import IronLattice

class TestIronLattice(unittest.TestCase):
    """Test cases for IronLattice class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = IronLattice()
        self.assertIsInstance(instance, IronLattice)
        
    def test_run_method(self):
        """Test the run method."""
        instance = IronLattice()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
