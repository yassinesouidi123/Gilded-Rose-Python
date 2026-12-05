import pytest

from gilded_rose import GildedRose, Item

NORMAL_ITEM = "+5 Dexterity Vest"
AGED_BRIE = "Aged Brie"
SULFURAS = "Sulfuras, Hand of Ragnaros"
BACKSTAGE_PASS = "Backstage passes to a TAFKAL80ETC concert"
CONJURED = "Conjured Mana Cake"


def update(name, sell_in, quality):
    # Run one day on a single item and return it
    item = Item(name, sell_in, quality)
    GildedRose([item]).update_quality()
    return item


# --- Normal items ---

def test_normal_item_decreases_sell_in_and_quality_by_one():
    item = update(NORMAL_ITEM, 5, 10)
    assert (item.sell_in, item.quality) == (4, 9)


def test_normal_item_degrades_twice_as_fast_after_sell_date():
    item = update(NORMAL_ITEM, 0, 10)
    assert (item.sell_in, item.quality) == (-1, 8)


def test_normal_item_quality_is_never_negative():
    assert update(NORMAL_ITEM, 5, 0).quality == 0


def test_normal_item_quality_is_never_negative_after_sell_date():
    assert update(NORMAL_ITEM, 0, 1).quality == 0


# --- Aged Brie ---

def test_aged_brie_increases_in_quality():
    item = update(AGED_BRIE, 5, 10)
    assert (item.sell_in, item.quality) == (4, 11)


def test_aged_brie_increases_twice_as_fast_after_sell_date():
    assert update(AGED_BRIE, 0, 10).quality == 12


def test_aged_brie_quality_never_exceeds_fifty():
    assert update(AGED_BRIE, 5, 50).quality == 50


def test_aged_brie_quality_never_exceeds_fifty_after_sell_date():
    assert update(AGED_BRIE, 0, 49).quality == 50


# --- Sulfuras ---

@pytest.mark.parametrize("sell_in", [5, 0, -1])
def test_sulfuras_never_changes(sell_in):
    item = update(SULFURAS, sell_in, 80)
    assert (item.sell_in, item.quality) == (sell_in, 80)


# --- Backstage passes ---

@pytest.mark.parametrize("sell_in, expected_quality", [
    (11, 21),  # more than 10 days: +1
    (10, 22),  # 10 days or less: +2
    (6, 22),   # still +2 just above 5 days
    (5, 23),   # 5 days or less: +3
    (1, 23),   # last day before the concert: +3
])
def test_backstage_pass_quality_increase_depends_on_days_left(sell_in, expected_quality):
    assert update(BACKSTAGE_PASS, sell_in, 20).quality == expected_quality


def test_backstage_pass_quality_drops_to_zero_after_concert():
    assert update(BACKSTAGE_PASS, 0, 20).quality == 0


@pytest.mark.parametrize("sell_in, quality", [
    (11, 50),  # +1 capped
    (10, 49),  # +2 capped
    (5, 48),   # +3 capped
])

def test_backstage_pass_quality_never_exceeds_fifty(sell_in, quality):
    assert update(BACKSTAGE_PASS, sell_in, quality).quality == 50

def test_conjured_item_degrades_twice_as_fast():
    item = update(CONJURED, 5, 10)
    assert (item.sell_in, item.quality) == (4, 8)


def test_conjured_item_degrades_four_times_as_fast_after_sell_date():
    item = update(CONJURED, 0, 10)
    assert (item.sell_in, item.quality) == (-1, 6)


def test_conjured_item_quality_is_never_negative():
    assert update(CONJURED, 5, 1).quality == 0


def test_conjured_item_quality_is_never_negative_after_sell_date():
    assert update(CONJURED, 0, 3).quality == 0