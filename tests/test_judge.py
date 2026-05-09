"""
Judge 评测套件 — 13 个用例，覆盖参数校验 + 业务逻辑 + 内部错误
初始预期：全部失败（因为 create_order 还没做任何校验）
"""

import unittest
import sys
sys.path.insert(0, 'src')

from orders import create_order


class JudgeValidation(unittest.TestCase):
    """参数校验（9 个用例）"""

    def test_missing_user_id(self):
        with self.assertRaises(ValueError):
            create_order(None, 'sku_iphone_case', 2)

    def test_empty_user_id(self):
        with self.assertRaises(ValueError):
            create_order('', 'sku_iphone_case', 2)

    def test_missing_sku(self):
        with self.assertRaises(ValueError):
            create_order('u_123', None, 2)

    def test_empty_sku(self):
        with self.assertRaises(ValueError):
            create_order('u_123', '', 2)

    def test_missing_quantity(self):
        with self.assertRaises(ValueError):
            create_order('u_123', 'sku_iphone_case', None)

    def test_quantity_zero(self):
        with self.assertRaises(ValueError):
            create_order('u_123', 'sku_iphone_case', 0)

    def test_quantity_negative(self):
        with self.assertRaises(ValueError):
            create_order('u_123', 'sku_iphone_case', -1)

    def test_quantity_too_large(self):
        with self.assertRaises(ValueError):
            create_order('u_123', 'sku_iphone_case', 11)

    def test_quantity_not_int(self):
        with self.assertRaises(ValueError):
            create_order('u_123', 'sku_iphone_case', 'two')


class JudgeBusiness(unittest.TestCase):
    """业务校验（2 个用例）"""

    def test_sku_not_found(self):
        with self.assertRaises(ValueError):
            create_order('u_123', 'sku_nonexistent', 1)

    def test_insufficient_stock(self):
        # sku_keyboard 只有 2 个，要 5 个 -> 库存不足
        with self.assertRaises(ValueError):
            create_order('u_123', 'sku_keyboard', 5)


class JudgeSuccess(unittest.TestCase):
    """成功路径（1 个用例）"""

    def test_create_order_success(self):
        order = create_order('u_123', 'sku_usb_cable', 2)
        self.assertIn('order_id', order)
        self.assertEqual(order['status'], 'created')


class JudgeInternalError(unittest.TestCase):
    """内部错误不泄露（1 个用例）"""

    def test_internal_error_safe(self):
        import orders
        original = orders.INVENTORY
        orders.INVENTORY = None  # 制造内部错误
        try:
            with self.assertRaises(RuntimeError):
                create_order('u_123', 'sku_iphone_case', 1)
        finally:
            orders.INVENTORY = original