Component({
  data: {
    selected: 0,
    color: "#999999",
    selectedColor: "#2EB89B",
    list: [
      {
        pagePath: "/pages/home/home",
        text: "首页",
        iconPath: "/assets/shouye1.jpg",
        selectedIconPath: "/assets/shouye2.jpg"
      },
      {
        pagePath: "/pages/accommodation/accommodation",
        text: "住宿",
        iconPath: "/assets/zhusu1.jpg",
        selectedIconPath: "/assets/zhusu2.jpg"
      },
      {
        pagePath: "/pages/tour-group/tour-group",
        text: "出行",
        iconPath: "/assets/chuxing1.jpg",
        selectedIconPath: "/assets/chuxing2.jpg"
      },
      {
        pagePath: "/pages/my/my",
        text: "我的",
        iconPath: "/assets/wode1.jpg",
        selectedIconPath: "/assets/wode2.jpg"
      }
    ]
  },
  attached() {
    this.updateIndex()
  },
  methods: {
    switchTab(e) {
      const data = e.currentTarget.dataset
      const url = data.path
      wx.switchTab({ url })
    },
    updateIndex() {
      const pages = getCurrentPages()
      const currentPage = pages[pages.length - 1]
      const currentPath = currentPage.route
      const index = this.data.list.findIndex(item => item.pagePath === '/' + currentPath)
      if (index > -1) {
        this.setData({ selected: index })
      }
    }
  }
})
