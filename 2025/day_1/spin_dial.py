import json
from pathlib import Path


def read_spin_commands(file_path):
    with open(file_path, 'r') as f:
        commands = json.load(f)
    return commands


def calculate_spin(current_position, command):
    direction = command[0]
    amount = int(command[1:])

    if direction == 'R':
        # Move right (towards higher numbers)
        new_position = (current_position + amount) % 100
    elif direction == 'L':
        # Move left (towards lower numbers)
        new_position = (current_position - amount) % 100
    else:
        raise ValueError(f"Invalid direction '{direction}'. Must be 'R' or 'L'.")

    return new_position


def count_zero_crossings(start_pos, amount, direction):
    if amount == 0:
        return 0

    # Don't count the starting position
    if start_pos == 0:
        # If we start at 0, we need to step off it first
        # Then count how many times we come back to 0
        return amount // 100

    # Calculate how many complete rotations (100 positions each)
    complete_rotations = amount // 100
    remaining_positions = amount % 100

    # Each complete rotation crosses 0 exactly once
    crossings = complete_rotations

    # Check if the remaining movement crosses or lands on 0
    if direction == 'R':
        if start_pos + remaining_positions >= 100:
            crossings += 1
    else:
        if remaining_positions >= start_pos:
            crossings += 1

    return crossings


def simulate_dial(commands, starting_position=50):
    current_position = starting_position
    zero_stop_count = 0
    zero_pass_count = 0

    # Count if starting position is 0
    if current_position == 0:
        zero_stop_count += 1
        zero_pass_count += 1

    for i, command in enumerate(commands):
        direction = command[0]
        amount = int(command[1:])

        # Calculate new position
        new_position = calculate_spin(current_position, command)

        # Count how many times we passed through 0 during this spin
        crossings = count_zero_crossings(current_position, amount, direction)
        zero_pass_count += crossings

        # Count if we stopped at 0
        if new_position == 0:
            zero_stop_count += 1

        # Update current position
        current_position = new_position

    return zero_stop_count, zero_pass_count


def main():
    """
    Main function to run the spin dial simulator.
    """
    # Configuration
    input_file = Path(__file__).parent / 'input.json'
    starting_position = 50

    # Read commands
    commands = read_spin_commands(input_file)

    # Simulate the dial
    zero_stop_count, zero_pass_count = simulate_dial(commands, starting_position)

    # Display results
    print()
    print("Results:")
    print("-" * 50)
    print(f"Total spins: {len(commands)}")
    print()
    print(f"Part 1: Times STOPPED at 0: {zero_stop_count}")
    print(f"Part 2: Times PASSED through 0 (including stops): {zero_pass_count}")
    print()

    return zero_stop_count, zero_pass_count


if __name__ == "__main__":
    main()
