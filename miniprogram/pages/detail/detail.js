const app = getApp();
const api = require('../../utils/api.js');

Page({
  data: {
    dish: null,
    quantity: 1,
    cartCount: 0
  },

  onLoad(options) {
    const id = options.id;
    this.loadDishDetail(id);
  },

  onShow() {
    this.updateCartCount();
  },

  loadDishDetail(id) {
    api.getDishDetail(id).then(res => {
      this.setData({ dish: res });
    }).catch(err => {
      console.error('加载菜品详情失败', err);
      this.setData({
        dish: {
          id: id,
          name: '招牌红烧肉',
          price: 38.00,
          image: '',
          description: '精选五花肉，慢火炖煮2小时，肥而不腻，入口即化，配米饭绝佳。',
          category_name: '经典主食'
        }
      });
    });
  },

  decrease() {
    if (this.data.quantity > 1) {
      this.setData({ quantity: this.data.quantity - 1 });
    }
  },

  increase() {
    this.setData({ quantity: this.data.quantity + 1 });
  },

  addToCart() {
    const userInfo = app.globalData.userInfo;
    if (!userInfo) {
      wx.showToast({ title: '请先登录', icon: 'none' });
      return;
    }

    api.addToCart({
      user_id: userInfo.id,
      dish_id: this.data.dish.id,
      quantity: this.data.quantity
    }).then(res => {
      wx.showToast({ title: '已加入购物车', icon: 'success' });
      this.setData({ quantity: 1 });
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
