import requests
import json

print('=' * 60)
print('            在线点餐系统 - API接口测试')
print('=' * 60)

base_url = 'http://localhost:8000/api'

def test_api(name, method, url, data=None):
    print(f'\n【{name}】')
    print(f'  {method} {base_url}{url}')
    try:
        if method == 'GET':
            res = requests.get(base_url + url, params=data)
        else:
            res = requests.post(base_url + url, json=data)
        print(f'  状态码: {res.status_code}')
        if res.status_code >= 200 and res.status_code < 300:
            result = res.json()
            print(f'  返回数据:')
            print(json.dumps(result, indent=2, ensure_ascii=False)[:500] + '...' if len(json.dumps(result)) > 500 else json.dumps(result, indent=2, ensure_ascii=False))
            return result
        else:
            print(f'  错误: {res.text}')
            return None
    except Exception as e:
        print(f'  异常: {e}')
        return None

# 1. 测试用户登录
print('\n' + '=' * 60)
print('1. 用户模块测试')
print('=' * 60)

user_data = test_api(
    '用户登录/注册',
    'POST',
    '/users/login/',
    {'openid': 'test_openid_001', 'nickname': '测试用户', 'avatar': ''}
)
user_id = user_data['id'] if user_data else 1

# 2. 测试分类接口
print('\n' + '=' * 60)
print('2. 分类模块测试')
print('=' * 60)

test_api('获取所有分类', 'GET', '/categories/')
test_api('获取分类及菜品', 'GET', '/categories/list_with_dishes/')

# 3. 测试菜品接口
print('\n' + '=' * 60)
print('3. 菜品模块测试')
print('=' * 60)

dishes = test_api('获取所有菜品', 'GET', '/dishes/')
if dishes:
    dish_id = dishes[0]['id']
    test_api('获取菜品详情', 'GET', f'/dishes/{dish_id}/')
test_api('获取上架菜品', 'GET', '/dishes/?on_sale=1')
test_api('获取热销菜品', 'GET', '/dishes/?hot=1')

# 4. 测试购物车接口
print('\n' + '=' * 60)
print('4. 购物车模块测试')
print('=' * 60)

if dishes and user_id:
    test_api(
        '添加到购物车',
        'POST',
        '/carts/',
        {'user_id': user_id, 'dish_id': dishes[0]['id'], 'quantity': 2}
    )
    test_api(
        '添加第二个菜品',
        'POST',
        '/carts/',
        {'user_id': user_id, 'dish_id': dishes[1]['id'], 'quantity': 1}
    )

cart = test_api('获取购物车', 'GET', f'/carts/?user_id={user_id}')
if cart and len(cart) > 0:
    test_api(
        '更新购物车数量',
        'POST',
        '/carts/update_quantity/',
        {'cart_id': cart[0]['id'], 'quantity': 3}
    )

# 5. 测试订单接口
print('\n' + '=' * 60)
print('5. 订单模块测试')
print('=' * 60)

order = test_api(
    '创建订单',
    'POST',
    '/orders/create_order/',
    {'user_id': user_id, 'remark': '少放辣，谢谢'}
)

test_api('获取订单列表', 'GET', f'/orders/?user_id={user_id}')

if order:
    test_api(
        '更新订单状态',
        'POST',
        f'/orders/{order["id"]}/update_status/',
        {'status': 2}
    )

print('\n' + '=' * 60)
print('API测试完成！')
print('=' * 60)
