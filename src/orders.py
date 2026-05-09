"""
订单创建模块 —— 故意脆弱的实现

create_order() 目前不做任何校验，什么输入都接受。
"""

# 模拟库存数据库
INVENTORY = {
    'sku_iphone_case':  {'name': 'iPhone Case',        'stock': 5,   'price': 29.99},
    'sku_usb_cable':    {'name': 'USB-C Cable',         'stock': 100, 'price': 12.99},
    'sku_keyboard':     {'name': 'Mechanical Keyboard', 'stock': 2,   'price': 149.99},
}

_next_id = 0


def create_order(user_id, sku, quantity):
    """创建订单。注意：目前没有做任何输入校验。"""
    global _next_id
    _next_id += 1
    return {
        'order_id': f'ord_{_next_id}',
        'user_id': user_id,
        'sku': sku,
        'quantity': quantity,
        'status': 'created',
    }