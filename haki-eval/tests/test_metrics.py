import pytest
from haki_eval.metrics import character_error_rate, precision_recall_f1, word_error_rate


def test_detection_metrics():
    result = precision_recall_f1(8, 2, 2)
    assert result["precision"] == pytest.approx(0.8)
    assert result["recall"] == pytest.approx(0.8)
    assert result["f1"] == pytest.approx(0.8)


def test_zero_counts():
    assert precision_recall_f1(0, 0, 0) == {"precision": 0.0, "recall": 0.0, "f1": 0.0}


def test_negative_counts_fail():
    with pytest.raises(ValueError):
        precision_recall_f1(-1, 0, 0)


def test_wer_exact():
    assert word_error_rate("kenyan legal document", "kenyan legal document") == 0.0


def test_cer_substitution():
    assert character_error_rate("cat", "car") == pytest.approx(1 / 3)


def test_empty_reference():
    assert word_error_rate("", "") == 0.0
    assert word_error_rate("", "extra") == 1.0
