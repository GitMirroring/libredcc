class Dispatcher :

    def __init__(self, train, schedule) :
        """
        TODO: more sophisitcated error recovery.
        """
        self.train = train
        self.schedule = schedule

        self.next = schedule.next()

    def start() :
        if self.next.reserve(train) :
            self.next = Block.State.OCCUPIED
            self.scheduleNext()
        else :
            log.warn("{}: Starting {} cannot be reserved for {}.".format(self.current, train))

    def __scheduleRoute(self) :

        if self.route.set() :
            self.train.addOnceEntering( self.scheduleNext )
            self.route.proceed()
        else :
            layout.registerOnce( self.__scheduleRoute )

    def scheduleNext(self) :

        self.current = self.next
        self.next = self.schedule.next()
        ### TODO: if no next?
        self.route = layout.getRoute(self.current, self.next)

        self.__scheduleRoute()
        

        

        
        
        

    



