Page({
  data: {
    tourGroups: [],
    loading: true,
    error: ''
  },

  onLoad: function() {
    this.loadTourGroups();
  },

  onShow: function() {
    this.loadTourGroups();
  },

  loadTourGroups: function() {
    const that = this;
    that.setData({ loading: true, error: '' });

    wx.request({
      url: 'http://127.0.0.1:5000/api/tour-groups',
      method: 'GET',
      header: {
        'content-type': 'application/json'
      },
      success: function(res) {
        console.log('旅游团数据:', res.data);
        if (res.data && res.data.tour_groups) {
          that.setData({
            tourGroups: res.data.tour_groups,
            loading: false
          });
        } else {
          that.setData({
            loading: false,
            error: '未获取到旅游团数据'
          });
        }
      },
      fail: function() {
        that.setData({
          loading: false,
          error: '网络请求失败，显示模拟数据'
        });
        that.loadMockData();
      }
    });
  },

  loadMockData: function() {
    const mockData = [
      {
        id: 1,
        name: '海南暖冬疗养团',
        destination: '三亚',
        start_date: '2025-12-10',
        duration: 7,
        price: 3999,
        max_capacity: 20,
        current_count: 3,
        description: '专为老年人定制的暖冬疗养之旅',
        itinerary: 'Day1:接机入住酒店，休息调整',
        images: 'https://example.com/tour1.jpg',
        status: 'active'
      },
      {
        id: 2,
        name: '北京文化养生游',
        destination: '北京',
        start_date: '2025-11-05',
        duration: 5,
        price: 2899,
        max_capacity: 15,
        current_count: 2,
        description: '故宫、颐和园深度游览',
        itinerary: 'Day1:故宫深度游览',
        images: 'https://example.com/tour2.jpg',
        status: 'active'
      },
      {
        id: 3,
        name: '苏州园林休闲团',
        destination: '苏州',
        start_date: '2025-10-20',
        duration: 4,
        price: 1899,
        max_capacity: 10,
        current_count: 6,
        description: '慢游园林，品苏式生活',
        itinerary: 'Day1:拙政园、狮子林',
        images: 'https://example.com/tour3.jpg',
        status: 'finished'
      },
      {
        id: 4,
        name: '桂林山水养生游',
        destination: '桂林',
        start_date: '2025-12-01',
        duration: 6,
        price: 2680,
        max_capacity: 18,
        current_count: 5,
        description: '适合老年人的轻松山水之旅',
        itinerary: 'Day1:抵达桂林入住酒店; Day2:漓江游船',
        images: 'https://example.com/tour4.jpg',
        status: 'active'
      },
      {
        id: 5,
        name: '杭州西湖休闲游',
        destination: '杭州',
        start_date: '2025-11-15',
        duration: 5,
        price: 2380,
        max_capacity: 20,
        current_count: 8,
        description: '轻松游西湖，空气清新',
        itinerary: 'Day1:入住酒店; Day2:西湖游船; Day3:灵隐寺',
        images: 'https://example.com/tour5.jpg',
        status: 'active'
      },
      {
        id: 6,
        name: '青岛海滨度假团',
        destination: '青岛',
        start_date: '2025-10-25',
        duration: 4,
        price: 1980,
        max_capacity: 16,
        current_count: 6,
        description: '海滨度假，空气宜人',
        itinerary: 'Day1:抵达青岛; Day2:栈桥+八大关; Day3:崂山',
        images: 'https://example.com/tour6.jpg',
        status: 'active'
      }
    ];
    this.setData({
      tourGroups: mockData
    });
  },

  goToTourDetail: function(e) {
    const tourId = e.currentTarget.dataset.id;
    wx.navigateTo({
      url: '/pages/tour-detail/tour-detail?id=' + tourId
    });
  },

  onPullDownRefresh: function() {
    this.loadTourGroups();
    wx.stopPullDownRefresh();
  }
});
