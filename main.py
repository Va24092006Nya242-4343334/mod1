import os
from utils import check_number, translate

FILE_NAME = "MyData.txt"


def read_data():
    try:
        with open(FILE_NAME, "r") as f:
            lines = f.readlines()
            n = int(lines[0].strip())
            lang = lines[1].strip()
            return n, lang
    except:
        return None, None


def write_data(n, lang):
    with open(FILE_NAME, "w") as f:
        f.write(f"{n}\n{lang}")


def main():
    n, lang = read_data()

    # якщо файл відсутній або дані некоректні
    if n is None or lang is None:
        n = int(input("Введіть ціле число n: "))
        lang = input("Введіть мову інтерфейсу: ")

        write_data(n, lang)
        print(translate("saved", lang))
        return

    # якщо мова некоректна
    if lang not in ["uk", "en"]:
        lang = "uk"

    print(translate("language", lang))
    print(f"{translate('number', lang)}{n}")

    n, result, is_even, ends_with_3 = check_number(n)

    print(f"{n}/2={result}")

    even_text = translate(
        "even", lang) if is_even else translate("not_even", lang)
    ends_text = translate(
        "ends3", lang) if ends_with_3 else translate("not_ends3", lang)

    print(f"Число {result} {even_text}, {ends_text}")


if __name__ == "__main__":
    main()
