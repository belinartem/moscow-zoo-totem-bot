from services.scoring import add_scores, calculate_result, get_empty_scores


def test_calculate_result_returns_animal_with_max_score():
    scores = get_empty_scores()
    scores["manul"] = 5
    scores["meerkat"] = 3

    assert calculate_result(scores) == "manul"


def test_add_scores_updates_only_known_animals():
    scores = get_empty_scores()
    updated = add_scores(scores, {"fennec": 2, "unknown": 10})

    assert updated["fennec"] == 2
    assert "unknown" not in updated
