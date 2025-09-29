import pytest
from estimate import estimate_crew

def test_estimate_crew_case1():
    assert estimate_crew(550, 3, 2, False) == 4

def test_estimate_crew_case2():
    assert estimate_crew(400, 0, 1, False) == 2

def test_estimate_crew_case3():
    assert estimate_crew(600, 5, 3, True) == 2 + 1 + (5//2) + 1 + 1  
