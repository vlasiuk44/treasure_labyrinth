ROOMS = {
    'entrance': {
        'description': (
            'Вы в темном входе лабиринта. Стены покрыты мхом. '
            'На полу лежит старый факел.'
        ),
        'exits': {'north': 'hall', 'east': 'trap_room', 'west': 'provisions_storage'},
        'items': ['torch'],
        'puzzle': None,
    },
    'hall': {
        'description': (
            'Большой зал с эхом. По центру стоит пьедестал '
            'с запечатанным сундуком.'
        ),
        'exits': {'south': 'entrance', 'west': 'library', 'north': 'treasure_room'},
        'items': [],
        'puzzle': (
            'На пьедестале надпись: "Назовите число, которое идет '
            'после девяти". Введите ответ цифрой или словом.',
            '10',
        ),
    },
    'trap_room': {
        'description': (
            'Комната с хитрой плиточной поломкой. На стене видна надпись: '
            '"Осторожно — ловушка".'
        ),
        'exits': {'west': 'entrance'},
        'items': ['rusty_key'],
        'puzzle': (
            'Система плит активна. Чтобы пройти, назовите слово "шаг" '
            'три раза подряд (введите "шаг шаг шаг")',
            'шаг шаг шаг',
        ),
    },
    'library': {
        'description': (
            'Пыльная библиотека. На полках старые свитки. '
            'Где-то здесь может быть ключ от сокровищницы.'
        ),
        'exits': {'east': 'hall', 'north': 'armory', 'south': 'healing_ward'},
        'items': ['ancient_book'],
        'puzzle': (
            'В одном свитке загадка: "Что растет, когда его съедают?" '
            '(ответ одно слово)',
            'резонанс',
        ),
    },
    'armory': {
        'description': (
            'Старая оружейная комната. На стене висит меч, '
            'рядом — небольшая бронзовая шкатулка.'
        ),
        'exits': {'south': 'library'},
        'items': ['sword', 'bronze_box'],
        'puzzle': None,
    },
    'treasure_room': {
        'description': (
            'Комната, на столе большой сундук. Дверь заперта — '
            'нужен особый ключ.'
        ),
        'exits': {'south': 'hall'},
        'items': ['treasure_chest'],
        'puzzle': (
            'Дверь защищена кодом. Введите код (подсказка: это число '
            'пятикратного шага, 2*5= ? )',
            '10',
        ),
    },
    'provisions_storage': {
        'description': (
            'Склад пищевых припасов. На полках сухари и бочки с водой. '
            'В углу лежит старый нож.'
        ),
        'exits': {'east': 'entrance'},
        'items': ['rations', 'old_knife'],
        'puzzle': (
            'Загадка на двери: "Сто одежек и все без застежек".',
            'капуста',
        ),
    },
    'healing_ward': {
        'description': (
            'Тихая лечебница с каменными кушетками. Пахнет травами. '
            'На столе стоит мазь.'
        ),
        'exits': {'north': 'library'},
        'items': ['healing_ointment'],
        'puzzle': None,
    },
}

COMMANDS = {
    'go <direction>': 'перейти в направлении (north/south/east/west)',
    'look': 'осмотреть текущую комнату',
    'take <item>': 'поднять предмет',
    'use <item>': 'использовать предмет из инвентаря',
    'inventory': 'показать инвентарь',
    'solve': 'попытаться решить загадку в комнате',
    'quit': 'выйти из игры',
    'help': 'показать это сообщение',
}

PUZZLE_REWARDS = {
    'hall': 'treasure_key',
    'trap_room': None,
    'library': 'coin',
    'armory': None,
    'treasure_room': None,
    'provisions_storage': None,
    'healing_ward': None,
}

PUZZLE_ALTERNATIVES = {
    'hall': ['10', 'десять'],
    'trap_room': ['шаг шаг шаг'],
    'library': ['резонанс'],
    'treasure_room': ['10', 'десять'],
    'provisions_storage': ['капуста'],
}

EVENT_PROBABILITY_MODULO = 10
EVENT_TRIGGER_VALUE = 0
TRAP_DEATH_THRESHOLD = 3
TRAP_EMPTY_MODULO = 10
