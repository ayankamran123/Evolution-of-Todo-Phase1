import json
import os
from typing import Dict
from src.phase_1.item import Item

DATA_FILE = "items.json"

class ItemStorage:
    def __init__(self):
        self._items: Dict[int, Item] = {}
        self._next_id = 1
        self.load_items()

    def add(self, item: Item) -> int:
        item.id = self._next_id
        self._items[self._next_id] = item
        self._next_id += 1
        self.save_items()
        return item.id

    def get(self, item_id: int) -> Item | None:
        return self._items.get(item_id)

    def delete(self, item_id: int) -> bool:
        if item_id in self._items:
            del self._items[item_id]
            self.save_items()
            return True
        return False

    def get_all(self) -> Dict[int, Item]:
        return self._items

    def reset(self):
        self._items = {}
        self._next_id = 1
        self.save_items()

    def save_items(self, filename: str = DATA_FILE):
        with open(filename, "w") as f:
            json.dump({str(id): item.to_dict() for id, item in self._items.items()}, f, indent=4)

    def load_items(self, filename: str = DATA_FILE):
        if os.path.exists(filename):
            with open(filename, "r") as f:
                try:
                    data = json.load(f)
                    self._items = {int(id): Item.from_dict(item_data) for id, item_data in data.items()}
                    if self._items:
                        self._next_id = max(self._items.keys()) + 1
                    else:
                        self._next_id = 1
                except json.JSONDecodeError:
                    self._items = {}
                    self._next_id = 1

item_storage = ItemStorage()
