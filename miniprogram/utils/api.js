const request = require('./request.js');

module.exports = {
  getCategories: () => request.get('/categories/list_with_dishes/'),
  getDishes: (params) => request.get('/dishes/', params),
  getDishDetail: (id) => request.get('/dishes/' + id + '/'),
  addToCart: (data) => request.post('/carts/', data),
  getCart: (userId) => request.get('/carts/?user_id=' + userId),
  updateCartQuantity: (data) => request.post('/carts/update_quantity/', data),
  clearCart: (data) => request.post('/carts/clear/', data),
  createOrder: (data) => request.post('/orders/create_order/', data),
  getOrders: (userId) => request.get('/orders/?user_id=' + userId),
  getOrderDetail: (id) => request.get('/orders/' + id + '/'),
  updateOrderStatus: (id, data) => request.post('/orders/' + id + '/update_status/', data),
  userLogin: (data) => request.post('/users/login/', data),
  getUserInfo: (id) => request.get('/users/' + id + '/'),
  updateUserInfo: (id, data) => request.put('/users/' + id + '/', data)
};
