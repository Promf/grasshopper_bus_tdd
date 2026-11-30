"""Наземный автобус с пружинными ногами по контракту SPEC.md 0.3."""


class BusError(Exception):
    """Базовое исключение правил эксплуатации автобуса."""


class DoorsOpenError(BusError):
    """Операция требует закрытых дверей."""


class DoorsClosedError(BusError):
    """Посадка или высадка требует открытых дверей."""


class CapacityError(BusError):
    """Число пассажиров выходит за пределы вместимости."""


class NoEnergyError(BusError):
    """Для операции недостаточно энергии."""


class SpringsStateError(BusError):
    """Заряд пружин несовместим с операцией."""


class JumpTooFarError(BusError):
    """Дальность прыжка превышает предел текущей загрузки."""


class GrasshopperBus:
    """Перевозит до восьми пассажиров и перепрыгивает короткие препятствия."""

    def __init__(self, name: str, energy: int = 100) -> None:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Имя должно содержать непробельный символ")
        self._validate_integer(energy, 0, 100)
        self._name = name
        self._energy = int(energy)
        self._passengers = 0
        self._doors_open = False
        self._springs_charged = False
        self._position_m = 0
        self._mileage_m = 0

    @staticmethod
    def _validate_integer(value: int, minimum: int, maximum: int) -> None:
        if not isinstance(value, int) or isinstance(value, bool):
            raise ValueError("Требуется целое число")
        if not minimum <= value <= maximum:
            raise ValueError("Значение вне допустимого диапазона")

    @property
    def name(self) -> str:
        return self._name

    @property
    def energy(self) -> int:
        return self._energy

    @property
    def passengers(self) -> int:
        return self._passengers

    @property
    def doors_open(self) -> bool:
        return self._doors_open

    @property
    def springs_charged(self) -> bool:
        return self._springs_charged

    @property
    def position_m(self) -> int:
        return self._position_m

    @property
    def mileage_m(self) -> int:
        return self._mileage_m

    @property
    def max_jump_m(self) -> int:
        return 8 - self._passengers // 2

    def open_doors(self) -> None:
        self._doors_open = True

    def close_doors(self) -> None:
        self._doors_open = False

    def board(self, count: int) -> None:
        self._validate_integer(count, 1, 8)
        if not self._doors_open:
            raise DoorsClosedError("Откройте двери для посадки")
        if self._passengers + count > 8:
            raise CapacityError("В автобусе недостаточно мест")
        self._passengers += count

    def alight(self, count: int) -> None:
        self._validate_integer(count, 1, 8)
        if not self._doors_open:
            raise DoorsClosedError("Откройте двери для высадки")
        if count > self._passengers:
            raise CapacityError("В автобусе меньше пассажиров")
        self._passengers -= count

    def move(self, distance_m: int) -> int:
        self._validate_integer(distance_m, -100, 100)
        if distance_m == 0:
            raise ValueError("Дистанция должна быть ненулевой")
        if self._doors_open:
            raise DoorsOpenError("Закройте двери перед поездкой")
        if self._springs_charged:
            raise SpringsStateError("Сбросьте заряд пружин перед поездкой")
        distance = abs(distance_m)
        cost = (distance + 4) // 5
        if self._energy < cost:
            raise NoEnergyError("Недостаточно энергии для поездки")
        self._position_m += distance_m
        self._mileage_m += distance
        self._energy -= cost
        return distance

    def charge_springs(self) -> None:
        if self._doors_open:
            raise DoorsOpenError("Закройте двери перед зарядкой пружин")
        if self._springs_charged:
            raise SpringsStateError("Пружины уже заряжены")
        if self._energy < 10:
            raise NoEnergyError("Для зарядки пружин нужно 10 единиц энергии")
        self._energy -= 10
        self._springs_charged = True

    def release_springs(self) -> None:
        self._springs_charged = False

    def jump(self, distance_m: int) -> int:
        self._validate_integer(distance_m, -8, 8)
        if distance_m == 0:
            raise ValueError("Дистанция должна быть ненулевой")
        if self._doors_open:
            raise DoorsOpenError("Закройте двери перед прыжком")
        if not self._springs_charged:
            raise SpringsStateError("Зарядите пружины перед прыжком")
        distance = abs(distance_m)
        if distance > self.max_jump_m:
            raise JumpTooFarError("Прыжок слишком далёкий для текущей загрузки")
        self._position_m += distance_m
        self._mileage_m += distance
        self._springs_charged = False
        return distance

    def recharge(self, amount: int) -> None:
        self._validate_integer(amount, 1, 100)
        self._energy = min(100, self._energy + amount)

    def get_status(self) -> dict:
        return {
            "name": self.name,
            "energy": self.energy,
            "passengers": self.passengers,
            "doors_open": self.doors_open,
            "springs_charged": self.springs_charged,
            "position_m": self.position_m,
            "mileage_m": self.mileage_m,
            "max_jump_m": self.max_jump_m,
        }
