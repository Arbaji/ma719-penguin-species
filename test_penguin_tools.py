import pytest

from penguin_tools import bill_ratio, classify_species, accuracy_percent

ADELIE_CUT = 2.4
GENTOO_CUT = 2.9


def test_bill_ratio_divides_length_by_depth():
    assert bill_ratio(40.0, 20.0) == 2.0


def test_bill_ratio_is_one_when_length_equals_depth():
    assert bill_ratio(18.5, 18.5) == 1.0


def test_low_ratio_is_adelie():
    assert classify_species(2.0, ADELIE_CUT, GENTOO_CUT) == "Adelie"


def test_middle_ratio_is_chinstrap():
    assert classify_species(2.6, ADELIE_CUT, GENTOO_CUT) == "Chinstrap"


def test_high_ratio_is_gentoo():
    assert classify_species(3.3, ADELIE_CUT, GENTOO_CUT) == "Gentoo"


def test_ratio_exactly_at_adelie_cut_is_chinstrap():
    assert classify_species(2.4, ADELIE_CUT, GENTOO_CUT) == "Chinstrap"


def test_ratio_exactly_at_gentoo_cut_is_gentoo():
    assert classify_species(2.9, ADELIE_CUT, GENTOO_CUT) == "Gentoo"


def test_accuracy_all_correct_is_100():
    assert accuracy_percent(["Adelie", "Gentoo"], ["Adelie", "Gentoo"]) == 100


def test_accuracy_one_of_four_correct_is_25():
    predicted = ["Adelie", "Adelie", "Adelie", "Adelie"]
    actual = ["Adelie", "Gentoo", "Chinstrap", "Gentoo"]
    assert accuracy_percent(predicted, actual) == 25


def test_accuracy_single_wrong_guess_is_0():
    assert accuracy_percent(["Gentoo"], ["Adelie"]) == 0


def test_accuracy_of_empty_lists_raises_error():
    with pytest.raises(ValueError):
        accuracy_percent([], [])


def test_accuracy_of_different_length_lists_raises_error():
    with pytest.raises(ValueError):
        accuracy_percent(["Adelie"], ["Adelie", "Gentoo"])
