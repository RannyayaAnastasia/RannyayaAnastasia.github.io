from functools import lru_cache
from pathlib import Path
from random import choice
from urllib.parse import urlencode, urlsplit

from openpyxl import load_workbook


QUESTIONS = (
    ("activity", "Что сейчас делаешь?", (
        "Еду в транспорте", "Гуляю", "Собираюсь перед выходом", "Тренируюсь", "Отдыхаю дома")),
    ("mood", "Какое у тебя настроение?", (
        "Спокойное", "Меланхоличное", "Энергичное", "Тревожное", "Экзистенциальное", "Мечтательное")),
    ("wish", "Чего хочется от музыки?", (
        "Успокоиться", "Подвигаться", "Сосредоточиться на ощущениях или деле",
        "Услышать что-то необычное", "Разгрузиться", "Посетить другие миры", "Насладиться атмосферой")),
)


@lru_cache(maxsize=1)
def catalog():
    path = Path(__file__).resolve().parent.parent / "Треки 1.xlsx"
    workbook = load_workbook(path, read_only=True, data_only=True)
    try:
        tracks = []
        for row in workbook["Треки"].iter_rows(min_row=2, max_col=7, values_only=True):
            artist, title, activity, mood, wish, link, note = (
                str(value).strip() if value is not None else "" for value in row
            )
            if not artist or not title:
                continue
            direct = link.startswith(("https://", "http://")) and bool(urlsplit(link).hostname)
            tracks.append(dict(artist=artist, title=title, activity=activity, mood=mood, wish=wish,
                               note=note, direct=direct, link=link if direct else
                               "https://music.yandex.ru/search?" + urlencode({"text": f"{artist} {title}"})))
        return tracks
    finally:
        workbook.close()


def pick_track(answers):
    tracks = catalog()
    if not tracks:
        return None
    # Each earlier match outweighs every lower-priority match combined.
    def rank(track):
        return tuple(bool(answers.get(key)) and answers[key] == track[key]
                     for key in ("wish", "mood", "activity"))

    best = max(map(rank, tracks))
    candidates = {(track["artist"].casefold(), track["title"].casefold()): track
                  for track in tracks if rank(track) == best}
    return choice(list(candidates.values()))
