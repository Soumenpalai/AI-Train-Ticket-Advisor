class Train:

    def __init__(
        self,
        id,
        name,
        train_number,
        source,
        destination,
        departure,
        arrival,
        duration,
        duration_minutes,
        class_type,
        price,
        seats_available,
        rating
    ):

        self.id = id
        self.name = name
        self.train_number = train_number
        self.source = source
        self.destination = destination
        self.departure = departure
        self.arrival = arrival
        self.duration = duration
        self.duration_minutes = duration_minutes
        self.class_type = class_type
        self.price = price
        self.seats_available = seats_available
        self.rating = rating

    def to_dict(self):

        return {
            "id": self.id,
            "name": self.name,
            "train_number": self.train_number,
            "source": self.source,
            "destination": self.destination,
            "departure": self.departure,
            "arrival": self.arrival,
            "duration": self.duration,
            "duration_minutes": self.duration_minutes,
            "class_type": self.class_type,
            "price": self.price,
            "seats_available": self.seats_available,
            "rating": self.rating
        }