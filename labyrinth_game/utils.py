import math

from labyrinth_game.constants import (
    EVENT_PROBABILITY_MODULO,
    EVENT_TRIGGER_VALUE,
    PUZZLE_ALTERNATIVES,
    PUZZLE_REWARDS,
    ROOMS,
    TRAP_DEATH_THRESHOLD,
    TRAP_EMPTY_MODULO,
)


def _default_input(message):
    return input(message)


COMMAND_WIDTH = 16


def describe_current_room(game_state):
    room_name = game_state['current_room']
    room = ROOMS[room_name]
    print(f"\n== {room_name.upper()} ==")
    print(room['description'])
    if room['items']:
        print("Заметные предметы:", ", ".join(room['items']))
    print("Выходы:", ", ".join(room['exits'].keys()))
    if room['puzzle'] is not None:
        print("Кажется, здесь есть загадка (используйте команду solve).")


def show_help(commands):
    print("\nДоступные команды:")
    for cmd, desc in commands.items():
        print(f"  {cmd:<{COMMAND_WIDTH}} - {desc}")


def pseudo_random(seed, modulo):
    x = math.sin(seed * 12.9898) * 43758.5453
    fractional = x - math.floor(x)
    return int(fractional * modulo) % modulo


def trigger_trap(game_state):
    print("Ловушка активирована! Пол стал дрожать...")
    inventory = game_state['player_inventory']
    steps = game_state['steps_taken']
    if inventory:
        idx = pseudo_random(steps, len(inventory))
        lost = inventory.pop(idx)
        print(f"Вы потеряли предмет: {lost}.")
    else:
        value = pseudo_random(steps, TRAP_EMPTY_MODULO)
        if value < TRAP_DEATH_THRESHOLD:
            print("Ловушка наносит смертельный удар. Вы проиграли.")
            game_state['game_over'] = True
        else:
            print("Вам удалось увернуться. Вы уцелели.")


def random_event(game_state):
    steps = game_state['steps_taken']
    if pseudo_random(steps, EVENT_PROBABILITY_MODULO) != EVENT_TRIGGER_VALUE:
        return
    event_type = pseudo_random(steps + 1, 3)
    current = game_state['current_room']
    room_data = ROOMS[current]
    if event_type == 0:
        print("По пути вы нашли на полу монетку.")
        room_data['items'].append('coin')
    elif event_type == 1:
        print("Вы слышите подозрительный шорох...")
        if 'sword' in game_state['player_inventory']:
            print("Меч в руке отпугивает существо. Оно скрывается.")
    elif event_type == 2:
        if current == 'trap_room' and 'torch' not in game_state['player_inventory']:
            print("Вы чувствуете опасность под ногами!")
            trigger_trap(game_state)


def _is_correct_answer(room_name, user_answer):
    if room_name not in PUZZLE_ALTERNATIVES:
        puzzle = ROOMS.get(room_name, {}).get('puzzle')
        if puzzle:
            return user_answer.strip().lower() == puzzle[1].strip().lower()
        return False
    variants = [v.strip().lower() for v in PUZZLE_ALTERNATIVES[room_name]]
    return user_answer.strip().lower() in variants


def solve_puzzle(game_state, get_input_func=None):
    if get_input_func is None:
        get_input_func = _default_input

    room_name = game_state['current_room']
    room = ROOMS[room_name]
    if room['puzzle'] is None:
        print("Загадок здесь нет.")
        return
    question, answer = room['puzzle']
    print(question)
    user_input = get_input_func("Ваш ответ: ").strip()
    if _is_correct_answer(room_name, user_input):
        print("Верно! Загадка решена.")
        room['puzzle'] = None
        reward = PUZZLE_REWARDS.get(room_name)
        if reward:
            game_state['player_inventory'].append(reward)
            print(f"Вы получаете: {reward}.")
    else:
        print("Неверно. Попробуйте снова.")
        if room_name == 'trap_room':
            trigger_trap(game_state)


def attempt_open_treasure(game_state, get_input_func=None):
    if get_input_func is None:
        get_input_func = _default_input

    room_name = game_state['current_room']
    if room_name != 'treasure_room':
        return
    room = ROOMS['treasure_room']
    if 'treasure_chest' not in room['items']:
        return
    if 'treasure_key' in game_state['player_inventory']:
        print("Вы применяете ключ, и замок щёлкает. Сундук открыт!")
        room['items'].remove('treasure_chest')
        print("В сундуке сокровище! Вы победили!")
        game_state['game_over'] = True
        return
    print("Сундук заперт. Ввести код? (да/нет)")
    answer = get_input_func("> ").strip().lower()
    if answer != "да":
        print("Вы отступаете от сундука.")
        return
    code = get_input_func("Код: ").strip()
    if room['puzzle'] is not None:
        allowed = [
            c.strip().lower()
            for c in PUZZLE_ALTERNATIVES.get('treasure_room', [room['puzzle'][1]])
        ]
        if code.strip().lower() in allowed:
            print("Код верный! Сундук открыт.")
            room['items'].remove('treasure_chest')
            room['puzzle'] = None
            print("В сундуке сокровище! Вы победили!")
            game_state['game_over'] = True
            return
    print("Неверный код.")
