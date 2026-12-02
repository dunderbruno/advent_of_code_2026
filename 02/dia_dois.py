sample_waypoints = 'roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv'

with open("E:\\git\\advent_of_code_2026\\02\\input.txt", "r") as file:
    data = file.read()

def calcular_distancia(data):
    waypoints = 'roygbv'
    position = 0
    distance = 0

    for waypoint in data:
        if waypoint not in waypoints:
            raise ValueError(f"Waypoint invalido: {waypoint}")

        for steps in range(1, len(waypoints) + 1):
            if waypoints[(position + steps) % len(waypoints)] == waypoint:
                position += steps
                distance += steps
                break

    return distance

if __name__ == "__main__":
    print(calcular_distancia(data))
    # print(calcular_distancia('roygbv'))
    # print(calcular_distancia('vbgyor'))
    # print(calcular_distancia('vvvvvv'))