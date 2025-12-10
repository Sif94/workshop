import pytest
from workshop10 import addition


@pytest.fixture
def test_addition():
    assert addition(2, 3) == 5
    assert addition(1, 1) == 2  
