import pytest
import time


@pytest.fixture
def timer():
    start = time.time()
    yield
    end = time.time()
    print(f"\nExecution Time: {end - start:.2f}s")