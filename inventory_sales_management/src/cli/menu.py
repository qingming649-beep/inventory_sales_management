from src.services.inventory_service import InventoryService

class InventoryCLI:
    def __init__(self):
        self.service = InventoryService()

    def run(self):
        while True:
            self._print_main_menu()
            choice = input("请输入操作编号: ").strip()
            if choice == '1':
                self._manage_products()
            elif choice == '2':
                self._stock_in()
            elif choice == '3':
                self._stock_out()
            elif choice == '4':
                self._query_inventory()
            elif choice == '5':
                self._low_stock_alert()
            elif choice == '6':
                self._view_records()
            elif choice == '0':
                print("感谢使用库存管理系统，再见！")
                break
            else:
                print("无效的选择，请重新输入")

    def _print_main_menu(self):
        print("\n" + "="*50)
        print("           库存进销存管理系统")
        print("="*50)
        print("1. 商品档案管理")
        print("2. 入库管理")
        print("3. 出库管理")
        print("4. 库存查询")
        print("5. 库存预警")
        print("6. 流水记录查询")
        print("0. 退出系统")
        print("="*50)

    def _manage_products(self):
        while True:
            print("\n" + "-"*40)
            print("        商品档案管理")
            print("-")
            print("1. 添加商品")
            print("2. 修改商品")
            print("3. 删除商品")
            print("4. 查询所有商品")
            print("5. 返回主菜单")
            print("-")
            choice = input("请输入操作编号: ").strip()
            
            if choice == '1':
                self._add_product()
            elif choice == '2':
                self._update_product()
            elif choice == '3':
                self._delete_product()
            elif choice == '4':
                self._list_all_products()
            elif choice == '5':
                break
            else:
                print("无效的选择，请重新输入")

    def _add_product(self):
        try:
            product_id = input("请输入商品编号: ").strip()
            if not product_id:
                print("商品编号不能为空")
                return
            
            name = input("请输入商品名称: ").strip()
            if not name:
                print("商品名称不能为空")
                return
            
            category = input("请输入商品分类: ").strip()
            if not category:
                print("商品分类不能为空")
                return
            
            quantity = int(input("请输入初始库存数量: ").strip())
            if quantity < 0:
                print("库存数量不能为负数")
                return
            
            safety_stock = int(input("请输入安全库存: ").strip())
            if safety_stock < 0:
                print("安全库存不能为负数")
                return
            
            unit_price = float(input("请输入单价: ").strip())
            if unit_price < 0:
                print("单价不能为负数")
                return
            
            self.service.add_product(product_id, name, category, quantity, safety_stock, unit_price)
            print(f"商品 {name} 添加成功！")
        except ValueError as e:
            print(f"错误: {e}")
        except Exception as e:
            print(f"添加商品失败: {e}")

    def _update_product(self):
        try:
            product_id = input("请输入要修改的商品编号: ").strip()
            product = self.service.get_product_by_id(product_id)
            if not product:
                print(f"商品编号 {product_id} 不存在")
                return
            
            print("\n保持原值请按回车跳过:")
            name = input(f"商品名称 [{product.name}]: ").strip()
            category = input(f"商品分类 [{product.category}]: ").strip()
            safety_stock_input = input(f"安全库存 [{product.safety_stock}]: ").strip()
            unit_price_input = input(f"单价 [{product.unit_price}]: ").strip()
            
            name = name if name else None
            category = category if category else None
            safety_stock = int(safety_stock_input) if safety_stock_input else None
            unit_price = float(unit_price_input) if unit_price_input else None
            
            self.service.update_product(product_id, name, category, safety_stock, unit_price)
            print(f"商品 {product_id} 修改成功！")
        except ValueError as e:
            print(f"错误: {e}")
        except Exception as e:
            print(f"修改商品失败: {e}")

    def _delete_product(self):
        try:
            product_id = input("请输入要删除的商品编号: ").strip()
            product = self.service.get_product_by_id(product_id)
            if not product:
                print(f"商品编号 {product_id} 不存在")
                return
            
            confirm = input(f"确定要删除商品 {product.name} 吗？(y/N): ").strip().lower()
            if confirm == 'y':
                self.service.delete_product(product_id)
                print(f"商品 {product.name} 删除成功！")
            else:
                print("取消删除")
        except Exception as e:
            print(f"删除商品失败: {e}")

    def _list_all_products(self):
        products = self.service.get_all_products()
        if not products:
            print("暂无商品信息")
            return
        
        print("\n" + "-"*80)
        print(f"{'编号':<12} {'名称':<20} {'分类':<10} {'库存':<8} {'安全库存':<8} {'单价':<10}")
        print("-"*80)
        for p in products:
            print(f"{p.product_id:<12} {p.name:<20} {p.category:<10} {p.quantity:<8} {p.safety_stock:<8} {p.unit_price:<10.2f}")
        print("-"*80)

    def _stock_in(self):
        try:
            product_id = input("请输入商品编号: ").strip()
            product = self.service.get_product_by_id(product_id)
            if not product:
                print(f"商品编号 {product_id} 不存在")
                return
            
            print(f"当前商品: {product.name}，当前库存: {product.quantity}")
            
            quantity = int(input("请输入入库数量: ").strip())
            price = float(input("请输入入库单价: ").strip())
            remark = input("请输入备注（可选）: ").strip()
            
            self.service.stock_in(product_id, quantity, price, remark if remark else None)
            print(f"入库成功！当前库存: {product.quantity + quantity}")
        except ValueError as e:
            print(f"错误: {e}")
        except Exception as e:
            print(f"入库失败: {e}")

    def _stock_out(self):
        try:
            product_id = input("请输入商品编号: ").strip()
            product = self.service.get_product_by_id(product_id)
            if not product:
                print(f"商品编号 {product_id} 不存在")
                return
            
            print(f"当前商品: {product.name}，当前库存: {product.quantity}")
            
            quantity = int(input("请输入出库数量: ").strip())
            price = float(input("请输入出库单价: ").strip())
            remark = input("请输入备注（可选）: ").strip()
            
            self.service.stock_out(product_id, quantity, price, remark if remark else None)
            print(f"出库成功！当前库存: {product.quantity - quantity}")
        except ValueError as e:
            print(f"错误: {e}")
        except Exception as e:
            print(f"出库失败: {e}")

    def _query_inventory(self):
        print("\n" + "-"*40)
        print("        库存查询")
        print("-")
        print("1. 查询所有商品库存")
        print("2. 按商品编号查询")
        print("3. 按分类查询")
        print("4. 库存汇总")
        print("5. 返回主菜单")
        print("-")
        
        choice = input("请输入操作编号: ").strip()
        
        if choice == '1':
            self._list_all_products()
        elif choice == '2':
            product_id = input("请输入商品编号: ").strip()
            product = self.service.get_product_by_id(product_id)
            if product:
                print(f"\n商品编号: {product.product_id}")
                print(f"商品名称: {product.name}")
                print(f"分类: {product.category}")
                print(f"库存数量: {product.quantity}")
                print(f"安全库存: {product.safety_stock}")
                print(f"单价: {product.unit_price:.2f}")
            else:
                print(f"商品编号 {product_id} 不存在")
        elif choice == '3':
            categories = self.service.get_categories()
            if not categories:
                print("暂无商品分类")
                return
            
            print("可用分类:")
            for i, cat in enumerate(categories, 1):
                print(f"{i}. {cat}")
            
            try:
                idx = int(input("请选择分类编号: ").strip()) - 1
                if 0 <= idx < len(categories):
                    category = categories[idx]
                    products = self.service.get_products_by_category(category)
                    if products:
                        print(f"\n分类 [{category}] 的商品:")
                        print(f"{'编号':<12} {'名称':<20} {'库存':<8} {'单价':<10}")
                        print("-"*50)
                        for p in products:
                            print(f"{p.product_id:<12} {p.name:<20} {p.quantity:<8} {p.unit_price:<10.2f}")
                    else:
                        print(f"分类 [{category}] 暂无商品")
                else:
                    print("无效的分类编号")
            except ValueError:
                print("请输入有效的数字")
        elif choice == '4':
            total_value, total_quantity = self.service.get_inventory_value()
            print(f"\n库存汇总:")
            print(f"商品种类: {len(self.service.get_all_products())} 种")
            print(f"总库存数量: {total_quantity}")
            print(f"库存总价值: {total_value:.2f}")

    def _low_stock_alert(self):
        low_stock_products = self.service.get_low_stock_products()
        if not low_stock_products:
            print("\n库存预警: 暂无低于安全库存的商品")
            return
        
        print("\n" + "-"*70)
        print("                 库存预警")
        print("-"*70)
        print(f"{'编号':<12} {'名称':<20} {'分类':<10} {'当前库存':<10} {'安全库存':<10}")
        print("-"*70)
        for p in low_stock_products:
            print(f"{p.product_id:<12} {p.name:<20} {p.category:<10} {p.quantity:<10} {p.safety_stock:<10}")
        print("-"*70)

    def _view_records(self):
        print("\n" + "-"*40)
        print("        流水记录查询")
        print("-")
        print("1. 查询所有记录")
        print("2. 按商品编号查询")
        print("3. 返回主菜单")
        print("-")
        
        choice = input("请输入操作编号: ").strip()
        
        if choice == '1':
            records = self.service.get_all_records()
            self._print_records(records)
        elif choice == '2':
            product_id = input("请输入商品编号: ").strip()
            records = self.service.get_records_by_product_id(product_id)
            self._print_records(records)
        elif choice != '3':
            print("无效的选择")

    def _print_records(self, records):
        if not records:
            print("暂无记录")
            return
        
        print("\n" + "-"*90)
        print(f"{'记录ID':<36} {'商品编号':<12} {'类型':<6} {'数量':<8} {'单价':<10} {'日期':<20}")
        print("-"*90)
        for r in records:
            print(f"{r.record_id:<36} {r.product_id:<12} {r.transaction_type:<6} {r.quantity:<8} {r.price:<10.2f} {r.date:<20}")
            if r.remark:
                print(f"{' ':<36} {' ':<12} {' ':<6} {' ':<8} {' ':<10} 备注: {r.remark}")
        print("-"*90)