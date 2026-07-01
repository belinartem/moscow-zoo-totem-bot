from data.animals import ANIMALS


def get_empty_scores() -> dict[str, int]:
    return {animal_key: 0 for animal_key in ANIMALS}


def add_scores(current_scores: dict[str, int], answer_scores: dict[str, int]) -> dict[str, int]:
    updated_scores = {animal_key: int(score) for animal_key, score in current_scores.items()}
    for animal_key, points in answer_scores.items():
        if animal_key in updated_scores:
            updated_scores[animal_key] += int(points)
    return updated_scores


def calculate_result(scores: dict[str, int]) -> str:
    """Возвращает ключ животного с максимальным количеством баллов.

    Если несколько животных набрали одинаковое количество баллов, выбирается первое
    по заранее заданному порядку из ANIMALS. Так результат остаётся предсказуемым.
    """
    if not scores:
        return next(iter(ANIMALS))

    known_scores = {key: scores.get(key, 0) for key in ANIMALS}
    return max(known_scores, key=known_scores.get)
