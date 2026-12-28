# Автобус-кузнечик

Учебный проект по разработке через тестирование (TDD).
Автор ТЗ и тестов — Агапов Арсений Михайлович, БСБО-16-23.

Автобус перевозит до восьми пассажиров, движется на колёсах и прыгает
с помощью пружинных ног. Дальность прыжка зависит от загрузки.

## Материалы

- [SPEC.md](SPEC.md) — техническое задание, версия 0.3.
- [TEST_CASES.md](TEST_CASES.md) — 28 модульных и 7 сценарных тест-кейсов.
- `tests/` — тесты на unittest и обёртка-пилот для сценариев.
- `grasshopper_bus.py` — реализация класса и исключений, разработчик Альзоаби Адель.
- [REVIEW_Bocharov.md](REVIEW_Bocharov.md) — замечания ревьюера C,
  ответы автора и подтверждение исправлений.
- [REVIEW_Ivakin.md](REVIEW_Ivakin.md) — ревью Ивакина.
- [RESPONSES.md](RESPONSES.md) — решения автора по замечаниям.

## Проверка

Требуется Python 3.12. Сторонние зависимости не нужны.
Команды выполняются из корня репозитория:

```bash
python -m compileall -q grasshopper_bus.py tests
python -m unittest discover -s tests -v
```

В Windows можно использовать `py -3.12` вместо `python`.

## Текущий этап

Замечания Бочарова C01–C03 устранены и проверены.
Правки по ревью Ивакина подготовлены к повторной проверке. Дата заморозки ТЗ не назначена.

Модуль `grasshopper_bus.py` реализован по ТЗ 0.3. Разработчик — Альзоаби Адель.
Автору предстоит проверить реализацию и согласовать заморозку ТЗ.

## Пример рейса

```python
from grasshopper_bus import GrasshopperBus

bus = GrasshopperBus("Кузя")
bus.open_doors()
bus.board(4)
bus.close_doors()
bus.move(10)
bus.charge_springs()
bus.jump(6)
bus.move(-5)
bus.open_doors()
bus.alight(4)
bus.close_doors()
print(bus.get_status())
```

Ожидаемое состояние после рейса.

```python
{'name': 'Кузя', 'energy': 87, 'passengers': 0, 'doors_open': False,
 'springs_charged': False, 'position_m': 11, 'mileage_m': 21, 'max_jump_m': 8}
```

Все доменные исключения доступны из `grasshopper_bus` и наследуют `BusError`.
Публичные атрибуты доступны только для чтения, `get_status()` возвращает отдельный словарь.

## Проверка разработчиком

30.11.2026, macOS arm64, Python 3.12.10. Исходный комплект ТЗ и тестов —
`ffa28e278b21436ff55ac4b67e266cc10e458e18`.

```text
python3.12 -m compileall -q grasshopper_bus.py tests
Код возврата 0.

python3.12 -m unittest discover -s tests -v
Ran 35 tests
OK
Код возврата 0. Ошибок, падений и пропусков нет.
```

Прогон выполнен с добавленным модулем реализации. Пример рейса воспроизводит TC-021.
Приёмку подтверждает автор после проверки опубликованной реализации.

