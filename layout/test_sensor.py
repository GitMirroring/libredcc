import pytest

from Sensor import Sensor
from SensorManager import SensorManager

@pytest.fixture
def sensor() :
    sm = SensorManager()
    print repr(sm), str(sm)

    sensor_A = sm.provideSensor("A")
    sensor_B = sm.provideSensor("Address")
    sensor_C = sm.provideSensor("A")

    assert sensor_A is sensor_C
    return sensor_B


def test_sensor(sensor) :
    """
    also tests SensorManager
    """

    test_sensor.count = 0

    def inc(v) :
        test_sensor.count+= v
        return v

    #sensor = Sensor("Address")
    sensor.register(lambda v: inc(1) if v == Sensor.State.ACTIVE else 0)
    sensor.register(lambda v: inc(10) if v == Sensor.State.INACTIVE else 0)

    sensor.executeOnActive(lambda: inc(100))
    dummy = lambda : inc("Will raise execprtion if called")
    sensor.executeOnActive(dummy)

    sensor.update(Sensor.State.INACTIVE)
    assert test_sensor.count == 10

    sensor.cancelOnActive(dummy)
    sensor.update(Sensor.State.ACTIVE)
    assert test_sensor.count ==  111

    assert not sensor.oneTimeObservers 

    sensor.update(Sensor.State.ACTIVE)
    assert test_sensor.count == 112
