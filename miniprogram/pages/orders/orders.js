const app = getApp();
const api = require('../../utils/api.js');

Page({
  data: {
    orders: [],
    tabs: [
      { id: -1, name: '全部' },
      { id: 0, name: '待付款' },
      { id: 1, name: '待接单' },
      { id: 2, name: '制作中' },
      { id: 3, name: '待取餐' },
      { id: 4, name: '已完成' },
      { id: 5, name: '已取消' }
    ],
    activeTab: -1
  },

  onShow() {
    this.loadOrders();
  },

  onPullDownRefresh() {
    this.loadOrders();
    wx.stopPullDownRefresh();
  },

  loadOrders() {
    const userInfo = app.globalData.userInfo;
    if (!userInfo) {
      wx.showToast({ title: '请先登录', icon: 'none' });
      return;
    }

    let url = '/orders/?user_id=' + userInfo.id;
    if (this.data.activeTab >= 0) {
      url += '&status=' + this.data.activeTab;
    }

    api.getOrders(userInfo.id).then(res => {
      let orders = res;
      if (this.data.activeTab >= 0) {
        orders = orders.filter(o => o.status === this.data.activeTab);
      }
      this.setData({ orders });
    }).catch(err => {
      console.error('加载订单失败', err);
      this.loadMockOrders();
    });
  },

  loadMockOrders() {
    const mockOrders = [
      {
        id: 1,
        order_no: 'ORD202401010001',
        total_amount: 108.00,
        status: 1,
        status_text: '待接单',
        created_at: '2024-01-01 12:30:00',
        items: [
          { dish: { name: '招牌红烧肉', price: 38.00, image: '' }, quantity: 2, price: 38.00 },
          { dish: { name: '宫保鸡丁', price: 32.00, image: '' }, quantity: 1, price: 32.00 }
        ]
      },
      {
        id: 2,
        order_no: 'ORD202401010002',
        total_amount: 50.00,
        status: 4,
        status_text: '已完成',
        created_at: '2024-01-01 10:30:00',
        items: [
          { dish: { name: '麻婆豆腐', price: 22.00, image: '' }, quantity: 1, price: 22.00 },
          { dish: { name: '番茄炒蛋', price: 18.00, image: '' }, quantity: 1, price: 18.00 },
          { dish: { name: '紫菜蛋花汤', price: 8.00, image: '' }, quantity: 1, price: 8.00 }
        ]
      }
    ];
    let orders = mockOrders;
    if (this.data.activeTab >= 0) {
      orders = orders.filter(o => o.status === this.data.activeTab);
    }
    this.setData({ orders });
  },

  switchTab(e) {
    const id = e.currentTarget.dataset.id;
    this.setData({ activeTab: id });
    this.loadOrders();
  },

  cancelOrder(e) {
    const id = e.currentTarget.dataset.id;
    wx.showModal({
      title: '提示',
      content: '确定要取消这个订单吗？',
      success: (res) => {
        if (res.confirm) {
          api.updateOrderStatus(id, { status: 5 }).then(() => {
            wx.showToast({ title: '已取消', icon: 'success' });
            this.loadOrders();
          }).catch(err => {
            console.error('取消订单失败', err);
          });
        }
      }
    });
  },

  confirmOrder(e) {
    const id = e.currentTarget.dataset.id;
    wx.showModal({
      title: '提示',
      content: '确定已收到餐品吗？',
      success: (res) => {
        if (res.confirm) {
          api.updateOrderStatus(id, { status: 4 }).then(() => {
            wx.showToast({ title: '已确认', icon: 'success' });
            this.loadOrders();
          }).catch(err => {
            console.error('确认订单失败', err);
          });
        }
      }
    });
  },

  viewOrderDetail(e) {
    const id = e.currentTarget.dataset.id;
    wx.showToast({ title: '订单详情', icon: 'none' });
  },

  goToIndex() {
    wx.switchTab({
      url: '/pages/index/index'
    });
  }
});
