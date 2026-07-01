Page({
  data: {
    currentTab: 'subway'
  },

  onLoad: function() {
  },

  switchTab: function(e) {
    const tab = e.currentTarget.dataset.tab;
    this.setData({
      currentTab: tab
    });
    wx.showToast({
      title: tab === 'subway' ? '已切换到地铁' : '已切换到公交',
      icon: 'none'
    });
  },

  goToSubwayMap: function() {
    wx.showModal({
      title: '地铁路线图',
      content: '地铁路线图功能开发中，敬请期待！',
      showCancel: false
    });
  },

  goToRealTimeSubway: function() {
    wx.showModal({
      title: '实时地铁',
      content: '实时地铁功能开发中，敬请期待！',
      showCancel: false
    });
  },

  goToRouteNavigation: function() {
    wx.showModal({
      title: '路线导航',
      content: '路线导航功能开发中，敬请期待！',
      showCancel: false
    });
  },

  searchSubwayStation: function() {
    wx.showModal({
      title: '站点查询',
      content: '地铁站点查询功能开发中，敬请期待！',
      showCancel: false
    });
  },

  searchSubwayLine: function() {
    wx.showModal({
      title: '线路查询',
      content: '地铁线路查询功能开发中，敬请期待！',
      showCancel: false
    });
  },

  searchSubwayTransfer: function() {
    wx.showModal({
      title: '换乘查询',
      content: '地铁换乘查询功能开发中，敬请期待！',
      showCancel: false
    });
  },

  searchSubwaySchedule: function() {
    wx.showModal({
      title: '时刻表',
      content: '地铁时刻表功能开发中，敬请期待！',
      showCancel: false
    });
  },

  goToBusMap: function() {
    wx.showModal({
      title: '公交线路图',
      content: '公交线路图功能开发中，敬请期待！',
      showCancel: false
    });
  },

  goToRealTimeBus: function() {
    wx.showModal({
      title: '实时公交',
      content: '实时公交功能开发中，敬请期待！',
      showCancel: false
    });
  },

  goToBusNavigation: function() {
    wx.showModal({
      title: '公交导航',
      content: '公交导航功能开发中，敬请期待！',
      showCancel: false
    });
  },

  searchBusLine: function() {
    wx.showModal({
      title: '线路查询',
      content: '公交线路查询功能开发中，敬请期待！',
      showCancel: false
    });
  },

  searchBusStation: function() {
    wx.showModal({
      title: '站点查询',
      content: '公交站点查询功能开发中，敬请期待！',
      showCancel: false
    });
  },

  searchBusTransfer: function() {
    wx.showModal({
      title: '换乘方案',
      content: '公交换乘方案功能开发中，敬请期待！',
      showCancel: false
    });
  },

  searchBusSchedule: function() {
    wx.showModal({
      title: '发车时间',
      content: '公交发车时间功能开发中，敬请期待！',
      showCancel: false
    });
  }
});
