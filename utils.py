def check_number(n):

    if n < 0:
        n = -n

    # результат ділення на 2 як ціле число
    result = int(n / 2)

    is_even = (result % 2 == 0)
    ends_with_3 = (result % 10 == 3)

    return n, result, is_even, ends_with_3


def translate(text, lang):
    translations = {
        "uk": {
            "enter_n": "Введіть ціле число n: ",
            "enter_lang": "Введіть мову інтерфейсу: ",
            "saved": "Дані збережено в файл MyData.txt",
            "language": "Мова: Українська",
            "number": "Ціле число n: ",
            "even": "є парним",
            "not_even": "не є парним",
            "ends3": "закінчується цифрою 3",
            "not_ends3": "не закінчується цифрою 3"
        },
        "en": {
            "enter_n": "Enter integer n: ",
            "enter_lang": "Enter interface language: ",
            "saved": "Data saved to MyData.txt",
            "language": "Language: English",
            "number": "Integer n: ",
            "even": "is even",
            "not_even": "is not even",
            "ends3": "ends with digit 3",
            "not_ends3": "does not end with digit 3"
        }
    }

    if lang not in translations:
        lang = "uk"

    return translations[lang].get(text, "")
