const app = getApp();

function request(url, method, data) {
  method = method || 'GET';
  data = data || {};
  
  return new Promise(function(resolve, reject) {
    wx.showLoading({
      title: '加载中...',
      mask: true
    });

    wx.request({
      url: app.globalData.baseUrl + url,
      method: method,
      data: data,
      header: {
        'content-type': method === 'POST' ? 'application/json' : 'application/x-www-form-urlencoded'
      },
      success: function(res) {
        wx.hideLoading();
        if (res.statusCode >= 200 && res.statusCode < 300) {
          resolve(res.data);
        } else {
          wx.showToast({
            title: res.data.detail || '请求失败',
            icon: 'none'
          });
          reject(res);
        }
      },
      fail: function(err) {
        wx.hideLoading();
        wx.showToast({
          title: '网络错误',
          icon: 'none'
        });
        reject(err);
      }
    });
  });
}

module.exports = {
  get: function(url, data) {
    return request(url, 'GET', data);
  },
  post: function(url, data) {
    return request(url, 'POST', data);
  },
  put: function(url, data) {
    return request(url, 'PUT', data);
  },
  delete: function(url, data) {
    return request(url, 'DELETE', data);
  }
};
