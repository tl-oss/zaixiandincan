const app = getApp();
const api = require('../../utils/api.js');

Page({
  data: {
    categories: [],
    currentCategory: 0,
    dishes: [],
    allDishes: [],
    cartCount: 0,
    hotDishes: []
  },

  onLoad() {
    this.loadData();
  },

  onShow() {
    this.updateCartCount();
  },

  loadData() {
    api.getCategories().then(res => {
      if (res && res.length > 0) {
        this.setData({
          categories: res
        });
        if (res[this.data.currentCategory]) {
          this.setData({
            dishes: res[this.data.currentCategory].dishes
          });
        }
        let allDishes = [];
        let hotDishes = [];
        res.forEach(cat => {
          allDishes = allDishes.concat(cat.dishes);
          cat.dishes.forEach(dish => {
            if (dish.is_hot) {
              hotDishes.push(dish);
            }
          });
        });
        this.setData({
          allDishes: allDishes,
          hotDishes: hotDishes
        });
      }
    }).catch(err => {
      console.error('加载数据失败', err);
      this.loadMockData();
    });
  },

  loadMockData() {
    const mockCategories = [
      {
        id: 1,
        name: '热销推荐',
        sort: 0,
        dishes: [
          { id: 1, name: '招牌红烧肉', price: 38.00, image: '', description: '精选五花肉，慢火炖煮2小时', is_hot: true },
          { id: 2, name: '宫保鸡丁', price: 32.00, image: '', description: '经典川菜，花生香脆', is_hot: true },
        ]
      },
      {
        id: 2,
        name: '经典主食',
        sort: 1,
        dishes: [
          { id: 3, name: '麻婆豆腐', price: 22.00, image: '', description: '麻辣鲜香，豆腐嫩滑', is_hot: false },
          { id: 4, name: '番茄炒蛋', price: 18.00, image: '', description: '家常经典，酸甜可口', is_hot: false },
        ]
      }
    ];
    this.setData({
      categories: mockCategories,
      dishes: mockCategories[0].dishes
    });
  },

  switchCategory(e) {
    const index = e.currentTarget.dataset.index;
    this.setData({
      currentCategory: index,
      dishes: this.data.categories[index].dishes
    });
  },

  goToDetail(e) {
    const id = e.currentTarget.dataset.id;
    wx.navigateTo({
      url: '/pages/detail/detail?id=' + id
    });
  },

  addToCart(e) {
    const dishId = e.currentTarget.dataset.id;
    const userInfo = app.globalData.userInfo;
    if (!userInfo) {
      wx.showToast({ title: '请先登录', icon: 'none' });
      return;
    }

    api.addToCart({
      user_id: userInfo.id,
      dish_id: dishId,
      quantity: 1
    }).then(res => {
      wx.showToast({ title: '已加入购物车', icon: 'success' });
      this.updateCartCount();
    }).catch(err => {
      console.error('加入购物车失败', err);
      wx.showToast({ title: '加入购物车失败', icon: 'none' });
    });
  },

  updateCartCount() {
    const userInfo = app.globalData.userInfo;
    if (!userInfo) return;

    api.getCart(userInfo.id).then(res => {
      let count = 0;
      res.forEach(item => {
        count += item.quantity;
      });
      this.setData({ cartCount: count });
      app.globalData.cartCount = count;
    }).catch(err => {
      console.error('获取购物车失败', err);
    });
  },

  goToCart() {
    wx.navigateTo({
      url: '/pages/cart/cart'
    });
  }
});
