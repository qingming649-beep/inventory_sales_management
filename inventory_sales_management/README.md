# 库存进销存管理系统

一个小型的库存进销存管理系统，支持命令行操作，数据使用 JSON 文件持久化存储。

## 功能特性

- 商品档案管理（添加、修改、删除、查询）
- 入库管理
- 出库管理
- 库存查询
- 库存预警
- 流水记录查询

## 项目结构

```
inventory_sales_management/
├── main.py                    # 主入口 - 启动命令行界面
├── test_service.py            # Service 层测试脚本
├── README.md                  # 项目说明文档
├── data/                      # 数据文件目录（正式数据）
│   ├── products.json          # 商品数据
│   └── records.json           # 出入库流水记录
└── src/
    ├── models/
    │   └── product.py         # 数据模型（Product、InventoryRecord）
    ├── dao/
    │   └── product_dao.py     # 数据访问层（JSON 持久化）
    ├── services/
    │   └── inventory_service.py  # 业务逻辑层
    └── cli/
        └── menu.py            # 命令行界面
```

## 商品字段说明

| 字段 | 说明 |
|------|------|
| product_id | 商品编号（唯一标识） |
| name | 商品名称 |
| category | 商品分类 |
| quantity | 库存数量 |
| safety_stock | 安全库存（低于此值时会预警） |
| unit_price | 单价 |

## 运行方式

### 1. 启动命令行界面

```bash
python main.py
```

### 2. 运行测试脚本（自动化测试 Service 层）

```bash
python test_service.py
```

测试脚本使用独立的临时数据目录（`test_data_temp/`），不会读写正式数据目录（`data/`）。测试结束后会自动清理临时数据。

## 数据文件

数据文件存储在 `data/` 目录下：

- `products.json`: 商品档案数据
- `records.json`: 出入库流水记录

系统启动时会自动创建这些文件（如果不存在）。

## 分层架构

- **Model 层**: 定义数据结构（Product、InventoryRecord）
- **DAO 层**: 处理数据持久化（目前使用 JSON，可后续扩展为数据库）
- **Service 层**: 封装核心业务逻辑
- **CLI 层**: 提供命令行交互界面

## 后续扩展计划

- 销售统计
- 利润计算
- Web 页面界面
