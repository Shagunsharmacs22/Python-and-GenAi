class Machine:
    def start(self):
        print("Machine started.")


class Printer(Machine):
    def start(self):
        print("Printer started printing...")


def main():
    printer = Printer()
    printer.start()


if __name__ == "__main__":
    main()
