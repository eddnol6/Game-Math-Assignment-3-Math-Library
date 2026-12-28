# Put the project root on the path so "import mathlib" works when running
# the tests from anywhere.
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
