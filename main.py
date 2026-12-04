"""Orrery — launch the simulator."""
from simulator.app import App


def main():
    App(1280, 800).run()


if __name__ == "__main__":
    main()
