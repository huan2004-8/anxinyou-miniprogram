Page({
  data: {
    userId: null,
    hotelFavorites: [],
    homestayFavorites: [],
    tourFavorites: [],
    hotels: {},
    homestays: {},
    tourGroups: {}
  },

  onLoad: function(options) {
    const user = wx.getStorageSync('user')
    if (user && user.id) {
      this.setData({
        userId: user.id
      })
      this.loadFavorites()
    }
  },

  loadFavorites: function() {
    const userId = this.data.userId
    if (!userId) return

    wx.showLoading({
      title: '加载中...'
    })

    wx.request({
      url: `http://127.0.0.1:5000/api/favorites?user_id=${userId}`,
      method: 'GET',
      success: (res) => {
        if (res.data && res.data.favorites) {
          this.processFavorites(res.data.favorites)
        }
        wx.hideLoading()
      },
      fail: () => {
        wx.hideLoading()
        wx.showToast({
          title: '获取收藏失败',
          icon: 'none'
        })
      }
    })
  },

  processFavorites: function(favorites) {
    const hotelIds = []
    const homestayIds = []
    const tourIds = []

    favorites.forEach(fav => {
      if (fav.favorite_type === 'hotel') {
        hotelIds.push(fav.favorite_id)
      } else if (fav.favorite_type === 'homestay') {
        homestayIds.push(fav.favorite_id)
      } else if (fav.favorite_type === 'tour_group') {
        tourIds.push(fav.favorite_id)
      }
    })

    if (hotelIds.length > 0) {
      this.loadHotels(hotelIds)
    }
    if (homestayIds.length > 0) {
      this.loadHomestays(homestayIds)
    }
    if (tourIds.length > 0) {
      this.loadTourGroups(tourIds)
    }
  },

  loadHotels: function(ids) {
    wx.request({
      url: 'http://127.0.0.1:5000/api/hotels',
      method: 'GET',
      success: (res) => {
        if (res.data && res.data.hotels) {
          const hotels = {}
          res.data.hotels.forEach(h => {
            hotels[h.id] = h
          })
          this.setData({
            hotels: hotels
          })
          this.updateHotelFavorites(ids, hotels)
        }
      }
    })
  },

  loadHomestays: function(ids) {
    wx.request({
      url: 'http://127.0.0.1:5000/api/homestays',
      method: 'GET',
      success: (res) => {
        if (res.data && res.data.homestays) {
          const homestays = {}
          res.data.homestays.forEach(h => {
            homestays[h.id] = h
          })
          this.setData({
            homestays: homestays
          })
          this.updateHomestayFavorites(ids, homestays)
        }
      }
    })
  },

  loadTourGroups: function(ids) {
    wx.request({
      url: 'http://127.0.0.1:5000/api/tour-groups',
      method: 'GET',
      success: (res) => {
        if (res.data && res.data.tour_groups) {
          const tourGroups = {}
          res.data.tour_groups.forEach(t => {
            tourGroups[t.id] = t
          })
          this.setData({
            tourGroups: tourGroups
          })
          this.updateTourFavorites(ids, tourGroups)
        }
      }
    })
  },

  updateHotelFavorites: function(ids, hotels) {
    const favorites = ids.map(id => {
      return hotels[id] ? { id: id, name: hotels[id].name } : null
    }).filter(item => item)
    this.setData({
      hotelFavorites: favorites
    })
    this.checkEmpty()
  },

  updateHomestayFavorites: function(ids, homestays) {
    const favorites = ids.map(id => {
      return homestays[id] ? { id: id, name: homestays[id].name } : null
    }).filter(item => item)
    this.setData({
      homestayFavorites: favorites
    })
    this.checkEmpty()
  },

  updateTourFavorites: function(ids, tourGroups) {
    const favorites = ids.map(id => {
      return tourGroups[id] ? { id: id, name: tourGroups[id].name } : null
    }).filter(item => item)
    this.setData({
      tourFavorites: favorites
    })
    this.checkEmpty()
  },

  checkEmpty: function() {
    const { hotelFavorites, homestayFavorites, tourFavorites } = this.data
    const isEmpty = hotelFavorites.length === 0 && 
                    homestayFavorites.length === 0 && 
                    tourFavorites.length === 0
    this.setData({
      isEmpty: isEmpty
    })
  },

  removeFavorite: function(e) {
    const id = e.currentTarget.dataset.id
    const type = e.currentTarget.dataset.type
    
    wx.showModal({
      title: '取消收藏',
      content: '确定要取消收藏吗？',
      success: (res) => {
        if (res.confirm) {
          this.deleteFavorite(id, type)
        }
      }
    })
  },

  deleteFavorite: function(favoriteId, favoriteType) {
    const userId = this.data.userId
    
    wx.request({
      url: 'http://127.0.0.1:5000/api/favorites',
      method: 'DELETE',
      data: {
        user_id: userId,
        favorite_type: favoriteType,
        favorite_id: favoriteId
      },
      success: (res) => {
        if (res.data && res.data.message) {
          wx.showToast({
            title: '取消收藏成功',
            icon: 'success'
          })
          this.loadFavorites()
        }
      },
      fail: () => {
        wx.showToast({
          title: '取消收藏失败',
          icon: 'none'
        })
      }
    })
  }
});