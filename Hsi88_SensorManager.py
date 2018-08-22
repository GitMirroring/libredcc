class SensorManager :

    def __init__(self, device) :
        self.sensors = dict()
        
    def provideSensor(address) :

        if address not in self.sensors() :
            sensors[address] = Sensor(address)

        return sensors[address]

    
    
