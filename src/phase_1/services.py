import copy
import csv
import datetime
from collections import deque
from typing import Dict, List, Optional

from src.phase_1.item import Item
from src.phase_1.storage import item_storage


class ItemService:
    def __init__(self):
        self._undo_stack = deque(maxlen=5)

    def save_state_for_undo(self):
        """Saves a deep copy of the current items state to the undo stack."""
        current_state = copy.deepcopy(item_storage.get_all())
        self._undo_stack.append(current_state)

    def undo(self) -> bool:
        """Reverts to the last saved state from the undo stack."""
        if not self._undo_stack:
            return False
        
        last_state = self._undo_stack.pop()
        item_storage._items = last_state
        # We need to also update the next_id in storage to prevent collisions
        if last_state:
            item_storage._next_id = max(last_state.keys()) + 1
        else:
            item_storage._next_id = 1
        
        item_storage.save_items() # Persist the reverted state
        return True

    def add_item(
        self, name: str, description: str, price: float, quantity: int, category: str
    ) -> Item:
        if not name:
            raise ValueError("Item name cannot be empty.")
        if price < 0:
            raise ValueError("Price cannot be negative.")
        if quantity < 1:
            raise ValueError("Quantity must be at least 1.")

        new_item = Item(
            id=0,
            name=name,
            description=description,
            price=price,
            quantity=quantity,
            category=category,
        )
        item_id = item_storage.add(new_item)
        new_item.id = item_id  # Update item with the generated ID
        return new_item

    def delete_item(self, item_id: int) -> bool:
        if not item_storage.get(item_id):
            return False
        self.save_state_for_undo()
        return item_storage.delete(item_id)

    def update_item(
        self,
        item_id: int,
        name: str = None,
        description: str = None,
        price: float = None,
        quantity: int = None,
        category: str = None,
        status: bool = None,
    ) -> Item | None:
        item = item_storage.get(item_id)
        if not item:
            return None

        self.save_state_for_undo()

        if name is not None:
            if not name:
                raise ValueError("Item name cannot be empty.")
            item.name = name
        if description is not None:
            item.description = description
        if price is not None:
            if price < 0:
                raise ValueError("Price cannot be negative.")
            item.price = price
        if quantity is not None:
            if quantity < 1:
                raise ValueError("Quantity must be at least 1.")
            item.quantity = quantity
        if category is not None:
            item.category = category
        if status is not None:
            item.completed = status

        item.updated_at = datetime.datetime.now()
        item_storage.save_items()  # Ensure update is persisted
        return item

    def get_all_items(self) -> Dict[int, Item]:
        return item_storage.get_all()

    def sort_items(
        self, items: Dict[int, Item], sort_by: str, reverse: bool = False
    ) -> Dict[int, Item]:
        if sort_by == "id":
            sorted_items = sorted(
                items.values(), key=lambda item: item.id, reverse=reverse
            )
        elif sort_by == "name":
            sorted_items = sorted(
                items.values(), key=lambda item: item.name.lower(), reverse=reverse
            )
        elif sort_by == "price":
            sorted_items = sorted(
                items.values(), key=lambda item: item.price, reverse=reverse
            )
        elif sort_by == "created_at":
            sorted_items = sorted(
                items.values(), key=lambda item: item.created_at, reverse=reverse
            )
        elif sort_by == "updated_at":
            sorted_items = sorted(
                items.values(), key=lambda item: item.updated_at, reverse=reverse
            )
        else:
            return items  # No valid sort_by, return original

        return {item.id: item for item in sorted_items}

    def clear_completed_items(self) -> int:
        self.save_state_for_undo()
        initial_count = len(item_storage.get_all())
        item_storage._items = {
            item_id: item
            for item_id, item in item_storage.get_all().items()
            if not item.completed
        }
        item_storage.save_items()
        return initial_count - len(item_storage.get_all())

    def get_category_totals(self) -> Dict[str, float]:
        totals = {}
        for item in item_storage.get_all().values():
            if item.category:
                totals[item.category] = totals.get(item.category, 0.0) + (
                    item.price * item.quantity
                )
        return totals

    def mark_complete(self, item_id: int) -> Item | None:
        item = item_storage.get(item_id)
        if not item:
            return None
        self.save_state_for_undo()
        item.completed = not item.completed
        item.updated_at = datetime.datetime.now()
        item_storage.save_items()
        return item

    def filter_items(
        self,
        status: str = None,
        category: str = None,
        min_price: float = None,
        max_price: float = None,
    ) -> Dict[int, Item]:
        filtered_items = self.get_all_items()

        if status is not None:
            status_bool = status.lower() == "completed"
            filtered_items = {
                item_id: item
                for item_id, item in filtered_items.items()
                if item.completed == status_bool
            }

        if category is not None:
            filtered_items = {
                item_id: item
                for item_id, item in filtered_items.items()
                if item.category.lower() == category.lower()
            }

        if min_price is not None:
            filtered_items = {
                item_id: item
                for item_id, item in filtered_items.items()
                if item.price >= min_price
            }

        if max_price is not None:
            filtered_items = {
                item_id: item
                for item_id, item in filtered_items.items()
                if item.price <= max_price
            }

        return filtered_items

    def search_items(self, keyword: str) -> Dict[int, Item]:
        matching_items = {}
        if not keyword:
            return matching_items

        keyword_lower = keyword.lower()
        for item_id, item in item_storage.get_all().items():
            if (
                keyword_lower in item.name.lower()
                or keyword_lower in item.description.lower()
            ):
                matching_items[item_id] = item
        return matching_items

    def view_items(self) -> Dict[int, Item]:
        return self.get_all_items()

    def save_items(self):
        item_storage.save_items()

    def load_items(self):
        item_storage.load_items()

    def export_items_to_csv(self, filename: str = "todo_report.csv"):
        items = self.get_all_items()
        if not items:
            return False

        with open(filename, "w", newline="") as csvfile:
            fieldnames = [
                "ID",
                "Name",
                "Description",
                "Price",
                "Quantity",
                "Category",
                "Completed",
                "Created At",
                "Updated At",
            ]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            writer.writeheader()
            for item in items.values():
                writer.writerow(
                    {
                        "ID": item.id,
                        "Name": item.name,
                        "Description": item.description,
                        "Price": item.price,
                        "Quantity": item.quantity,
                        "Category": item.category,
                        "Completed": item.completed,
                        "Created At": item.created_at.strftime("%Y-%m-%d %H:%M:%S"),
                        "Updated At": item.updated_at.strftime("%Y-%m-%d %H:%M:%S"),
                    }
                )
        return True


item_service = ItemService()
