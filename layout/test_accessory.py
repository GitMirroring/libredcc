from Accessory import AccessoryManager, Lever

def test_accessorymanager():

    am = AccessoryManager()
    print am
    lever = am.provideLever("A lever", invert=True)
    print lever

    lever.state = Lever.State.RELEASED
    assert lever.state == Lever.State.RELEASED

    lever.state = Lever.State.PULLED
    assert lever.state == Lever.State.PULLED

    

    
