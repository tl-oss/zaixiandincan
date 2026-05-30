const app = getApp();
const api = require('../../utils/api.js');

Page({
  data: {
    totalPrice: 0,
    totalCount: 0,
    remark: '',
    cartList: [],
    submitting: false
  },

  onLoad(options) {
    this.setData({
      totalPrice: options.total,
      totalCount: options.count
    });
    this.loadCart();
  },

  loadCart() {
    const userInfo = app.globalData.userInfo;
    if (!userInfo) return;

    api.getCart(userInfo.id).then(res => {
      this.setData({ cartList: res });
    }).catch(err => {
      console.error('加载购物车失败', err);
    });
  },

  onRemarkInput(e) {
    this.setData({ remark: e.detail.value });
  },

  submitOrder() {
    if (this.data.submitting) return;

    const userInfo = app.globalData.userInfo;
    if (!userInfo) {
      wx.showToast({ title: '请先登录', icon: 'none' });
      return;
    }

    this.setData({ submitting: true });

    api.createOrder({
      user_id: userInfo.id,
      remark: this.data.remark
    }).then(res => {
      wx.showToast({
        title: '下单成功',
        icon: 'success',
        duration: 2000
      });
      setTimeout(() => {
        wx.redirectTo({
          url: '/pages/orders/orders'
        });
      }, 2000);
    }).catch(err => {
      console.error('下单失败', err);
      wx.showToast({ title: '下单失败', icon: 'none' });
      this.setData({ submitting: false });
    });
  }
});
