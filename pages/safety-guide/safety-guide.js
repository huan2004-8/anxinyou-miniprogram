Page({
  data: {
    guides: [
      {
        id: 1,
        title: '出行准备',
        icon: '🎒',
        color: '#2EB89B',
        items: [
          { title: '证件准备', content: '携带身份证、老年证等有效证件' },
          { title: '药品准备', content: '准备常用药品和急救药品' },
          { title: '衣物准备', content: '根据目的地天气准备合适衣物' },
          { title: '通讯准备', content: '确保手机电量充足，携带充电宝' }
        ]
      },
      {
        id: 2,
        title: '旅途中注意',
        icon: '🚶',
        color: '#45B7D1',
        items: [
          { title: '安全第一', content: '遵守交通规则，注意脚下安全' },
          { title: '劳逸结合', content: '避免过度劳累，定时休息' },
          { title: '饮食卫生', content: '注意饮食卫生，不食用生冷食物' },
          { title: '保持联系', content: '随时与家人或团队保持联系' }
        ]
      },
      {
        id: 3,
        title: '住宿安全',
        icon: '🏨',
        color: '#96CEB4',
        items: [
          { title: '检查设施', content: '入住后检查房间设施是否完好' },
          { title: '保管财物', content: '贵重物品妥善保管' },
          { title: '熟悉环境', content: '熟悉酒店紧急出口位置' },
          { title: '夜间安全', content: '夜间出行注意安全，最好结伴' }
        ]
      },
      {
        id: 4,
        title: '紧急情况处理',
        icon: '🆘',
        color: '#FF6B6B',
        items: [
          { title: '医疗急救', content: '记住急救电话120，了解附近医院位置' },
          { title: '报警求助', content: '遇到危险及时拨打110报警' },
          { title: '联系家人', content: '保持家人紧急联系方式在手' },
          { title: '团队联系', content: '记住导游或领队的联系方式' }
        ]
      },
      {
        id: 5,
        title: '健康提示',
        icon: '💊',
        color: '#FFB800',
        items: [
          { title: '定时服药', content: '按时服用日常药物' },
          { title: '补充水分', content: '多喝水，保持身体水分' },
          { title: '注意保暖', content: '根据天气变化及时增减衣物' },
          { title: '适当运动', content: '适度活动，避免久坐' }
        ]
      },
      {
        id: 6,
        title: '旅游禁忌',
        icon: '⚠️',
        color: '#9B59B6',
        items: [
          { title: '景区规定', content: '遵守景区规定，不随意攀爬' },
          { title: '宗教场所', content: '尊重宗教信仰和习俗' },
          { title: '野生动物', content: '不随意投喂野生动物' },
          { title: '拍照规定', content: '注意拍照规定，保护文物' }
        ]
      }
    ],
    expandedGuide: null
  },

  toggleGuide: function(e) {
    const id = e.currentTarget.dataset.id;
    this.setData({
      expandedGuide: this.data.expandedGuide === id ? null : id
    });
  },

  onShareAppMessage: function() {
    return {
      title: '安心游 - 老年旅游安全指南',
      path: '/pages/safety-guide/safety-guide'
    };
  }
});