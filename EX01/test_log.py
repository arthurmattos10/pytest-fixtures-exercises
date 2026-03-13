import pytest
import os

@pytest.fixture
def log_file():
    file = open("test_log.txt", "w")

    yield file

    file.close()
    os.remove("test_log.txt")


def test_escrita_log(log_file):
    log_file.write("Teste de log")

    assert not log_file.closed