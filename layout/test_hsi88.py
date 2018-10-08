import time

from SensorManager import Hsi88SensorManager

def test_hsi88() :

    hsi88 = Hsi88SensorManager("/dev/ttyACM1")

    hsi88.setup(1,1,1)
    hsi88.provideSensor(0)
    hsi88.provideSensor(15)
    hsi88.start()
    time.sleep(1)
    hsi88.stop()

    
