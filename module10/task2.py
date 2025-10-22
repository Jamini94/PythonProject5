class Elevator:
    def __init__(self, bottom, top):
        self.bottom = bottom
        self.top = top
        self.floor = bottom

    def go_to_floor(self, target):
        print(f"\nElevator moving to floor {target}...")
        while self.floor < target:
            self.floor += 1
            print(f"Floor {self.floor}")
        while self.floor > target:
            self.floor -= 1
            print(f"Floor {self.floor}")
        print(f"Arrived at floor {self.floor}")

class Building:
    def __init__(self, bottom, top, num_elevators):
        self.elevators = [Elevator(bottom, top) for _ in range(num_elevators)]

    def run_elevator(self, num, target):
        print(f"\nRunning elevator {num + 1}")
        self.elevators[num].go_to_floor(target)

def main():
    b = Building(1, 10, 2)
    b.run_elevator(0, 5)
    b.run_elevator(1, 8)
    b.run_elevator(0, 1)

if __name__ == "__main__":
    main()

