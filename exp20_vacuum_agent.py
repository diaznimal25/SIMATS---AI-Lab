rooms = {'A': 'Dirty', 'B': 'Clean', 'C': 'Dirty', 'D': 'Dirty'}
locations = ['A', 'B', 'C', 'D']
current_position = 0


def simple_reflex_agent(location, status):
    # Condition-action rule: Dirty -> Suck, Clean -> Move
    return 'Suck' if status == 'Dirty' else 'Move'


print("Simple Reflex Agent - Vacuum World")
print("-----------------------------------")
print("Initial Room Conditions:", rooms)

step = 1
while True:
    if all(s == 'Clean' for s in rooms.values()):
        print("\nAll rooms are clean!")
        print("Cleaning task completed.")
        break

    room = locations[current_position]
    status = rooms[room]
    action = simple_reflex_agent(room, status)
    print("\nStep", step, "- Location:", room, "- Status:", status)

    if action == 'Suck':
        rooms[room] = 'Clean'
        print("Action: Cleaning room", room)
    else:
        print("Action: Moving to next room")
        current_position = (current_position + 1) % len(locations)
    step += 1

print("\nFinal Room Conditions:", rooms)
print("Total Actions Performed:", step - 1)
