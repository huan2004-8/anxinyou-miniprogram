Page({
  data: {
    tour: {}
  },

  onLoad: function(options) {
    const id = parseInt(options.id);
    this.loadTourDetail(id);
  },

  loadTourDetail: function(id) {
    const tours = [
      {
        id: 1,
        name: '海南暖冬疗养团',
        destination: '三亚',
        start_date: '2025-12-10',
        duration: 7,
        price: 3999,
        max_capacity: 20,
        current_count: 3,
        status: 'active',
        description: '为老年人定制的慢节奏疗养之旅，享受温暖的阳光和美丽的海滩。全程专业导游陪同，入住老年友好酒店。',
        itinerary: [
          { title: 'Day 1：抵达三亚', description: '接机入住酒店，自由活动适应环境，品尝海南特色晚餐' },
          { title: 'Day 2：三亚湾', description: '游览三亚湾，漫步椰梦长廊，欣赏日落美景' },
          { title: 'Day 3：蜈支洲岛', description: '蜈支洲岛一日游，享受私人沙滩和清澈海水' },
          { title: 'Day 4：南山文化', description: '游览南山文化旅游区，祈福许愿' },
          { title: 'Day 5：自由活动', description: '自由活动，可选择温泉疗养或购物' },
          { title: 'Day 6：天涯海角', description: '游览天涯海角，感受浪漫情怀' },
          { title: 'Day 7：返程', description: '早餐后送机，结束愉快旅程' }
        ],
        services: ['专业导游', '舒适大巴', '旅游保险', '医疗保障', '全程陪同', '老年友好酒店'],
        meals: '含早餐和晚餐',
        accommodation: '海滨疗养酒店'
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
        status: 'active',
        description: '故宫、颐和园深度游览，入住康养酒店，感受古都文化魅力。',
        itinerary: [
          { title: 'Day 1：抵达北京', description: '接机入住颐和康养中心，自由活动' },
          { title: 'Day 2：故宫博物院', description: '深度游览故宫，感受皇家气派' },
          { title: 'Day 3：颐和园', description: '游览颐和园，皇家园林典范' },
          { title: 'Day 4：天坛', description: '游览天坛，感受古代祭祀文化' },
          { title: 'Day 5：返程', description: '早餐后送机，结束愉快旅程' }
        ],
        services: ['专业导游', '舒适大巴', '旅游保险', '医疗保障', '全程陪同', '康养酒店'],
        meals: '含三餐',
        accommodation: '颐和康养中心'
      },
      {
        id: 3,
        name: '苏州园林休闲团',
        destination: '苏州',
        start_date: '2025-10-20',
        duration: 4,
        price: 1899,
        max_capacity: 10,
        current_count: 1,
        status: 'finished',
        description: '慢游园林，品苏式早茶，感受江南水乡韵味。',
        itinerary: [
          { title: 'Day 1：抵达苏州', description: '接机入住江南水乡民宿' },
          { title: 'Day 2：拙政园', description: '游览拙政园，江南园林之冠' },
          { title: 'Day 3：平江路', description: '漫步平江路，感受市井风情' },
          { title: 'Day 4：返程', description: '早餐后送机，结束愉快旅程' }
        ],
        services: ['专业导游', '舒适大巴', '旅游保险', '苏州特色体验'],
        meals: '含早餐',
        accommodation: '江南水乡民宿'
      }
    ];

    const tour = tours.find(t => t.id === id) || tours[0];
    this.setData({ tour });
  },

  contactUs: function() {
    wx.showModal({
      title: '联系客服',
      content: '客服热线：400-888-8888',
      showCancel: false
    });
  },

  bookTour: function() {
    if (this.data.tour.status === 'finished') {
      wx.showToast({
        title: '该团期已结束',
        icon: 'none'
      });
      return;
    }
    
    wx.showModal({
      title: '报名确认',
      content: `您即将报名"${this.data.tour.name}"，确认报名吗？`,
      success: (res) => {
        if (res.confirm) {
          wx.showToast({
            title: '报名成功',
            icon: 'success'
          });
        }
      }
    });
  }
});