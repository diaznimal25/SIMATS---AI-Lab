from collections import deque

# Locations: 0 = A, 1 = B, 2 = C  (banana hangs at location C)
# State: (monkey_position, box_position, on_box, has_banana)
initial_state = (0, 1, False, False)
goal_location = 2


def get_actions(state):
    monkey, box, on_box, has_banana = state
    actions = []
    if has_banana:
        return actions

    # Walk left/right (cannot walk onto the box's square)
    if not on_box:
        for d in (-1, 1):
            new_pos = monkey + d
            if 0 <= new_pos <= 2 and new_pos != box:
                actions.append(((new_pos, box, False, False),
                                "Move to location " + str(new_pos)))

    # Push the box one step away from the monkey (monkey follows into box's old square)
    if not on_box and abs(monkey - box) == 1:
        d = 1 if box > monkey else -1
        new_box = box + d
        if 0 <= new_box <= 2:
            actions.append(((box, new_box, False, False),
                            "Push the box to location " + str(new_box)))

    # Climb onto the box (only useful when the box is under the banana)
    if not on_box and abs(monkey - box) == 1 and box == goal_location:
        actions.append(((box, box, True, False), "Climb onto the box"))

    # Grasp the banana
    if on_box and monkey == goal_location and box == goal_location:
        actions.append(((monkey, box, True, True), "Grasp the banana"))

    return actions


def solve_monkey_problem():
    queue = deque([(initial_state, [])])      # BFS -> shortest plan
    visited = {initial_state}
    while queue:
        state, path = queue.popleft()
        if state[3]:
            return path
        for nxt, action in get_actions(state):
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, path + [action]))
    return None


solution = solve_monkey_problem()
print("Monkey and Banana Problem")
print("-------------------------")
print("Initial State: Monkey at A, Box at B")
print("Banana Location: C")
print("\nSequence of Actions:")
if solution:
    for step, action in enumerate(solution, 1):
        print("Step", step, ":", action)
    print("\nGoal Achieved: Monkey obtained the banana!")
    print("Total Actions:", len(solution))
else:
    print("No solution found.")
