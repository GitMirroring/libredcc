from test_points import lever

from Signal import Signal

def test_virtual_signal() :

    signal = Signal("Virtual main signal")

    print repr(signal), str(signal)
    assert signal.aspect == Signal.Aspect.UNKNOWN

    signal.aspect = Signal.Aspect.PROCEED
    assert signal.aspect == Signal.Aspect.PROCEED

    assert signal.lock("A route") is True
    assert signal.lock("2nd route") is False
    signal.unlock("A route")
    assert signal.lock("2nd route") is True

    signal.stop()
    assert signal.aspect == Signal.Aspect.STOP

def test__signal(lever) :

    signal = Signal("Two-aspect main signal", lever)

    print repr(signal), str(signal)
    assert signal.aspect == Signal.Aspect.UNKNOWN

    signal.aspect = Signal.Aspect.PROCEED
    assert signal.aspect == Signal.Aspect.PROCEED

    assert signal.lock("A route") is True
    assert signal.lock("2nd route") is False
    signal.unlock("A route")
    assert signal.lock("2nd route") is True

    signal.stop()
    assert signal.aspect == Signal.Aspect.STOP
    
    
    
