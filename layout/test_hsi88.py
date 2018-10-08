import time

def test_hsi88() :

    hsi88 = HsiSensorManager("/dev/ttyACM1")

    hsi88.setup(1,1,1)
    sm.provideSensor(0)
    sm.provideSensor(15)
    sm.start()
    time.sleep(1)
    sm.stop()

    
