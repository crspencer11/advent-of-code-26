def robot_distance(program: str) -> int:
    track = "roygbv"
    current = 0
    total_distance = 0

    for char in program.strip():
        target = track.index(char)

        distance = (target - current) % len(track)

        # Same color means travel a full loop, not zero distance
        if distance == 0:
            distance = len(track)

        total_distance += distance
        current = target

    return total_distance


with open("input.txt", "r") as file:
    program = file.read()

print(robot_distance(program))
