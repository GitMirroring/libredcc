from Resources import Points, Signal

class AccessoryManager :

    #def __init__(self, device) :
    #    self.accessories = dict()

    def providePoints(self, name, address) :
        return Points(name, address)

    def provideSignal(self, name, address) :
        return Signal(name, address)
        

        

