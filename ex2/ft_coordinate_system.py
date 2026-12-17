import math


def get_coordinates() -> tuple[float, float, float]:
    input_len = 0
    x_coordinate: float = 0
    y_coordinate: float = 0
    z_coordinate: float = 0
    while input_len != 3:
        input_message = "Enter new coordinates as floats in format 'x,y,z': "
        coordinates_input = input(input_message)
        split_coords = coordinates_input.split(",")
        input_len = coordinates_input.count(",") + 1
        if input_len != 3:
            print("Invalid syntax")
            continue
        try:
            x_coordinate = float(split_coords[0])
        except ValueError as e:
            print(f"Error on parameter x: {e}")
            input_len = 0
            continue
        try:
            y_coordinate = float(split_coords[1])
        except ValueError as e:
            print(f"Error on parameter y: {e}")
            input_len = 0
            continue
        try:
            z_coordinate = float(split_coords[2])
        except ValueError as e:
            print(f"Error on parameter z: {e}")
            input_len = 0
            continue
    return (x_coordinate, y_coordinate, z_coordinate)


def r(f: float) -> float:
    return round(f, 1)


def distance(s1: tuple[float, float, float],
             s2: tuple[float, float, float]) -> float:
    x_distance = (s1[0] - s2[0]) * (s1[0] - s2[0])
    y_distance = (s1[1] - s2[1]) * (s1[1] - s2[1])
    z_distance = (s1[2] - s2[2]) * (s1[2] - s2[2])
    return math.sqrt(x_distance + y_distance + z_distance)


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print("\nGet a first set of coordinates")
    set1 = get_coordinates()
    print(f"Got a first tuple: {set1}")
    print(f"It includes: X={r(set1[0])}, Y={r(set1[1])}, Z={r(set1[2])}")
    sqrt1 = distance(set1, (0, 0, 0))
    print(f"Distance to center: {sqrt1}")
    set2 = get_coordinates()
    print(f"\nGot a second tuple: {set2}")
    print(f"It includes: X={r(set2[0])}, Y={r(set2[1])}, Z={r(set2[2])}")
    sqrt2 = distance(set1, set2)
    print(f"Distance between the 2 sets: {sqrt2}")
