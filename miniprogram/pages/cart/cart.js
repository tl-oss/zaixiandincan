const app = getApp();
const api = require('../../utils/api.js');

Page({
  data: {
    cartList: [],
    selectedAll: true,
    totalPrice: 0,
    totalCount: 0
  },

  onShow() {
    this.loadCart();
  },

  loadCart() {
    const userInfo = app.globalData.userInfo;
    if (!userInfo) {
      wx.showToast({ title: '请先登录', icon: 'none' });
      return;
    }

    api.getCart(userInfo.id).then(res => {
      const cartList = res.map(item => ({
        ...item,
        selected: true
      }));
      this.setData({ cartList });
      this.calculateTotal();
    }).catch(err => {
      console.error('加载购物车失败', err);
      this.loadMockCart();
    });
  },

  loadMockCart() {
    const mockCart = [
      {
        id: 1,
        dish: { id: 1, name: '招牌红烧肉', price: 38.00, image: '' },
        quantity: 2,
        selected: true
      },
      {
        id: 2,
        dish: { id: 2, name: '宫保鸡丁', price: 32.00, image: '' },
        quantity: 1,
        selected: true
      }
    ];
    this.setData({ cartList: mockCart });
    this.calculateTotal();
  },

  selectItem(e) {
    const index = e.currentTarget.dataset.index;
    const cartList = this.data.cartList;
    cartList[index].selected = !cartList[index].selected;
    this.setData({ cartList });
    this.calculateTotal();
  },

  selectAll() {
    const selectedAll = !this.data.selectedAll;
    const cartList = this.data.cartList.map(item => ({
      ...item,
      selected: selectedAll
    }));
    this.setData({ cartList, selectedAll });
    this.calculateTotal();
  },

  decrease(e) {
    const index = e.currentTarget.dataset.index;
    const cartList = this.data.cartList;
    const item = cartList[index];

    if (item.quantity > 1) {
      item.quantity--;
      this.updateQuantity(item.id, item.quantity);
      this.setData({ cartList });
      this.calculateTotal();
    } else {
      this.deleteItem(index);
    }
  },

  increase(e) {
    const index = e.currentTarget.dataset.index;
    const cartList = this.data.cartList;
    const item = cartList[index];
    item.quantity++;
    this.updateQuantity(item.id, item.quantity);
    this.setData({ cartList });
    this.calculateTotal();
  },

  updateQuantity(cartId, quantity) {
    api.updateCartQuantity({
      cart_id: cartId,
      quantity: quantity
    }).catch(err => {
      console.error('更新数量失败', err);
    });
  },

  deleteItem(index) {
    wx.showModal({
      title: '提示',
      content: '确定要删除这个商品吗？',
      success: (res) => {
        if (res.confirm) {
          const cartList = this.data.cartList;
          const item = cartList[index];
          api.updateCartQuantity({
            cart_id: item.id,
            quantity: 0
          }).then(() => {
            cartList.splice(index, 1);
            this.setData({ cartList });
            this.calculateTotal();
          }).catch(err => {
            console.error('删除失败', err);
          });
        }
      }
    });
  },

  calculateTotal() {
    let totalPrice = 0;
    let totalCount = 0;
    let selectedAll = true;

    this.data.cartList.forEach(item => {
      if (item.selected) {
        totalPrice += item.dish.price * item.quantity;
        totalCount += item.quantity;
      } else {
        selectedAll = false;
      }
    });

    this.setData({
      totalPrice: totalPrice.toFixed(2),
      totalCount,
      selectedAll
    });
  },

  clearCart() {
    const userInfo = app.globalData.userInfo;
    if (!userInfo) return;

    wx.showModal({
      title: '提示',
      content: '确定要清空购物车吗？',
      success: (res) => {
        if (res.confirm) {
          api.clearCart({ user_id: userInfo.id }).then(() => {
            this.setData({ cartList: [], totalPrice: 0, totalCount: 0 });
            wx.showToast({ title: '已清空', icon: 'success' });
          }).catch(err => {
            console.error('清空购物车失败', err);
          });
        }
      }
    });
  },

  goToOrder() {
    const selectedItems = this.data.cartList.filter(item => item.selected);
    if (selectedItems.length === 0) {
      wx.showToast({ title: '请选择商品', icon: 'none' });
      return;
    }
    wx.navigateTo({
      url: '/pages/order/order?total=' + this.data.totalPrice + '&count=' + this.data.totalCount
    });
  },

  goToIndex() {
    wx.switchTab({
      url: '/pages/index/index'
    });
  }
});
