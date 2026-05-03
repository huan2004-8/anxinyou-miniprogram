App({
  onLaunch: function() {
    console.log('安心游小程序启动');
    this.clearLoginStatus()
  },
  
  onShow: function() {
    console.log('小程序显示');
    this.clearLoginStatus()
  },
  
  clearLoginStatus: function() {
    try {
      wx.removeStorageSync('token')
      wx.removeStorageSync('user')
    } catch (e) {
      console.error('清除登录状态失败:', e)
    }
  },
  
  onHide: function() {
    console.log('小程序隐藏');
  },
  
  globalData: {
    userInfo: null
  }
});