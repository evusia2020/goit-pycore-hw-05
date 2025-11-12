from typing import Callable, Generator

def generator_numbers(text: str) -> Generator[float, None, None]:
    words = text.split()

    for word in words:
        cleaned = word.strip(",.;:!?")

        try:
            # Якщо можна перетворити в float — це число
            yield float(cleaned)
        except ValueError:
            # Якщо не число — пропускаємо
            continue

def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    return sum(func(text))

if __name__ == "__main__":
    text = "Загальний дохід 1000.50 доларів, додатково 250.75 і ще 349.25."
    total = sum_profit(text, generator_numbers)
    print(f"Загальний прибуток: {total:.2f}")