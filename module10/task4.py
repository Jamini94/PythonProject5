import random

class Car:
    def __init__(self, name, max_speed):
        self.name = name
        self.max_speed = max_speed
        self.speed = 0
        self.distance = 0

    def accelerate(self, change):
        self.speed = max(0, min(self.max_speed, self.speed + change))

    def drive(self, hours):
        self.distance += self.speed * hours

class Race:
    def __init__(self, name, distance, cars):
        self.name = name
        self.distance = distance
        self.cars = cars

    def hour_passes(self):
        for car in self.cars:
            car.accelerate(random.randint(-10, 15))
            car.drive(1)

    def print_status(self):
        print(f"\n{'Car':<8}{'Speed':<8}{'Distance':<10}")
        for car in self.cars:
            print(f"{car.name:<8}{car.speed:<8}{car.distance:<10.1f}")

    def race_finished(self):
        return any(car.distance >= self.distance for car in self.cars)


def main():
    cars = [Car(f"C{i+1}", random.randint(100, 200)) for i in range(10)]
    race = Race("Grand Demolition Derby", 8000, cars)
    hours = 0

    while not race.race_finished():
        race.hour_passes()
        hours += 1
        if hours % 10 == 0:
            race.print_status()

    print("\n🏁 Race finished!")
    race.print_status()

if __name__ == "__main__":
    main()
