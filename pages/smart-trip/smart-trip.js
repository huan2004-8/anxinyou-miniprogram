Page({
  data: {
    trips: [],
    selectedTrip: null,
    showDetail: false
  },

  onLoad: function() {
    this.loadTrips();
  },

  loadTrips: function() {
    const mockTrips = [
      {
        id: 1,
        name: '海南三亚五日游',
        status: 'upcoming',
        startDate: '2026-05-20',
        endDate: '2026-05-24',
        destination: '海南三亚',
        hotel: '海滨疗养酒店',
        progress: 0,
        days: [
          { day: 1, title: '抵达三亚', activity: '接机入住酒店，休息调整', time: '09:00-12:00' },
          { day: 2, title: '海滩游玩', activity: '三亚湾沙滩漫步，欣赏日落', time: '08:00-18:00' },
          { day: 3, title: '景点游览', activity: '蜈支洲岛一日游', time: '07:30-18:30' },
          { day: 4, title: '休闲疗养', activity: '酒店温泉放松，养生SPA', time: '09:00-16:00' },
          { day: 5, title: '返程', activity: '送机返程', time: '08:00-11:00' }
        ]
      },
      {
        id: 2,
        name: '北京文化之旅',
        status: 'completed',
        startDate: '2026-04-10',
        endDate: '2026-04-14',
        destination: '北京',
        hotel: '颐和康养中心',
        progress: 100,
        days: [
          { day: 1, title: '抵达北京', activity: '接机入住，自由活动', time: '10:00-18:00' },
          { day: 2, title: '故宫游览', activity: '故宫深度讲解游览', time: '08:30-16:00' },
          { day: 3, title: '颐和园', activity: '颐和园皇家园林游览', time: '08:30-16:00' },
          { day: 4, title: '长城', activity: '八达岭长城游览', time: '07:30-17:00' },
          { day: 5, title: '返程', activity: '送机返程', time: '08:00-11:00' }
        ]
      },
      {
        id: 3,
        name: '苏州园林休闲游',
        status: 'planned',
        startDate: '2026-06-01',
        endDate: '2026-06-04',
        destination: '江苏苏州',
        hotel: '江南水乡民宿',
        progress: 0,
        days: [
          { day: 1, title: '抵达苏州', activity: '入住民宿，平江路漫步', time: '14:00-18:00' },
          { day: 2, title: '园林游览', activity: '拙政园、狮子林', time: '08:30-17:00' },
          { day: 3, title: '水乡风情', activity: '周庄古镇一日游', time: '08:00-18:00' },
          { day: 4, title: '返程', activity: '送站返程', time: '09:00-12:00' }
        ]
      }
    ];

    this.setData({
      trips: mockTrips
    });
  },

  showTripDetail: function(e) {
    const id = e.currentTarget.dataset.id;
    const trip = this.data.trips.find(t => t.id === id);
    this.setData({
      selectedTrip: trip,
      showDetail: true
    });
  },

  closeDetail: function() {
    this.setData({
      showDetail: false,
      selectedTrip: null
    });
  },

  getStatusText: function(status) {
    const texts = {
      'upcoming': '即将出发',
      'completed': '已完成',
      'planned': '计划中'
    };
    return texts[status] || status;
  },

  getStatusColor: function(status) {
    const colors = {
      'upcoming': '#2EB89B',
      'completed': '#999999',
      'planned': '#FFB800'
    };
    return colors[status] || '#333';
  }
});