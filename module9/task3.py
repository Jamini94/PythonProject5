class Car:
    def __init__(self, registration_number, max_speed):

        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, speed_change):
        self.current_speed += speed_change

        if self.current_speed > self.max_speed:
            self.current_speed = self.max_speed
        elif self.current_speed < 0:
            self.current_speed = 0

    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours

def main():
    my_car = Car("ABC-123", 142)

    my_car.accelerate(60)
    print(f"Current Speed: {my_car.current_speed} km/h")

    my_car.drive(1.5)
    print(f"Travelled Distance: {my_car.travelled_distance} km")

if __name__ == "__main__":
    main()
