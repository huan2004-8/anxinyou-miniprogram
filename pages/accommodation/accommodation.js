// pages/accommodation/accommodation.js
Page({
  data: {
    currentTab: 'hotel',
    checkInDate: '08-12',
    checkOutDate: '08-15',
    location: '北京市',
    filter: '老人友好',
    sortBy: 'recommend',
    hotels: []
  },

  onLoad: function() {
    this.loadHotels();
  },

  switchTab: function(e) {
    const tab = e.currentTarget.dataset.tab;
    this.setData({
      currentTab: tab
    });
    this.loadHotels();
  },

  selectLocation: function() {
    wx.showActionSheet({
      itemList: ['北京市', '上海市', '广州市', '深圳市'],
      success: (res) => {
        const locations = ['北京市', '上海市', '广州市', '深圳市'];
        this.setData({
          location: locations[res.tapIndex]
        });
        this.loadHotels();
      }
    });
  },

  selectFilter: function() {
    wx.showActionSheet({
      itemList: ['老人友好', '无障碍设施', '24小时服务', '含早餐'],
      success: (res) => {
        const filters = ['老人友好', '无障碍设施', '24小时服务', '含早餐'];
        this.setData({
          filter: filters[res.tapIndex]
        });
        this.loadHotels();
      }
    });
  },

  sortBy: function(e) {
    const sort = e.currentTarget.dataset.sort;
    this.setData({
      sortBy: sort
    });
    this.loadHotels();
  },

  showMoreFilter: function() {
    wx.showToast({
      title: '更多筛选功能开发中',
      icon: 'none'
    });
  },

  loadHotels: function() {
    const currentTab = this.data.currentTab;
    
    if (currentTab === 'hotel') {
      this.setData({
        hotels: [
          {
            id: 1,
            name: '松鹤楼养老酒店',
            city: '上海',
            address: '上海市浦东新区芳甸路300号',
            phone: '021-68888888',
            rating: 4.8,
            price_per_night: 688,
            elderly_friendly: 1,
            distance: '交通便利',
            isFavorited: true,
            type: 'hotel',
            facilities: '无障碍通道,电梯,医护站,营养餐厅',
            description: '专为老年人设计的舒适酒店，配备专业护理人员。'
          },
          {
            id: 2,
            name: '颐和康养中心',
            city: '北京',
            address: '北京市朝阳区北苑路58号',
            phone: '010-84888888',
            rating: 4.9,
            price_per_night: 888,
            elderly_friendly: 1,
            distance: '地铁附近',
            isFavorited: false,
            type: 'hotel',
            facilities: '智能呼叫系统,康复理疗室,花园散步道',
            description: '五星级康养服务，提供个性化健康管理。'
          },
          {
            id: 3,
            name: '江南水乡民宿',
            city: '苏州',
            address: '苏州市姑苏区平江路25号',
            phone: '0512-67888888',
            rating: 4.5,
            price_per_night: 398,
            elderly_friendly: 0,
            distance: '临河观景',
            isFavorited: true,
            type: 'hotel',
            facilities: '临河观景,免费茶室',
            description: '适合喜欢安静的老人，但需上下楼梯。'
          },
          {
            id: 4,
            name: '海滨疗养酒店',
            city: '三亚',
            address: '三亚市海棠湾北路1号',
            phone: '0898-88668888',
            rating: 4.9,
            price_per_night: 1280,
            elderly_friendly: 1,
            distance: '私人沙滩',
            isFavorited: false,
            type: 'hotel',
            facilities: '私人沙滩,医疗中心,恒温泳池',
            description: '冬季候鸟老人首选。'
          }
        ]
      });
    } else {
      this.setData({
        hotels: [
          {
            id: 101,
            imageIndex: 1,
            name: '田园牧歌民宿',
            city: '北京',
            rating: 4.9,
            price_per_night: 158,
            elderly_friendly: 1,
            distance: '乡村田园',
            isFavorited: false,
            type: 'homestay',
            host: '张阿姨',
            feature: '农家饭菜'
          },
          {
            id: 102,
            imageIndex: 2,
            name: '山水人家民宿',
            city: '北京',
            rating: 4.8,
            price_per_night: 168,
            elderly_friendly: 1,
            distance: '依山傍水',
            isFavorited: true,
            type: 'homestay',
            host: '李叔叔',
            feature: '山景房'
          },
          {
            id: 103,
            imageIndex: 3,
            name: '四合院民宿',
            city: '北京',
            rating: 4.9,
            price_per_night: 198,
            elderly_friendly: 1,
            distance: '胡同深处',
            isFavorited: false,
            type: 'homestay',
            host: '王奶奶',
            feature: '老北京风情'
          },
          {
            id: 104,
            imageIndex: 4,
            name: '温馨小院民宿',
            city: '北京',
            rating: 4.7,
            price_per_night: 148,
            elderly_friendly: 1,
            distance: '郊区安静',
            isFavorited: true,
            type: 'homestay',
            host: '赵阿姨',
            feature: '菜园采摘'
          },
          {
            id: 105,
            imageIndex: 1,
            name: '香山人家民宿',
            city: '北京',
            rating: 4.8,
            price_per_night: 188,
            elderly_friendly: 1,
            distance: '香山脚下',
            isFavorited: false,
            type: 'homestay',
            host: '孙叔叔',
            feature: '登山便利'
          },
          {
            id: 106,
            imageIndex: 2,
            name: '运河人家民宿',
            city: '北京',
            rating: 4.6,
            price_per_night: 155,
            elderly_friendly: 1,
            distance: '运河边',
            isFavorited: true,
            type: 'homestay',
            host: '周阿姨',
            feature: '河边散步'
          }
        ]
      });
    }
  },

  toggleFavorite: function(e) {
    const id = e.currentTarget.dataset.id;
    const user = wx.getStorageSync('user');
    const hotel = this.data.hotels.find(h => h.id === id);
    
    if (!user || !user.id) {
      wx.showToast({
        title: '请先登录',
        icon: 'none'
      });
      return;
    }
    
    if (hotel.isFavorited) {
      wx.request({
        url: 'http://192.168.10.28:5000/api/favorites',
        method: 'DELETE',
        data: {
          user_id: user.id,
          favorite_type: 'hotel',
          favorite_id: id
        },
        success: (res) => {
          hotel.isFavorited = false;
          this.setData({
            hotels: this.data.hotels
          });
          wx.showToast({
            title: '已取消收藏',
            icon: 'none'
          });
        },
        fail: () => {
          wx.showToast({
            title: '取消收藏失败',
            icon: 'none'
          });
        }
      });
    } else {
      wx.request({
        url: 'http://192.168.10.28:5000/api/favorites/add',
        method: 'POST',
        data: {
          user_id: user.id,
          favorite_type: 'hotel',
          favorite_id: id
        },
        success: (res) => {
          if (res.data.success) {
            hotel.isFavorited = true;
            this.setData({
              hotels: this.data.hotels
            });
            wx.showToast({
              title: '已收藏',
              icon: 'none'
            });
          } else {
            wx.showToast({
              title: res.data.message || '收藏失败',
              icon: 'none'
            });
          }
        },
        fail: () => {
          wx.showToast({
            title: '收藏失败',
            icon: 'none'
          });
        }
      });
    }
  },

  goToHotelDetail: function(e) {
    const id = e.currentTarget.dataset.id;
    wx.navigateTo({
      url: `/pages/hotel-detail/hotel-detail?id=${id}`
    });
  }
});