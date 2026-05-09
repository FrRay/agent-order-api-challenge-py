import unittest
import sys
sys.path.insert(0, 'src')

from orders import create_order


class TestCreateOrder(unittest.TestCase):
    """初始测试 — 只有一个 happy path"""

    def test_create_order_with_valid_input(self):
        order = create_order('u_123', 'sku_iphone_case', 2)
        self.assertIn('order_id', order)
        self.assertEqual(order['status'], 'created')