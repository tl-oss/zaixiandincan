import os
import django
import urllib.request

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ordering_system.settings')
django.setup()

from api.models import Category, Dish

def download_image(url, save_path):
    try:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        urllib.request.urlretrieve(url, save_path)
        return True
    except Exception as e:
        print(f"下载图片失败: {e}")
        return False

def init_data():
    print("开始初始化数据...")

    categories_data = [
        {'name': '热销推荐', 'sort': 0},
        {'name': '经典主食', 'sort': 1},
        {'name': '美味小吃', 'sort': 2},
        {'name': '汤品炖品', 'sort': 3},
        {'name': '饮品甜点', 'sort': 4},
    ]

    categories = {}
    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(
            name=cat_data['name'],
            defaults={'sort': cat_data['sort']}
        )
        categories[cat_data['name']] = category
        print(f"分类: {category.name} {'(创建)' if created else '(已存在)'}")

    dishes_data = [
        {
            'name': '招牌红烧肉',
            'description': '精选五花肉，慢火炖煮2小时，肥而不腻，入口即化，配米饭绝佳。',
            'price': 38.00,
            'category': '经典主食',
            'is_hot': True,
            'image_url': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=chinese%20braised%20pork%20belly%20hongshao%20rou%20food%20photography&image_size=square'
        },
        {
            'name': '宫保鸡丁',
            'description': '经典川菜，花生香脆，鸡肉嫩滑，微辣开胃。',
            'price': 32.00,
            'category': '经典主食',
            'is_hot': True,
            'image_url': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=kung%20pao%20chicken%20chinese%20food%20photography&image_size=square'
        },
        {
            'name': '麻婆豆腐',
            'description': '麻辣鲜香，豆腐嫩滑，正宗川味。',
            'price': 22.00,
            'category': '经典主食',
            'is_hot': False,
            'image_url': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=mapo%20tofu%20chinese%20food%20photography&image_size=square'
        },
        {
            'name': '番茄炒蛋',
            'description': '家常经典，酸甜可口，营养丰富。',
            'price': 18.00,
            'category': '经典主食',
            'is_hot': False,
            'image_url': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=tomato%20egg%20stir%20fry%20chinese%20food%20photography&image_size=square'
        },
        {
            'name': '香煎锅贴',
            'description': '外皮酥脆，内馅多汁，猪肉白菜馅。',
            'price': 16.00,
            'category': '美味小吃',
            'is_hot': True,
            'image_url': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=pan%20fried%20dumplings%20guotie%20chinese%20food%20photography&image_size=square'
        },
        {
            'name': '葱油饼',
            'description': '外酥里嫩，葱香四溢，现做现卖。',
            'price': 10.00,
            'category': '美味小吃',
            'is_hot': False,
            'image_url': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=scallion%20pancake%20chinese%20food%20photography&image_size=square'
        },
        {
            'name': '酸辣汤',
            'description': '酸辣开胃，料足味美，暖身首选。',
            'price': 12.00,
            'category': '汤品炖品',
            'is_hot': False,
            'image_url': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=hot%20and%20sour%20soup%20chinese%20food%20photography&image_size=square'
        },
        {
            'name': '紫菜蛋花汤',
            'description': '清淡鲜美，营养均衡，老少皆宜。',
            'price': 8.00,
            'category': '汤品炖品',
            'is_hot': False,
            'image_url': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=seaweed%20egg%20soup%20chinese%20food%20photography&image_size=square'
        },
        {
            'name': '珍珠奶茶',
            'description': '香浓奶茶，Q弹珍珠，经典口味。',
            'price': 15.00,
            'category': '饮品甜点',
            'is_hot': True,
            'image_url': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=bubble%20tea%20pearl%20milk%20tea%20drink%20photography&image_size=square'
        },
        {
            'name': '芒果布丁',
            'description': '新鲜芒果制作，口感丝滑，香甜可口。',
            'price': 12.00,
            'category': '饮品甜点',
            'is_hot': False,
            'image_url': 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=mango%20pudding%20dessert%20food%20photography&image_size=square'
        },
    ]

    media_dir = os.path.join(os.path.dirname(__file__), 'media', 'dishes')
    os.makedirs(media_dir, exist_ok=True)

    for dish_data in dishes_data:
        category = categories[dish_data['category']]
        dish, created = Dish.objects.get_or_create(
            name=dish_data['name'],
            defaults={
                'description': dish_data['description'],
                'price': dish_data['price'],
                'category': category,
                'is_hot': dish_data['is_hot'],
                'is_on_sale': True,
            }
        )

        if created and not dish.image:
            image_filename = f"{dish.id}_{dish.name.replace(' ', '_')}.jpg"
            image_path = os.path.join(media_dir, image_filename)
            print(f"下载图片: {dish.name}...")
            if download_image(dish_data['image_url'], image_path):
                dish.image = f"dishes/{image_filename}"
                dish.save()
                print(f"  图片保存成功")

        print(f"菜品: {dish.name} {'(创建)' if created else '(已存在)'}")

    print("\n数据初始化完成！")
    print(f"共创建 {Category.objects.count()} 个分类")
    print(f"共创建 {Dish.objects.count()} 道菜品")

if __name__ == '__main__':
    init_data()
