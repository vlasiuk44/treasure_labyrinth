from labyrinth_game.constants import ROOMS
from labyrinth_game.utils import describe_current_room, random_event


def get_input(prompt="> "):
    try:
        return input(prompt)
    except (KeyboardInterrupt, EOFError):
        print("\nВыход из игры.")
        return "quit"


def show_inventory(game_state):
    inv = game_state['player_inventory']
    if not inv:
        print("Инвентарь пуст.")
    else:
        print("В инвентаре:", ", ".join(inv))


def move_player(game_state, direction):
    room_name = game_state['current_room']
    room = ROOMS[room_name]
    exits = room.get('exits', {})
    if direction not in exits:
        print("Нельзя пойти в этом направлении.")
        return
    target_room = exits[direction]
    if target_room == 'treasure_room':
        if 'rusty_key' not in game_state['player_inventory']:
            print("Дверь заперта. Нужен ключ, чтобы пройти дальше.")
            return
        print("Вы используете найденный ключ, чтобы открыть путь в комнату сокровищ.")
    game_state['current_room'] = target_room
    game_state['steps_taken'] += 1
    describe_current_room(game_state)
    random_event(game_state)


def take_item(game_state, item_name):
    room_name = game_state['current_room']
    room = ROOMS[room_name]
    items = room.get('items', [])
    if item_name == 'treasure_chest':
        print("Вы не можете поднять сундук, он слишком тяжелый.")
        return
    if item_name not in items:
        print("Такого предмета здесь нет.")
        return
    room['items'].remove(item_name)
    game_state['player_inventory'].append(item_name)
    print(f"Вы подняли: {item_name}.")


def use_item(game_state, item_name):
    inv = game_state['player_inventory']
    if item_name not in inv:
        print("У вас нет такого предмета.")
        return
    if item_name == 'torch':
        print("Факел загорается. Стало светлее.")
    elif item_name == 'sword':
        print("Вы сжимаете рукоять меча. Прибавляется уверенность.")
    elif item_name == 'bronze_box':
        print("Вы открываете бронзовую шкатулку.")
        if 'rusty_key' not in inv:
            game_state['player_inventory'].append('rusty_key')
            print("Внутри лежит ржавый ключ. Вы берёте его.")
        else:
            print("Шкатулка пуста.")
    else:
        print("Вы не знаете, как это использовать.")
