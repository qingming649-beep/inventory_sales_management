from typing import Optional

class Product:
    def __init__(self, product_id: str, name: str, category: str, quantity: int = 0, 
                 safety_stock: int = 0, unit_price: float = 0.0):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.quantity = quantity
        self.safety_stock = safety_stock
        self.unit_price = unit_price

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'name': self.name,
            'category': self.category,
            'quantity': self.quantity,
            'safety_stock': self.safety_stock,
            'unit_price': self.unit_price
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            product_id=data['product_id'],
            name=data['name'],
            category=data['category'],
            quantity=data.get('quantity', 0),
            safety_stock=data.get('safety_stock', 0),
            unit_price=data.get('unit_price', 0.0)
        )

class InventoryRecord:
    def __init__(self, record_id: str, product_id: str, transaction_type: str, 
                 quantity: int, price: float, date: str, remark: Optional[str] = None):
        self.record_id = record_id
        self.product_id = product_id
        self.transaction_type = transaction_type
        self.quantity = quantity
        self.price = price
        self.date = date
        self.remark = remark

    def to_dict(self):
        return {
            'record_id': self.record_id,
            'product_id': self.product_id,
            'transaction_type': self.transaction_type,
            'quantity': self.quantity,
            'price': self.price,
            'date': self.date,
            'remark': self.remark
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            record_id=data['record_id'],
            product_id=data['product_id'],
            transaction_type=data['transaction_type'],
            quantity=data['quantity'],
            price=data['price'],
            date=data['date'],
            remark=data.get('remark')
        )