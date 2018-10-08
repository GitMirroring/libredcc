from Accessory import AccessoryManager, Lever, DCC_AccessoryManager
from test_commandstation import cs


def test_lever_state() :

    for state in Lever.State :
        assert Lever.State.invert(False, state) is state

    assert Lever.State.invert(True, Lever.State.PULLED) is Lever.State.RELEASED
    assert Lever.State.invert(True, Lever.State.RELEASED) is Lever.State.PULLED
    assert Lever.State.invert(True, Lever.State.UNKNOWN) is Lever.State.UNKNOWN

def test_lever():

    am = AccessoryManager()
    print repr(am)
    lever = am.provideLever("A lever", invert=True)
    print repr(lever)

    lever.state = Lever.State.RELEASED
    assert lever.state == Lever.State.RELEASED

    lever.state = Lever.State.PULLED
    assert lever.state == Lever.State.PULLED

def test_DCC_AccessoryManager(cs) :

    am = DCC_AccessoryManager(cs)
    print am

    lever_min = am.provideLever(0, invert=True)
    print repr(lever_min)
    # 4095 is the maximal number that can be represent in 11 bits:
    lever_max = am.provideLever( (1<<12)-1 , invert=False)
    print repr(lever_max)

    same_lever = am.provideLever("0")
    assert same_lever is lever_min
    none_lever = am.provideLever("What ever")
    assert none_lever is None

    lever_min.state = Lever.State.RELEASED
    assert lever_min.state is Lever.State.RELEASED
    lever_min.state = Lever.State.PULLED
    assert lever_min.state is Lever.State.PULLED

    lever_max.state = Lever.State.RELEASED
    assert lever_max.state is Lever.State.RELEASED
    lever_max.state = Lever.State.PULLED
    assert lever_max.state is Lever.State.PULLED
