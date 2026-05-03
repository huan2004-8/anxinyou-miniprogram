Page({
  data: {
    hotel: {},
    isCollected: false
  },

  onLoad: function(options) {
    const id = parseInt(options.id);
    this.loadHotelDetail(id);
  },

  loadHotelDetail: function(id) {
    const hotels = [
      {
        id: 6,
        name: '松鹤楼养老酒店',
        city: '上海',
        address: '上海市浦东新区芳甸路300号',
        phone: '021-68888888',
        price_per_night: 688,
        rating: 4.8,
        review_count: 156,
        level: '养老酒店',
        elderly_friendly: 1,
        tags: ['无障碍通道', '医护站', '营养餐厅'],
        description: '专为老年人设计的舒适酒店，配备专业护理人员。酒店提供24小时医护服务，营养餐厅提供清淡健康的饮食，是老年朋友出行的理想选择。',
        facilities: [
          { icon: '🛏️', name: '舒适客房' },
          { icon: '🍽️', name: '营养餐厅' },
          { icon: '🚗', name: '免费停车' },
          { icon: 'Wi-Fi', name: '免费WiFi' },
          { icon: '🏥', name: '医护站' },
          { icon: '♿', name: '无障碍' }
        ],
        elderly_services: [
          '无障碍通道',
          '24小时值班医生',
          '清淡营养餐',
          '管家服务',
          '定时巡房',
          '紧急呼叫按钮'
        ],
        reviews: [
          { name: '张阿姨', date: '2026-04-28', rating: 5, content: '服务非常周到，医护人员很专业，住得很安心。' },
          { name: '李叔叔', date: '2026-04-25', rating: 5, content: '餐厅的饭菜很适合老年人，清淡健康。' },
          { name: '王女士', date: '2026-04-20', rating: 4, content: '整体不错，希望能增加更多活动。' }
        ]
      },
      {
        id: 7,
        name: '颐和康养中心',
        city: '北京',
        address: '北京市朝阳区北苑路58号',
        phone: '010-84888888',
        price_per_night: 888,
        rating: 4.9,
        review_count: 234,
        level: '五星级',
        elderly_friendly: 1,
        tags: ['智能呼叫', '康复理疗', '花园散步'],
        description: '五星级康养服务，提供个性化健康管理。智能呼叫系统让您随时能获得帮助，康复理疗室提供专业的康复服务。',
        facilities: [
          { icon: '🛏️', name: '豪华客房' },
          { icon: '🍽️', name: '养生餐厅' },
          { icon: '🧘', name: '康复理疗室' },
          { icon: '🌳', name: '花园散步道' },
          { icon: '🏥', name: '医疗中心' },
          { icon: '♿', name: '无障碍' }
        ],
        elderly_services: [
          '智能呼叫系统',
          '康复理疗服务',
          '个性化健康管理',
          '花园散步',
          '养生课程',
          '紧急医疗'
        ],
        reviews: [
          { name: '赵阿姨', date: '2026-04-29', rating: 5, content: '环境很好，服务一流，康复理疗效果明显。' },
          { name: '孙叔叔', date: '2026-04-26', rating: 5, content: '住在这儿很舒心，每天都有活动。' },
          { name: '周女士', date: '2026-04-22', rating: 5, content: '强烈推荐给老年朋友！' }
        ]
      },
      {
        id: 8,
        name: '江南水乡民宿',
        city: '苏州',
        address: '苏州市姑苏区平江路25号',
        phone: '0512-67888888',
        price_per_night: 398,
        rating: 4.5,
        review_count: 89,
        level: '民宿',
        elderly_friendly: 0,
        tags: ['临河观景', '免费茶室'],
        description: '适合喜欢安静的老人，但需上下楼梯。临河观景房让您感受江南水乡的韵味，免费茶室提供正宗的苏州茶点。',
        facilities: [
          { icon: '🏠', name: '临河客房' },
          { icon: '🍵', name: '茶室' },
          { icon: '🍽️', name: '餐厅' },
          { icon: 'Wi-Fi', name: '免费WiFi' }
        ],
        elderly_services: [
          '临河观景',
          '免费茶室',
          '苏州特色早餐',
          '景点讲解'
        ],
        reviews: [
          { name: '吴阿姨', date: '2026-04-27', rating: 4, content: '风景很美，就是楼梯有点陡。' },
          { name: '郑叔叔', date: '2026-04-24', rating: 5, content: '很有江南韵味，值得一住。' },
          { name: '冯女士', date: '2026-04-19', rating: 4, content: '位置很好，出门就是平江路。' }
        ]
      },
      {
        id: 9,
        name: '海滨疗养酒店',
        city: '三亚',
        address: '三亚市海棠湾北路1号',
        phone: '0898-88668888',
        price_per_night: 1280,
        rating: 4.9,
        review_count: 312,
        level: '海滨酒店',
        elderly_friendly: 1,
        tags: ['私人沙滩', '医疗中心', '恒温泳池'],
        description: '冬季候鸟老人首选。私人沙滩让您享受阳光海浪，恒温泳池全年可用，医疗中心提供健康保障。',
        facilities: [
          { icon: '🏖️', name: '私人沙滩' },
          { icon: '🏊', name: '恒温泳池' },
          { icon: '🍽️', name: '海鲜餐厅' },
          { icon: '🏥', name: '医疗中心' },
          { icon: '🌅', name: '观海露台' },
          { icon: '♿', name: '无障碍' }
        ],
        elderly_services: [
          '私人沙滩',
          '恒温泳池',
          '医疗中心',
          '养生SPA',
          '海景房',
          '紧急呼叫'
        ],
        reviews: [
          { name: '许阿姨', date: '2026-04-30', rating: 5, content: '每年冬天都来这儿，服务很好！' },
          { name: '杨叔叔', date: '2026-04-27', rating: 5, content: '沙滩很美，泳池很舒服。' },
          { name: '何女士', date: '2026-04-23', rating: 5, content: '医疗服务很专业，住着很放心。' }
        ]
      }
    ];

    const hotel = hotels.find(h => h.id === id) || hotels[0];
    this.setData({ hotel });
  },

  getStars: function(rating) {
    const stars = '★★★★★';
    const fullStars = Math.floor(rating);
    return stars.substring(0, fullStars) + '☆'.repeat(5 - fullStars);
  },

  toggleCollect: function() {
    const isCollected = !this.data.isCollected;
    this.setData({ isCollected });
    wx.showToast({
      title: isCollected ? '已收藏' : '已取消收藏',
      icon: 'none'
    });
  },

  makePhoneCall: function() {
    wx.makePhoneCall({
      phoneNumber: this.data.hotel.phone
    });
  },

  bookHotel: function() {
    wx.showModal({
      title: '预订确认',
      content: `您即将预订"${this.data.hotel.name}"，确认预订吗？`,
      success: (res) => {
        if (res.confirm) {
          wx.showToast({
            title: '预订成功',
            icon: 'success'
          });
        }
      }
    });
  }
});