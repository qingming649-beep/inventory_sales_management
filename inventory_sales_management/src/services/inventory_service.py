import uuid
from datetime import datetime
from typing import List, Optional, Tuple
from src.models.product import Product, InventoryRecord
from src.dao.product_dao import ProductDAO

class InventoryService:
    def __init__(self, data_dir: str = 'data'):
        self.dao = ProductDAO(data_dir)

    def add_product(self, product_id: str, name: str, category: str, 
                    quantity: int = 0, safety_stock: int = 0, unit_price: float = 0.0):
        product = Product(product_id, name, category, quantity, safety_stock, unit_price)
        self.dao.add_product(product)

    def update_product(self, product_id: str, name: Optional[str] = None, 
                       category: Optional[str] = None, safety_stock: Optional[int] = None, 
                       unit_price: Optional[float] = None):
        product = self.dao.get_product_by_id(product_id)
        if not product:
            raise ValueError(f"商品编号 {product_id} 不存在")
        if name is not None:
            product.name = name
        if category is not None:
            product.category = category
        if safety_stock is not None:
            product.safety_stock = safety_stock
        if unit_price is not None:
            product.unit_price = unit_price
        self.dao.update_product(product)

    def delete_product(self, product_id: str):
        product = self.dao.get_product_by_id(product_id)
        if not product:
            raise ValueError(f"商品编号 {product_id} 不存在")
        self.dao.delete_product(product_id)

    def get_all_products(self) -> List[Product]:
        return self.dao.get_all_products()

    def get_product_by_id(self, product_id: str) -> Optional[Product]:
        return self.dao.get_product_by_id(product_id)

    def get_products_by_category(self, category: str) -> List[Product]:
        products = self.dao.get_all_products()
        return [p for p in products if p.category == category]

    def get_categories(self) -> List[str]:
        products = self.dao.get_all_products()
        return list(set(p.category for p in products))

    def stock_in(self, product_id: str, quantity: int, price: float, remark: Optional[str] = None):
        product = self.dao.get_product_by_id(product_id)
        if not product:
            raise ValueError(f"商品编号 {product_id} 不存在")
        if quantity <= 0:
            raise ValueError("入库数量必须大于0")
        if price < 0:
            raise ValueError("入库单价不能为负数")
        
        product.quantity += quantity
        self.dao.update_product(product)
        
        record = InventoryRecord(
            record_id=str(uuid.uuid4()),
            product_id=product_id,
            transaction_type='入库',
            quantity=quantity,
            price=price,
            date=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            remark=remark
        )
        self.dao.add_record(record)

    def stock_out(self, product_id: str, quantity: int, price: float, remark: Optional[str] = None):
        product = self.dao.get_product_by_id(product_id)
        if not product:
            raise ValueError(f"商品编号 {product_id} 不存在")
        if quantity <= 0:
            raise ValueError("出库数量必须大于0")
        if price < 0:
            raise ValueError("出库单价不能为负数")
        if product.quantity < quantity:
            raise ValueError(f"库存不足，当前库存: {product.quantity}，出库数量: {quantity}")
        
        product.quantity -= quantity
        self.dao.update_product(product)
        
        record = InventoryRecord(
            record_id=str(uuid.uuid4()),
            product_id=product_id,
            transaction_type='出库',
            quantity=quantity,
            price=price,
            date=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            remark=remark
        )
        self.dao.add_record(record)

    def get_all_records(self) -> List[InventoryRecord]:
        records = self.dao.get_all_records()
        return sorted(records, key=lambda r: r.date, reverse=True)

    def get_records_by_product_id(self, product_id: str) -> List[InventoryRecord]:
        records = self.dao.get_records_by_product_id(product_id)
        return sorted(records, key=lambda r: r.date, reverse=True)

    def get_low_stock_products(self) -> List[Product]:
        products = self.dao.get_all_products()
        return [p for p in products if p.quantity <= p.safety_stock and p.safety_stock > 0]

    def get_inventory_value(self) -> Tuple[float, int]:
        products = self.dao.get_all_products()
        total_value = sum(p.quantity * p.unit_price for p in products)
        total_quantity = sum(p.quantity for p in products)
        return total_value, total_quantity