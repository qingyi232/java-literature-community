<template>
  <div class="layout">
    <!-- 水墨晕染装饰 -->
    <div class="ink-decorations">
      <div class="ink-wash ink-1"></div>
      <div class="ink-wash ink-2"></div>
    </div>
    
    <header class="header">
      <div class="header-inner">
        <div class="logo" @click="router.push('/')">
          <span class="logo-text">墨</span>
          <span class="logo-sub">文学社区</span>
        </div>
        
        <div class="search-box">
          <input 
            v-model="searchKeyword" 
            placeholder="搜索..." 
            @keyup.enter="handleSearch"
          />
        </div>
        
        <nav class="nav">
          <router-link to="/" class="nav-item">首页</router-link>
          <router-link to="/circle" class="nav-item">圈子</router-link>
          <router-link to="/write" v-if="userStore.isLoggedIn()" class="nav-item">写作</router-link>
        </nav>
        
        <div class="user-area" v-if="userStore.isLoggedIn()">
          <div class="notification-btn" @click="router.push('/notifications')">
            <span class="dot" v-if="unreadCount > 0"></span>
            通知
          </div>
          <el-dropdown>
            <div class="user-trigger">
              <el-avatar :src="userStore.userInfo?.avatar" :size="32">
                {{ userStore.userInfo?.nickname?.[0] || '墨' }}
              </el-avatar>
            </div>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item @click="router.push(`/user/${userStore.userInfo?.id}`)">
                  个人主页
                </el-dropdown-item>
                <el-dropdown-item @click="router.push('/collections')">我的收藏</el-dropdown-item>
                <el-dropdown-item @click="router.push('/drafts')">草稿箱</el-dropdown-item>
                <el-dropdown-item @click="router.push('/achievement')">成就</el-dropdown-item>
                <el-dropdown-item @click="router.push('/settings')">设置</el-dropdown-item>
                <el-dropdown-item divided @click="handleLogout">退出</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
        
        <div class="auth-area" v-else>
          <span class="auth-link" @click="router.push('/login')">登录</span>
          <span class="auth-divider">/</span>
          <span class="auth-link" @click="router.push('/register')">注册</span>
        </div>
      </div>
    </header>
    
    <main class="main">
      <router-view />
    </main>
    
    <footer class="footer">
      <p>墨 · 文学社区</p>
      <p class="sub">以文会友，静心而作</p>
    </footer>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, watch } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'
import request from '@/utils/request'
import { connectWebSocket, disconnectWebSocket } from '@/utils/websocket'

const router = useRouter()
const userStore = useUserStore()
const searchKeyword = ref('')
const unreadCount = ref(0)

const handleSearch = () => {
  if (searchKeyword.value.trim()) {
    router.push({ path: '/search', query: { keyword: searchKeyword.value } })
    searchKeyword.value = ''
  }
}

const handleLogout = () => {
  disconnectWebSocket()
  userStore.logout()
  router.push('/')
}

const getUnreadCount = async () => {
  if (!userStore.isLoggedIn()) return
  try {
    const res = await request.get('/notification/unread/count')
    unreadCount.value = res.data || 0
  } catch (e) {
    unreadCount.value = 0
  }
}

onMounted(async () => {
  if (userStore.isLoggedIn()) {
    try {
      await userStore.getUserInfo()
      getUnreadCount()
      if (userStore.userInfo?.id) {
        connectWebSocket(userStore.userInfo.id)
      }
    } catch (e) {
      console.error(e)
    }
  }
})

onUnmounted(() => {
  disconnectWebSocket()
})

watch(() => userStore.userInfo, (newVal) => {
  if (newVal?.id) {
    connectWebSocket(newVal.id)
  }
})
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.layout {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  position: relative;
}

// 水墨装饰
.ink-decorations {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  pointer-events: none;
  z-index: 0;
  overflow: hidden;
}

.ink-wash {
  position: absolute;
  border-radius: 50%;
  
  &.ink-1 {
    width: 300px;
    height: 300px;
    top: -100px;
    right: -100px;
    background: radial-gradient(
      ellipse at center,
      rgba(139, 154, 124, 0.06) 0%,
      transparent 70%
    );
  }
  
  &.ink-2 {
    width: 400px;
    height: 400px;
    bottom: -150px;
    left: -150px;
    background: radial-gradient(
      ellipse at center,
      rgba(181, 160, 137, 0.05) 0%,
      transparent 70%
    );
  }
}

// 头部
.header {
  position: sticky;
  top: 0;
  z-index: 100;
  background-color: rgba(247, 245, 240, 0.95);
  backdrop-filter: blur(8px);
  border-bottom: 1px solid wabi-color(border-light);
}

.header-inner {
  max-width: 1100px;
  margin: 0 auto;
  padding: 0 $spacing-lg;
  height: 60px;
  display: flex;
  align-items: center;
  gap: $spacing-xl;
}

.logo {
  display: flex;
  align-items: baseline;
  gap: $spacing-sm;
  cursor: pointer;
  
  .logo-text {
    font-size: 28px;
    font-weight: 600;
    color: wabi-color(text-primary);
  }
  
  .logo-sub {
    font-size: 13px;
    color: wabi-color(text-muted);
    letter-spacing: 2px;
  }
}

.search-box {
  input {
    @include wabi-input;
    width: 200px;
    border-radius: $radius-sm;
    
    &:focus {
      width: 260px;
    }
  }
}

.nav {
  display: flex;
  gap: $spacing-lg;
  
  .nav-item {
    font-size: 14px;
    color: wabi-color(text-secondary);
    padding: $spacing-xs 0;
    border-bottom: 1px solid transparent;
    transition: all $transition-base;
    
    &:hover,
    &.router-link-active {
      color: wabi-color(text-primary);
      border-bottom-color: wabi-color(accent);
    }
  }
}

.user-area {
  margin-left: auto;
  display: flex;
  align-items: center;
  gap: $spacing-md;
}

.notification-btn {
  position: relative;
  font-size: 13px;
  color: wabi-color(text-secondary);
  cursor: pointer;
  padding: $spacing-xs $spacing-sm;
  transition: color $transition-base;
  
  &:hover {
    color: wabi-color(text-primary);
  }
  
  .dot {
    position: absolute;
    top: 0;
    right: 0;
    width: 6px;
    height: 6px;
    background-color: wabi-color(error);
    border-radius: 50%;
  }
}

.user-trigger {
  cursor: pointer;
}

.auth-area {
  margin-left: auto;
  font-size: 13px;
  color: wabi-color(text-secondary);
  
  .auth-link {
    cursor: pointer;
    transition: color $transition-base;
    
    &:hover {
      color: wabi-color(text-primary);
    }
  }
  
  .auth-divider {
    margin: 0 $spacing-sm;
    color: wabi-color(text-muted);
  }
}

// 主内容
.main {
  flex: 1;
  padding: $spacing-xl 0;
  position: relative;
  z-index: 1;
}

// 页脚
.footer {
  text-align: center;
  padding: $spacing-xl;
  border-top: 1px solid wabi-color(border-light);
  
  p {
    font-size: 14px;
    color: wabi-color(text-secondary);
    letter-spacing: 2px;
  }
  
  .sub {
    font-size: 12px;
    color: wabi-color(text-muted);
    margin-top: $spacing-xs;
  }
}
</style>
