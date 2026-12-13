import pytest

from starter import reading_time


def test_rounds_up_and_keeps_hyphenated_words_together():
    assert reading_time("A local-first reading tool.", 3) == (4, 2)


@pytest.mark.parametrize("text, speed", [("... ", 200), ("sample", 0)])
def test_rejects_unusable_estimates(text, speed):
    with pytest.raises(ValueError):
        reading_time(text, speed)
