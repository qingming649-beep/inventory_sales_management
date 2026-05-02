from src.services.inventory_service import InventoryService
import os
import shutil
import tempfile

TEST_DATA_DIR = 'test_data_temp'

def print_separator(title):
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)

def print_products(products):
    print(f"\n{'编号':<12} {'名称':<20} {'分类':<10} {'库存':<8} {'安全库存':<8} {'单价':<10}")
    print("-"*70)
    for p in products:
        print(f"{p.product_id:<12} {p.name:<20} {p.category:<10} {p.quantity:<8} {p.safety_stock:<8} {p.unit_price:<10.2f}")
    print("-"*70)

def print_records(records):
    print(f"\n{'记录ID':<15} {'商品编号':<12} {'类型':<6} {'数量':<8} {'单价':<10} {'日期':<20}")
    print("-"*90)
    for r in records:
        print(f"{r.record_id[:12]:<15} {r.product_id:<12} {r.transaction_type:<6} {r.quantity:<8} {r.price:<10.2f} {r.date:<20}")
    print("-"*90)

def test_add_product(service):
    """测试 1: 添加商品"""
    print_separator("测试 1: 新增商品")
    try:
        service.add_product("P001", "苹果", "水果", 50, 20, 5.5)
        service.add_product("P002", "香蕉", "水果", 30, 15, 3.0)
        service.add_product("P003", "牛奶", "饮品", 10, 50, 8.0)
        service.add_product("P004", "面包", "食品", 0, 10, 6.0)
        products = service.get_all_products()
        
        if len(products) == 4:
            print("✓ [新增商品] 通过 - 成功添加 4 个商品")
            print_products(products)
            return True
        else:
            print(f"✗ [新增商品] 失败 - 预期 4 个商品，实际 {len(products)} 个")
            return False
    except Exception as e:
        print(f"✗ [新增商品] 失败: {e}")
        return False

def test_stock_in(service):
    """测试 2: 入库操作"""
    print_separator("测试 2: 入库操作")
    try:
        initial_products = service.get_all_products()
        initial_stock = {p.product_id: p.quantity for p in initial_products}
        
        service.stock_in("P001", 20, 5.5, "供应商A供货")
        service.stock_in("P002", 50, 3.0, "供应商B供货")
        service.stock_in("P003", 100, 8.0, "批量进货")
        service.stock_in("P004", 5, 6.0, "补充库存")
        
        products = service.get_all_products()
        
        expected_stock = {
            "P001": initial_stock["P001"] + 20,
            "P002": initial_stock["P002"] + 50,
            "P003": initial_stock["P003"] + 100,
            "P004": initial_stock["P004"] + 5
        }
        
        all_correct = True
        for p in products:
            if p.quantity != expected_stock[p.product_id]:
                all_correct = False
                break
        
        if all_correct:
            print("✓ [入库操作] 通过 - 库存更新正确")
            print_products(products)
            return True
        else:
            print("✗ [入库操作] 失败 - 库存更新不正确")
            print_products(products)
            return False
    except Exception as e:
        print(f"✗ [入库操作] 失败: {e}")
        return False

def test_stock_out(service):
    """测试 3: 出库操作"""
    print_separator("测试 3: 出库操作")
    try:
        initial_products = service.get_all_products()
        initial_stock = {p.product_id: p.quantity for p in initial_products}
        
        service.stock_out("P001", 40, 6.0, "销售给客户")
        service.stock_out("P002", 60, 3.5, "销售给客户")
        service.stock_out("P004", 3, 7.0, "内部领用")
        
        products = service.get_all_products()
        
        expected_stock = {
            "P001": initial_stock["P001"] - 40,
            "P002": initial_stock["P002"] - 60,
            "P003": initial_stock["P003"],
            "P004": initial_stock["P004"] - 3
        }
        
        all_correct = True
        for p in products:
            if p.quantity != expected_stock[p.product_id]:
                all_correct = False
                break
        
        if all_correct:
            print("✓ [出库操作] 通过 - 库存更新正确")
            print_products(products)
            return True
        else:
            print("✗ [出库操作] 失败 - 库存更新不正确")
            print_products(products)
            return False
    except Exception as e:
        print(f"✗ [出库操作] 失败: {e}")
        return False

def test_low_stock_alert(service):
    """测试 4: 库存预警"""
    print_separator("测试 4: 库存预警")
    low_stock = service.get_low_stock_products()
    low_stock_ids = [p.product_id for p in low_stock]
    
    if "P004" in low_stock_ids and len(low_stock) == 1:
        print("✓ [库存预警] 通过 - 正确识别低于安全库存的商品（P004 面包）")
        print_products(low_stock)
        return True
    else:
        print(f"✗ [库存预警] 失败 - 预期预警商品为 ['P004']，实际为 {low_stock_ids}")
        return False

def test_query_records(service):
    """测试 5: 流水记录查询"""
    print_separator("测试 5: 流水记录查询")
    all_records = service.get_all_records()
    p001_records = service.get_records_by_product_id("P001")
    
    if len(all_records) == 7:
        print("✓ [流水记录查询] 通过 - 正确获取所有 7 条流水记录")
        print_records(all_records)
        
        if len(p001_records) == 2:
            print("\n✓ [流水记录查询] 通过 - 正确获取 P001 的 2 条流水记录")
            print_records(p001_records)
            return True
        else:
            print(f"\n✗ [流水记录查询] 失败 - P001 预期 2 条记录，实际 {len(p001_records)} 条")
            return False
    else:
        print(f"✗ [流水记录查询] 失败 - 预期 7 条记录，实际 {len(all_records)} 条")
        return False

def test_inventory_query(service):
    """测试 6: 库存查询"""
    print_separator("测试 6: 库存查询")
    
    all_products = service.get_all_products()
    if len(all_products) != 4:
        print(f"✗ [库存查询] 失败 - 预期 4 个商品，实际 {len(all_products)} 个")
        return False
    
    fruit_products = service.get_products_by_category("水果")
    if len(fruit_products) != 2:
        print(f"✗ [库存查询] 失败 - 水果分类预期 2 个商品，实际 {len(fruit_products)} 个")
        return False
    
    total_value, total_quantity = service.get_inventory_value()
    
    print("✓ [库存查询] 通过")
    print_products(all_products)
    
    print("\n水果分类商品:")
    print_products(fruit_products)
    
    print(f"\n库存汇总:")
    print(f"总库存数量: {total_quantity}")
    print(f"库存总价值: {total_value:.2f}")
    
    return True

def cleanup_temp_data():
    """清理临时测试数据"""
    if os.path.exists(TEST_DATA_DIR):
        shutil.rmtree(TEST_DATA_DIR)
        print(f"\n✓ 已清理临时测试数据目录: {TEST_DATA_DIR}")

def run_all_tests():
    print("="*70)
    print("           库存进销存管理系统 - Service 层测试")
    print("="*70)
    
    cleanup_temp_data()
    
    tests = [
        ("新增商品", test_add_product),
        ("入库操作", test_stock_in),
        ("出库操作", test_stock_out),
        ("库存预警", test_low_stock_alert),
        ("流水查询", test_query_records),
        ("库存查询", test_inventory_query)
    ]
    
    results = []
    try:
        service = InventoryService(TEST_DATA_DIR)
        
        for test_name, test_func in tests:
            result = test_func(service)
            results.append((test_name, result))
        
        print_separator("测试总结")
        passed = sum(1 for _, result in results if result)
        total = len(results)
        print(f"测试完成: {passed}/{total} 通过")
        
        print("\n各测试项结果:")
        for test_name, result in results:
            status = "✓ 通过" if result else "✗ 失败"
            print(f"  [{test_name}]: {status}")
        
        if all(result for _, result in results):
            print("\n✓ 所有测试通过！")
        else:
            print("\n✗ 部分测试失败")
            
    except Exception as e:
        print(f"\n✗ 测试过程发生异常: {e}")
    finally:
        cleanup_temp_data()

if __name__ == '__main__':
    run_all_tests()
