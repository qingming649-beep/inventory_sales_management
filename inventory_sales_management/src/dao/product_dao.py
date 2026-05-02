import json
import os
from typing import List, Optional
from src.models.product import Product, InventoryRecord

class ProductDAO:
    def __init__(self, data_dir: str = 'data'):
        self.products_file = os.path.join(data_dir, 'products.json')
        self.records_file = os.path.join(data_dir, 'records.json')
        self._init_files()

    def _init_files(self):
        data_dir = os.path.dirname(self.products_file)
        if not os.path.exists(data_dir):
            os.makedirs(data_dir, exist_ok=True)
        if not os.path.exists(self.products_file):
            with open(self.products_file, 'w', encoding='utf-8') as f:
                json.dump([], f)
        if not os.path.exists(self.records_file):
            with open(self.records_file, 'w', encoding='utf-8') as f:
                json.dump([], f)

    def get_all_products(self) -> List[Product]:
        with open(self.products_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return [Product.from_dict(item) for item in data]

    def get_product_by_id(self, product_id: str) -> Optional[Product]:
        products = self.get_all_products()
        for p in products:
            if p.product_id == product_id:
                return p
        return None

    def add_product(self, product: Product):
        products = self.get_all_products()
        if any(p.product_id == product.product_id for p in products):
            raise ValueError(f"商品编号 {product.product_id} 已存在")
        products.append(product)
        self._save_products(products)

    def update_product(self, product: Product):
        products = self.get_all_products()
        for i, p in enumerate(products):
            if p.product_id == product.product_id:
                products[i] = product
                self._save_products(products)
                return
        raise ValueError(f"商品编号 {product.product_id} 不存在")

    def delete_product(self, product_id: str):
        products = self.get_all_products()
        products = [p for p in products if p.product_id != product_id]
        self._save_products(products)

    def _save_products(self, products: List[Product]):
        with open(self.products_file, 'w', encoding='utf-8') as f:
            json.dump([p.to_dict() for p in products], f, ensure_ascii=False, indent=2)

    def add_record(self, record: InventoryRecord):
        records = self.get_all_records()
        records.append(record)
        self._save_records(records)

    def get_all_records(self) -> List[InventoryRecord]:
        with open(self.records_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return [InventoryRecord.from_dict(item) for item in data]

    def get_records_by_product_id(self, product_id: str) -> List[InventoryRecord]:
        records = self.get_all_records()
        return [r for r in records if r.product_id == product_id]

    def _save_records(self, records: List[InventoryRecord]):
        with open(self.records_file, 'w', encoding='utf-8') as f:
            json.dump([r.to_dict() for r in records], f, ensure_ascii=False, indent=2)