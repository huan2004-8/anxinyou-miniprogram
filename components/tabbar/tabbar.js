Component({
  properties: {
    currentIndex: {
      type: Number,
      value: 0
    }
  },

  data: {
    tabList: [
      {
        path: '/pages/home/home',
        text: '首页',
        icon: '🏠'
      },
      {
        path: '/pages/accommodation/accommodation',
        text: '住宿',
        icon: '🏨'
      },
      {
        path: '/pages/tour-group/tour-group',
        text: '出行',
        icon: '🚌'
      },
      {
        path: '/pages/my/my',
        text: '我的',
        icon: '👤'
      }
    ]
  },

  methods: {
    switchTab: function(e) {
      const index = e.currentTarget.dataset.index;
      const path = e.currentTarget.dataset.path;
      
      if (index === this.properties.currentIndex) {
        return;
      }

      wx.switchTab({
        url: path,
        success: () => {
          this.triggerEvent('change', { index });
        }
      });
    }
  }
});
