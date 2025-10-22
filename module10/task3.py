class Elevator:
    def __init__(self, bottom, top):
        self.bottom = bottom
        self.top = top
        self.floor = bottom

    def go_to_floor(self, target):
        while self.floor < target:
            self.floor += 1
            print(f"Elevator now on floor {self.floor}")
        while self.floor > target:
            self.floor -= 1
            print(f"Elevator now on floor {self.floor}")
        print(f"Elevator arrived at floor {self.floor}")


class Building:
    def __init__(self, bottom, top, num_elevators):
        self.elevators = [Elevator(bottom, top) for _ in range(num_elevators)]
        self.bottom = bottom

    def run_elevator(self, num, target):
        print(f"\nRunning elevator {num + 1}:")
        self.elevators[num].go_to_floor(target)

    def fire_alarm(self):
        print("\n🚨 Fire alarm! All elevators moving to bottom floor...")
        for i, elevator in enumerate(self.elevators, start=1):
            print(f"\nElevator {i} moving to bottom floor:")
            elevator.go_to_floor(self.bottom)

def main():
    b = Building(1, 10, 3)
    b.run_elevator(0, 6)
    b.run_elevator(1, 8)
    b.run_elevator(2, 5)

    b.fire_alarm()

if __name__ == "__main__":
    main()
