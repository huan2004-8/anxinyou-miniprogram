Page({
  data: {
    userInfo: {}
  },

  onLoad: function() {
    this.loadUserInfo();
  },

  onShow: function() {
    const user = wx.getStorageSync('user')
    if (user && user.id) {
      this.setData({
        userInfo: user
      })
    }
  },

  loadUserInfo: function() {
    const user = wx.getStorageSync('user')
    if (user && user.id) {
      this.setData({
        userInfo: user
      })
    }
  },

  viewAvatar: function() {
    if (this.data.userInfo.avatar_url) {
      wx.previewImage({
        urls: [this.data.userInfo.avatar_url]
      })
    }
  },

  goToFavorites: function() {
    const userId = this.data.userInfo.id
    wx.navigateTo({
      url: `/pages/accommodation/accommodation?user_id=${userId}`
    })
  },

  goToJourney: function() {
    const userId = this.data.userInfo.id
    wx.navigateTo({
      url: `/pages/tour-group/tour-group?user_id=${userId}`
    })
  },

  goToSignups: function() {
    const userId = this.data.userInfo.id
    wx.showToast({
      title: `用户ID: ${userId} 的报名记录`,
      icon: 'none'
    })
  },

  goToMessages: function() {
    const userId = this.data.userInfo.id
    wx.showToast({
      title: `用户ID: ${userId} 的消息`,
      icon: 'none'
    })
  },

  goToEmergency: function() {
    const userId = this.data.userInfo.id
    wx.request({
      url: 'http://192.168.10.28:5000/api/emergency-contacts',
      method: 'GET',
      data: { user_id: userId },
      success: (res) => {
        if (res.data.contacts && res.data.contacts.length > 0) {
          const contact = res.data.contacts.find(c => c.is_default) || res.data.contacts[0]
          wx.showModal({
            title: '紧急联系人',
            content: `联系人：${contact.name}\n联系电话：${contact.phone}\n关系：${contact.relationship}\n\n是否拨打紧急电话？`,
            confirmText: '拨打120',
            confirmColor: '#FF6B6B',
            success: (modalRes) => {
              if (modalRes.confirm) {
                wx.makePhoneCall({
                  phoneNumber: '120'
                })
              }
            }
          })
        } else {
          wx.showToast({
            title: '暂无紧急联系人',
            icon: 'none'
          })
        }
      },
      fail: () => {
        wx.showToast({
          title: '获取紧急联系人失败',
          icon: 'none'
        })
      }
    })
  },

  goToContact: function() {
    wx.makePhoneCall({
      phoneNumber: '400-888-8888'
    })
  },

  goToFeedback: function() {
    wx.showToast({
      title: '意见反馈功能开发中',
      icon: 'none'
    })
  },

  goToAbout: function() {
    wx.showModal({
      title: '关于安心游',
      content: '安心游是一款专为老年人设计的智能旅游系统，致力于为老年朋友提供安全、舒适、便捷的旅游体验。\n\n版本：1.0.0',
      showCancel: false
    })
  },

  editProfile: function() {
    wx.showToast({
      title: '编辑资料功能开发中',
      icon: 'none'
    })
  },

  logout: function() {
    wx.showModal({
      title: '退出登录',
      content: '确定要退出登录吗？',
      success: (res) => {
        if (res.confirm) {
          wx.removeStorageSync('token')
          wx.removeStorageSync('user')
          wx.redirectTo({
            url: '/pages/login/login'
          })
        }
      }
    })
  }
});