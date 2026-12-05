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


class GildedRose():

    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            if item.name != AGED_BRIE and item.name != BACKSTAGE_PASSES:
                if item.name != SULFURAS:
                    decrease_quality(item)
            else:
                increase_quality(item)
                if item.name == BACKSTAGE_PASSES:
                    if item.sell_in < BACKSTAGE_FIRST_THRESHOLD:
                        increase_quality(item)
                    if item.sell_in < BACKSTAGE_SECOND_THRESHOLD:
                        increase_quality(item)
            if item.name != SULFURAS:
                item.sell_in -= 1
            if item.sell_in < MIN_QUALITY:
                if item.name != AGED_BRIE:
                    if item.name != BACKSTAGE_PASSES:
                        if item.name != SULFURAS:
                            decrease_quality(item)
                    else:
                        item.quality = 0
                else:
                    increase_quality(item)


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
