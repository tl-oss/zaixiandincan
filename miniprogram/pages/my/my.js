const app = getApp();
const api = require('../../utils/api.js');

Page({
  data: {
    userInfo: null,
    orderStats: [
      { status: 0, name: '待付款', icon: '💳' },
      { status: 1, name: '待接单', icon: '📋' },
      { status: 2, name: '制作中', icon: '👨‍🍳' },
      { status: 3, name: '待取餐', icon: '🍱' },
      { status: 4, name: '已完成', icon: '✅' }
    ],
    menuList: [
      { icon: '📦', name: '全部订单', path: '/pages/orders/orders' },
      { icon: '📞', name: '联系客服', action: 'contact' },
      { icon: '⚙️', name: '关于我们', action: 'about' }
    ]
  },

  onShow() {
    const userInfo = app.globalData.userInfo || wx.getStorageSync('userInfo');
    if (userInfo) {
      this.setData({ userInfo });
    }
  },

  goToOrders(e) {
    const status = e.currentTarget.dataset.status;
    wx.navigateTo({
      url: '/pages/orders/orders?status=' + status
    });
  },

  goToAllOrders() {
    wx.switchTab({
      url: '/pages/orders/orders'
    });
  },

  handleMenu(e) {
    const action = e.currentTarget.dataset.action;
    const path = e.currentTarget.dataset.path;

    if (path) {
      wx.navigateTo({ url: path });
      return;
    }

    switch (action) {
      case 'contact':
        wx.showModal({
          title: '联系客服',
          content: '客服电话：400-888-8888\n营业时间：09:00 - 22:00',
          showCancel: false
        });
        break;
      case 'about':
        wx.showModal({
          title: '关于我们',
          content: '在线点餐系统 v1.0\n毕业设计项目\n技术栈：Django + 微信小程序',
          showCancel: false
        });
        break;
    }
  },

  editProfile() {
    wx.showToast({ title: '编辑资料', icon: 'none' });
  },

  logout() {
    wx.showModal({
      title: '提示',
      content: '确定要退出登录吗？',
      success: (res) => {
        if (res.confirm) {
          wx.removeStorageSync('userInfo');
          app.globalData.userInfo = null;
          this.setData({ userInfo: null });
          wx.showToast({ title: '已退出登录', icon: 'success' });
        }
      }
    });
  }
});
