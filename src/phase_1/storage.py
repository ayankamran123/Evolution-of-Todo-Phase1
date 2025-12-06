from typing import Dict
from src.phase_1.item import Item

class ItemStorage:
    def __init__(self):
        self._items: Dict[int, Item] = {}
        self._next_id = 1

    def add(self, item: Item) -> int:
        item.id = self._next_id
        self._items[self._next_id] = item
        self._next_id += 1
        return item.id

    def get(self, item_id: int) -> Item | None:
        return self._items.get(item_id)

    def delete(self, item_id: int) -> bool:
        if item_id in self._items:
            del self._items[item_id]
            return True
        return False

    def get_all(self) -> Dict[int, Item]:
        return self._items

    def reset(self):
        self._items = {}
        self._next_id = 1

item_storage = ItemStorage()
