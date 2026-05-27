import { defineStore } from 'pinia'
import { ref } from 'vue'
import request from '@/utils/request'

export const useUserStore = defineStore('user', () => {
  const token = ref(localStorage.getItem('token') || '')
  const userInfo = ref(null)

  const setToken = (newToken) => {
    token.value = newToken
    localStorage.setItem('token', newToken)
  }

  const login = async (data) => {
    const res = await request.post('/user/login', data)
    setToken(res.data)
    await getUserInfo()
    return res
  }

  const register = async (data) => {
    const res = await request.post('/user/register', data)
    setToken(res.data)
    await getUserInfo()
    return res
  }

  const getUserInfo = async () => {
    if (!token.value) return
    const res = await request.get('/user/info')
    userInfo.value = res.data
    return res.data
  }

  const logout = () => {
    token.value = ''
    userInfo.value = null
    localStorage.removeItem('token')
  }

  const isLoggedIn = () => {
    return !!token.value
  }

  return {
    token,
    userInfo,
    setToken,
    login,
    register,
    getUserInfo,
    logout,
    isLoggedIn
  }
})
