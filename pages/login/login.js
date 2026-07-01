Page({
  data: {
    isAgreed: false,
    baseUrl: 'http://127.0.0.1:5000'
  },

  onLoad: function (options) {
    this.clearLoginStatus()
  },

  clearLoginStatus: function () {
    wx.removeStorageSync('token')
    wx.removeStorageSync('user')
  },

  toggleAgree: function () {
    this.setData({
      isAgreed: !this.data.isAgreed
    })
  },

  tryTestLogin: function (userInfo) {
    wx.request({
      url: `${this.data.baseUrl}/api/login/test`,
      method: 'POST',
      data: {
        nickname: userInfo.nickName,
        avatar_url: userInfo.avatarUrl
      },
      success: (response) => {
        if (response.data.success) {
          this.handleLoginSuccess(response.data)
        } else {
          this.showOfflineLoginOption(userInfo)
        }
      },
      fail: () => {
        this.showOfflineLoginOption(userInfo)
      }
    })
  },

  handleGetUserInfo: function (e) {
    if (!this.data.isAgreed) {
      wx.showToast({
        title: '请先同意服务条款',
        icon: 'none'
      })
      return
    }

    if (e.detail.userInfo) {
      this.performLogin(e.detail.userInfo)
    } else {
      wx.showToast({
        title: '用户取消授权',
        icon: 'none'
      })
    }
  },

  performLogin: function (userInfo) {
    wx.showLoading({
      title: '登录中...'
    })

    wx.request({
      url: `${this.data.baseUrl}/api/login/test`,
      method: 'POST',
      data: {
        nickname: userInfo.nickName,
        avatar_url: userInfo.avatarUrl
      },
      success: (response) => {
        wx.hideLoading()
        if (response.data.success) {
          this.handleLoginSuccess(response.data)
        } else {
          wx.showToast({
            title: response.data.message || '登录失败',
            icon: 'none'
          })
        }
      },
      fail: (err) => {
        wx.hideLoading()
        this.showOfflineLoginOption(userInfo)
      }
    })
  },

  showOfflineLoginOption: function (userInfo) {
    wx.showModal({
      title: '网络异常',
      content: '无法连接到服务器，是否使用离线模式登录体验功能？',
      confirmText: '离线登录',
      cancelText: '取消',
      success: (res) => {
        if (res.confirm) {
          this.offlineLogin(userInfo)
        }
      }
    })
  },

  offlineLogin: function (userInfo) {
    const mockUser = {
      id: 6,
      openid: 'oGHI345jk1678',
      nickname: '王叔叔',
      avatar_url: '',
      phone: '13711223344',
      age: 58,
      health_status: '糖尿病',
      walking_distance: 2500,
      rest_frequency: 3,
      created_at: '2026-05-01T19:12:16',
      updated_at: '2026-05-01T19:12:16'
    }

    const randomUser = mockUser
    
    wx.setStorageSync('token', 'offline_token_' + Date.now())
    wx.setStorageSync('user', randomUser)
    
    wx.showToast({
      title: '登录成功',
      icon: 'success'
    })

    setTimeout(() => {
      wx.switchTab({
        url: '/pages/my/my'
      })
    }, 1500)
  },

  handleLoginSuccess: function (data) {
    wx.setStorageSync('token', data.token)
    wx.setStorageSync('user', data.user)
    
    wx.showToast({
      title: '登录成功',
      icon: 'success'
    })

    setTimeout(() => {
      wx.switchTab({
        url: '/pages/my/my'
      })
    }, 1500)
  }
})