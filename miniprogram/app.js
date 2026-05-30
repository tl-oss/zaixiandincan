App({
  onLaunch() {
    const userInfo = wx.getStorageSync('userInfo');
    if (userInfo) {
      this.globalData.userInfo = userInfo;
    }
    this.checkLogin();
  },

  checkLogin() {
    const userInfo = wx.getStorageSync('userInfo');
    if (!userInfo) {
      this.login();
    }
  },

  login() {
    const openid = 'wx_' + Math.random().toString(36).substr(2, 16);
    const userInfo = {
      id: 1,
      openid: openid,
      nickname: '微信用户',
      avatar: ''
    };

    wx.request({
      url: this.globalData.baseUrl + '/users/login/',
      method: 'POST',
      data: userInfo,
      success: (res) => {
        if (res.data && res.data.id) {
          this.globalData.userInfo = res.data;
          wx.setStorageSync('userInfo', res.data);
        }
      },
      fail: () => {
        this.globalData.userInfo = userInfo;
        wx.setStorageSync('userInfo', userInfo);
      }
    });
  },

  globalData: {
    baseUrl: 'http://localhost:8000/api',
    userInfo: null,
    cartCount: 0
  }
});
