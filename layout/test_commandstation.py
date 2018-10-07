from CommandStation import CommandStation

import pytest

@pytest.fixture
def cs() :
    return CommandStation()

def test_commandstation(cs) :

    print cs
    cs.power(True)
    cs.send("A dummy packet")
    cs.power(False)
