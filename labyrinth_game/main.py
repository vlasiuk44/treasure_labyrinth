import sys

from labyrinth_game.constants import COMMANDS
from labyrinth_game.player_actions import (
    get_input,
    move_player,
    show_inventory,
    take_item,
    use_item,
)
from labyrinth_game.utils import (
    attempt_open_treasure,
    describe_current_room,
    show_help,
    solve_puzzle,
)

DIRECTIONS = ('north', 'south', 'east', 'west')


def _configure_console_encoding():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
        sys.stdin.reconfigure(encoding="utf-8")
    except AttributeError:
        pass


def process_command(game_state, command_line):
    parts = command_line.strip().split(maxsplit=1)
    command = (parts[0].lower() if parts else "").strip()
    argument = (parts[1].strip() if len(parts) > 1 else "").strip()
    current_room = game_state['current_room']

    if command in DIRECTIONS:
        move_player(game_state, command)
        return
    if command == "go" and argument in DIRECTIONS:
        move_player(game_state, argument)
        return
    if command == "go" and argument:
        move_player(game_state, argument)
        return

    match command:
        case "look":
            describe_current_room(game_state)
        case "take":
            if argument:
                take_item(game_state, argument)
            else:
                print("Укажите предмет: take <item>")
        case "use":
            if not argument:
                print("Укажите предмет: use <item>")
                return
            if argument == "treasure_key" and current_room == "treasure_room":
                attempt_open_treasure(game_state, get_input)
            else:
                use_item(game_state, argument)
        case "inventory":
            show_inventory(game_state)
        case "solve":
            if current_room == "treasure_room":
                attempt_open_treasure(game_state, get_input)
            else:
                solve_puzzle(game_state, get_input)
        case "quit" | "exit":
            print("До свидания!")
            game_state['game_over'] = True
        case "help":
            show_help(COMMANDS)
        case "":
            pass
        case _:
            print(f"Неизвестная команда: {command}. Введите help для справки.")


def main():
    _configure_console_encoding()
    game_state = {
        'player_inventory': [],
        'current_room': 'entrance',
        'game_over': False,
        'steps_taken': 0,
    }
    print("Добро пожаловать в Лабиринт сокровищ!")
    describe_current_room(game_state)
    while not game_state['game_over']:
        line = get_input()
        process_command(game_state, line)
        if game_state['game_over']:
            break


if __name__ == "__main__":
    main()
