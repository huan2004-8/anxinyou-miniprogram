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
        pagePath: "/pages/home/home",
        text: "首页",
        iconPath: "assets/shouye1.jpg",
        selectedIconPath: "assets/shouye2.jpg"
      },
      {
        pagePath: "/pages/accommodation/accommodation",
        text: "住宿",
        iconPath: "assets/zhusu1.jpg",
        selectedIconPath: "assets/zhusu2.jpg"
      },
      {
        pagePath: "/pages/tour-group/tour-group",
        text: "出行",
        iconPath: "assets/chuxing1.jpg",
        selectedIconPath: "assets/chuxing2.jpg"
      },
      {
        pagePath: "/pages/my/my",
        text: "我的",
        iconPath: "assets/wode1.jpg",
        selectedIconPath: "assets/wode2.jpg"
      }
    ]
  },

  methods: {
    switchTab(e) {
      const index = e.currentTarget.dataset.index;
      const pagePath = this.data.tabList[index].pagePath;
      
      if (index !== this.properties.currentIndex) {
        wx.switchTab({
          url: pagePath
        });
      }
    }
  }
});