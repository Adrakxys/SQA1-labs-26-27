import pytest

from app.booking_rules import booking_error, places_remaining


@pytest.mark.parametrize(
    ("capacity", "party_sizes", "expected"),
    [
        (10, [], 10),
        (10, [2, 3], 5),
        (5, [5], 0),
        (5, [2, 4], -1),
    ],
)
def test_places_remaining(capacity, party_sizes, expected):
    assert places_remaining(capacity, party_sizes) == expected


@pytest.mark.parametrize("party_size", [0, -1])
def test_party_size_below_one_is_rejected(party_size):
    assert booking_error(10, [], party_size) == "Please book at least one place."


@pytest.mark.parametrize("party_size", [1, 4])
def test_default_max_party_boundaries_are_allowed(party_size):
    assert booking_error(10, [], party_size) is None


def test_party_size_above_default_max_is_rejected():
    assert booking_error(10, [], 5) == "You can book at most 4 places."


def test_booking_equal_to_remaining_places_is_allowed():
    assert booking_error(5, [1], 4) is None


def test_booking_above_remaining_places_is_rejected():
    assert booking_error(5, [1], 5, max_party=6) == "Sorry, there are not enough places left."
