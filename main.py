"""Посчитать разницу между двумя календарными датами."""

import argparse
from datetime import date


def parse_date(value: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Введите дату в формате ГГГГ-ММ-ДД.") from exc


def main() -> None:
    parser = argparse.ArgumentParser(description="Разница в днях между двумя датами")
    parser.add_argument("first", type=parse_date, metavar="ПЕРВАЯ_ДАТА")
    parser.add_argument("second", type=parse_date, metavar="ВТОРАЯ_ДАТА")
    args = parser.parse_args()
    print(f"Дней между датами: {abs((args.second - args.first).days)}")


if __name__ == "__main__":
    main()
