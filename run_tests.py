#!/usr/bin/env python
"""
Test runner script for Python-based file size calculator project
Runs all tests using pytest via the py launcher
"""

import subprocess
import sys


def main():
    """Run all tests and display results"""
    try:
        # Run pytest with verbose output
        result = subprocess.run(
            [sys.executable, '-m', 'pytest', 
             '--verbose', 
             '--tb=short',
             '-v'],
            check=False
        )
        
        # Print results
        print(f"\n{'='*50}")
        print("TEST RESULTS")
        print(f"{'='*50}")
        
        if result.returncode == 0:
            print("\n✓ All tests passed successfully!")
        else:
            print("\n✗ Some tests failed. Please review the output above.")
        
        return result.returncode
        
    except Exception as e:
        print(f"Error running tests: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
