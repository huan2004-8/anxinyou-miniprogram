Page({
  data: {
    formData: {
      id: 0,
      nickname: '',
      phone: '',
      age: 0,
      health_status: '',
      walking_distance: 500,
      rest_frequency: 30
    },
    healthOptions: [
      { label: '良好', value: '良好' },
      { label: '高血压', value: '高血压' },
      { label: '糖尿病', value: '糖尿病' },
      { label: '心脏病', value: '心脏病' },
      { label: '关节炎', value: '关节炎' },
      { label: '其他', value: '其他' }
    ],
    distanceOptions: [
      { label: '500米', value: 500 },
      { label: '1000米', value: 1000 },
      { label: '2000米', value: 2000 },
      { label: '3000米', value: 3000 },
      { label: '5000米', value: 5000 }
    ],
    frequencyOptions: [
      { label: '1分钟', value: 1 },
      { label: '2分钟', value: 2 },
      { label: '3分钟', value: 3 },
      { label: '5分钟', value: 5 },
      { label: '10分钟', value: 10 }
    ],
    baseUrl: 'http://127.0.0.1:5000'
  },

  onLoad: function() {
    this.loadUserInfo();
  },

  loadUserInfo: function() {
    const user = wx.getStorageSync('user');
    if (user && user.id) {
      this.setData({
        formData: {
          id: user.id,
          nickname: user.nickname || '',
          phone: user.phone || '',
          age: user.age || 0,
          health_status: user.health_status || '',
          walking_distance: user.walking_distance || 500,
          rest_frequency: user.rest_frequency || 30
        }
      });
    }
  },

  onNicknameInput: function(e) {
    this.setData({
      'formData.nickname': e.detail.value
    });
  },

  onPhoneInput: function(e) {
    this.setData({
      'formData.phone': e.detail.value
    });
  },

  onAgeInput: function(e) {
    this.setData({
      'formData.age': parseInt(e.detail.value) || 0
    });
  },

  selectHealth: function(e) {
    this.setData({
      'formData.health_status': e.currentTarget.dataset.value
    });
  },

  selectDistance: function(e) {
    this.setData({
      'formData.walking_distance': parseInt(e.currentTarget.dataset.value)
    });
  },

  selectFrequency: function(e) {
    this.setData({
      'formData.rest_frequency': parseInt(e.currentTarget.dataset.value)
    });
  },

  saveProfile: function() {
    const { formData } = this.data;

    if (!formData.nickname.trim()) {
      wx.showToast({
        title: '请输入昵称',
        icon: 'none'
      });
      return;
    }

    if (!formData.phone.trim()) {
      wx.showToast({
        title: '请输入手机号',
        icon: 'none'
      });
      return;
    }

    if (!formData.age || formData.age < 1) {
      wx.showToast({
        title: '请输入正确的年龄',
        icon: 'none'
      });
      return;
    }

    if (!formData.health_status) {
      wx.showToast({
        title: '请选择健康状态',
        icon: 'none'
      });
      return;
    }

    this.saveToServer();
  },

  saveToServer: function() {
    const { formData, baseUrl } = this.data;
    
    wx.showLoading({
      title: '保存中...'
    });

    wx.request({
      url: `${baseUrl}/api/users/${formData.id}`,
      method: 'PUT',
      data: {
        nickname: formData.nickname,
        phone: formData.phone,
        age: formData.age,
        health_status: formData.health_status,
        walking_distance: formData.walking_distance,
        rest_frequency: formData.rest_frequency
      },
      success: (response) => {
        wx.hideLoading();
        if (response.data) {
          wx.setStorageSync('user', response.data);
          wx.showToast({
            title: '保存成功',
            icon: 'success'
          });
          setTimeout(() => {
            wx.navigateBack();
          }, 1500);
        } else {
          wx.showToast({
            title: '保存失败',
            icon: 'none'
          });
        }
      },
      fail: () => {
        wx.hideLoading();
        this.saveOffline();
      }
    });
  },

  saveOffline: function() {
    const { formData } = this.data;
    const user = wx.getStorageSync('user');
    
    const updatedUser = {
      ...user,
      nickname: formData.nickname,
      phone: formData.phone,
      age: formData.age,
      health_status: formData.health_status,
      walking_distance: formData.walking_distance,
      rest_frequency: formData.rest_frequency,
      updated_at: new Date().toISOString()
    };

    wx.setStorageSync('user', updatedUser);
    wx.showToast({
      title: '已保存到本地',
      icon: 'success'
    });
    setTimeout(() => {
      wx.navigateBack();
    }, 1500);
  }
});
