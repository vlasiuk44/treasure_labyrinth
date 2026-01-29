# Лабиринт сокровищ

Текстовая приключенческая игра в лабиринте с комнатами, предметами, загадками и ловушками.

## Установка

```bash
make install
# или
poetry install
```

## Запуск

```bash
make project
# или
poetry run project
```

## Демонстрация

[![asciicast](https://asciinema.org/a/43dabjd1wy81WJaW.svg)](https://asciinema.org/a/43dabjd1wy81WJaW)


## Структура проекта

- `labyrinth_game/main.py` — точка входа и игровой цикл
- `labyrinth_game/constants.py` — карта комнат и описание команд
- `labyrinth_game/player_actions.py` — действия игрока (движение, инвентарь, предметы)
- `labyrinth_game/utils.py` — описание комнат, загадки, случайные события

## Команды в игре

- `go <direction>` / `north` / `south` / `east` / `west` — перемещение
- `look` — осмотреть комнату
- `take <item>` — поднять предмет
- `use <item>` — использовать предмет
- `inventory` — показать инвентарь
- `solve` — решить загадку (в комнате сокровищ — открыть сундук)
- `quit` / `help` — выйти / справка

## TODO

- Добавить применение для предметов, которые сейчас не используются: `coin`, `ancient_book`, `rations`, `old_knife`, `healing_ointment`.