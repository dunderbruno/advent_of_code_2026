from dia_dois import calcular_distancia

with open("E:\\git\\advent_of_code_2026\\02\\input.txt", "r") as file:
    data = file.read()

def rearrange_program(data):
    waypoints = 'roygbv'
    position = 0
    remaining = {waypoint: data.count(waypoint) for waypoint in waypoints}
    rearranged = []

    while sum(remaining.values()) > 0:
        best_waypoint = None
        best_distance = -1

        for waypoint in waypoints:
            if remaining[waypoint] == 0:
                continue

            for steps in range(1, len(waypoints) + 1):
                if waypoints[(position + steps) % len(waypoints)] == waypoint:
                    break

            if steps > best_distance:
                best_distance = steps
                best_waypoint = waypoint

        rearranged.append(best_waypoint)
        remaining[best_waypoint] -= 1
        position += best_distance

    return ''.join(rearranged)

def calcular_maior_distancia(data):
    rearranged_data = rearrange_program(data)
    return calcular_distancia(rearranged_data)

if __name__ == "__main__":
    print(calcular_maior_distancia(data))
