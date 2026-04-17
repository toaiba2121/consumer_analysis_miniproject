import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

import pytest
from analysis import Consumer, avg_spending_by_group, most_popular_category

@pytest.fixture
def sample_consumers():
    return [
        Consumer(25, "M", 30000, 500, "Electronics"),
        Consumer(35, "F", 40000, 700, "Clothing"),
        Consumer(60, "M", 80000, 1500, "Home")
    ]

def test_avg_spending_by_group(sample_consumers):
    result = avg_spending_by_group(sample_consumers)
    assert result["Young"] == 500
    assert result["Middle"] == 700
    assert result["Senior"] == 1500

def test_most_popular_category(sample_consumers):
    result = most_popular_category(sample_consumers)
    # بما أن كل فئة مرة واحدة، أي منها مقبول
    assert result in ["Electronics", "Clothing", "Home"]