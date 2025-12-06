import datetime

class Item:
    def __init__(self, id: int, name: str, description: str = "", price: float = 0.0, quantity: int = 1, category: str = "", completed: bool = False):
        self.id = id
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity
        self.category = category
        self.completed = completed
        self.created_at = datetime.datetime.now()
        self.updated_at = datetime.datetime.now()

    def __repr__(self):
        status = "Completed" if self.completed else "Pending"
        return (f"ID: {self.id}, Name: {self.name} ({status}), "
                f"Desc: {self.description}, Price: {self.price:.2f}, "
                f"Qty: {self.quantity}, Category: {self.category}, "
                f"Created: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}, "
                f"Updated: {self.updated_at.strftime('%Y-%m-%d %H:%M:%S')}")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "price": self.price,
            "quantity": self.quantity,
            "category": self.category,
            "completed": self.completed,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }

    @classmethod
    def from_dict(cls, data):
        item = cls(
            id=data["id"],
            name=data["name"],
            description=data.get("description", ""),
            price=data.get("price", 0.0),
            quantity=data.get("quantity", 1),
            category=data.get("category", ""),
            completed=data.get("completed", False),
        )
        item.created_at = datetime.datetime.fromisoformat(data["created_at"])
        item.updated_at = datetime.datetime.fromisoformat(data["updated_at"])
        return item
