import pytest

from Points import Points
from Accessory import AccessoryManager

@pytest.fixture
def lever() :

    am = AccessoryManager()
    print repr(am)
    lever = am.provideLever("A Lever")
    return lever

def test_points(lever) :

    points = Points("Turn-Out", lever)
    print str(points), repr(points)
    assert points.state == Points.State.UNKNOWN

    points.state = Points.State.THROWN
    assert points.state is Points.State.THROWN

    assert points.lock("route", Points.State.STRAIGHT) is True
    assert points.lock("other route", Points.State.STRAIGHT) is True
    points.unlock("route")

    assert points.lock("third route", Points.State.THROWN) is False
    points.unlock("other route")
    assert points.lock("third route", Points.State.THROWN) is True

    

    
