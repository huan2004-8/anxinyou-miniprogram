// pages/home/home.js
const app = getApp();

Page({
  data: {
    searchKeyword: '',
    recommendedTours: [],
    recommendedHotels: []
  },

  onLoad: function() {
    this.loadRecommendTours();
    this.loadRecommendHotels();
  },

  onSearch: function(e) {
    const keyword = e.detail.value;
    if (keyword) {
      wx.navigateTo({
        url: `/pages/search/search?keyword=${keyword}`
      });
    }
  },

  navigateTo: function(e) {
    const type = e.currentTarget.dataset.type;
    switch(type) {
      case 'emergency':
        wx.makePhoneCall({
          phoneNumber: '120'
        });
        break;
      case 'trip':
        wx.showToast({
          title: '智能行程功能开发中',
          icon: 'none'
        });
        break;
      case 'tour':
        wx.switchTab({
          url: '/pages/tour-group/tour-group'
        });
        break;
      case 'guide':
        wx.showToast({
          title: '安全指南功能开发中',
          icon: 'none'
        });
        break;
    }
  },

  loadRecommendTours: function() {
    this.setData({
      recommendedTours: [
        {
          id: 1,
          name: '海南暖冬疗养团',
          destination: '三亚',
          duration: 7,
          price: 3999,
          max_capacity: 20,
          current_count: 3,
          tags: ['暖冬疗养', '老年友好']
        },
        {
          id: 2,
          name: '北京文化养生游',
          destination: '北京',
          duration: 5,
          price: 2899,
          max_capacity: 15,
          current_count: 2,
          tags: ['文化之旅', '康养酒店']
        },
        {
          id: 3,
          name: '苏州园林休闲团',
          destination: '苏州',
          duration: 4,
          price: 1899,
          max_capacity: 10,
          current_count: 1,
          tags: ['园林景观', '慢节奏']
        }
      ]
    });
  },

  loadRecommendHotels: function() {
    this.setData({
      recommendedHotels: [
        {
          id: 6,
          name: '松鹤楼养老酒店',
          city: '上海',
          price_per_night: 688,
          rating: 4.8,
          elderly_friendly: 1,
          tags: ['无障碍通道', '医护站', '营养餐厅']
        },
        {
          id: 7,
          name: '颐和康养中心',
          city: '北京',
          price_per_night: 888,
          rating: 4.9,
          elderly_friendly: 1,
          tags: ['智能呼叫', '康复理疗', '花园散步']
        },
        {
          id: 9,
          name: '海滨疗养酒店',
          city: '三亚',
          price_per_night: 1280,
          rating: 4.9,
          elderly_friendly: 1,
          tags: ['私人沙滩', '医疗中心', '恒温泳池']
        }
      ]
    });
  },

  goToTourGroup: function() {
    wx.switchTab({
      url: '/pages/tour-group/tour-group'
    });
  },

  goToAccommodation: function() {
    wx.switchTab({
      url: '/pages/accommodation/accommodation'
    });
  },

  goToTourDetail: function(e) {
    const id = e.currentTarget.dataset.id;
    wx.navigateTo({
      url: `/pages/tour-detail/tour-detail?id=${id}`
    });
  },

  goToHotelDetail: function(e) {
    const id = e.currentTarget.dataset.id;
    wx.navigateTo({
      url: `/pages/hotel-detail/hotel-detail?id=${id}`
    });
  },

  getStars: function(rating) {
    const stars = '★★★★★';
    const fullStars = Math.floor(rating);
    return stars.substring(0, fullStars) + '☆'.repeat(5 - fullStars);
  }
});