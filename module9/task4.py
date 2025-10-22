import random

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
    cars = []
    for i in range(1, 11):
        max_speed = random.randint(100, 200)
        car = Car(f"ABC-{i}", max_speed)
        cars.append(car)

    race_finished = False
    hours = 0

    while not race_finished:
        hours += 1
        for car in cars:
            change = random.randint(-10, 15)
            car.accelerate(change)
            car.drive(1)
            if car.travelled_distance >= 10000:
                race_finished = True
                break

    print(f"\nRace finished in {hours} hours!\n")
    print(f"{'Car':<10}{'Max Speed':<12}{'Current Speed':<15}{'Distance':<10}")
    print("-" * 50)
    for car in cars:
        print(f"{car.registration_number:<10}{car.max_speed:<12}{car.current_speed:<15}{car.travelled_distance:<10.1f}")


if __name__ == "__main__":
    main()
