# -*- coding: utf-8 -*-
AGED_BRIE = "Aged Brie"
BACKSTAGE_PASSES = "Backstage passes to a TAFKAL80ETC concert"
SULFURAS = "Sulfuras, Hand of Ragnaros"

MAX_QUALITY = 50
MIN_QUALITY = 0
BACKSTAGE_FIRST_THRESHOLD = 11
BACKSTAGE_SECOND_THRESHOLD = 6

def increase_quality(item):
    if item.quality < MAX_QUALITY :
        item.quality += 1

def decrease_quality(item):
    if item.quality > MIN_QUALITY :
        item.quality -= 1

def is_expired(item):
    return item.sell_in < 0

def update_normal_item(item):
    decrease_quality(item)
    item.sell_in -= 1
    if is_expired(item):
        decrease_quality(item)

def update_aged_brie(item):
    increase_quality(item)
    item.sell_in -= 1
    if is_expired(item):
        increase_quality(item)

def update_backstage_passes(item):
    increase_quality(item)
    if item.sell_in < BACKSTAGE_FIRST_THRESHOLD:
        increase_quality(item)
    if item.sell_in < BACKSTAGE_SECOND_THRESHOLD:
        increase_quality(item)
    item.sell_in -= 1
    if is_expired(item):
        item.quality = MIN_QUALITY

def update_sulfuras(item):
    pass  # legendary item never changes


class GildedRose():

    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            if item.name == AGED_BRIE:
                update_aged_brie(item)
            elif item.name == BACKSTAGE_PASSES:
                update_backstage_passes(item)
            elif item.name == SULFURAS:
                update_sulfuras(item)
            else:
                update_normal_item(item)


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
