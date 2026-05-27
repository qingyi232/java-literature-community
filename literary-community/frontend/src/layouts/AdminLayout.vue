<template>
  <div class="admin-layout">
    <aside class="sidebar">
      <div class="logo">
        <span>墨</span>
        <small>管理后台</small>
      </div>
      
      <nav class="nav">
        <router-link to="/admin/dashboard" class="nav-item">仪表盘</router-link>
        <router-link to="/admin/users" class="nav-item">用户管理</router-link>
        <router-link to="/admin/articles" class="nav-item">文章管理</router-link>
        <router-link to="/admin/comments" class="nav-item">评论管理</router-link>
        <router-link to="/admin/circles" class="nav-item">圈子管理</router-link>
        <router-link to="/admin/categories" class="nav-item">分类管理</router-link>
        <router-link to="/admin/reports" class="nav-item">举报管理</router-link>
      </nav>
      
      <div class="sidebar-footer">
        <span @click="handleLogout">退出登录</span>
      </div>
    </aside>
    
    <main class="main">
      <header class="header">
        <h2>{{ $route.meta.title || '管理后台' }}</h2>
        <div class="admin-info">
          <span>{{ adminInfo?.nickname || 'Admin' }}</span>
        </div>
      </header>
      
      <div class="content">
        <router-view />
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import request from '@/utils/request'

const router = useRouter()
const adminInfo = ref(null)

const handleLogout = () => {
  localStorage.removeItem('adminToken')
  router.push('/login')
}

onMounted(async () => {
  try {
    const res = await request.get('/admin/info')
    adminInfo.value = res.data
  } catch (e) {
    adminInfo.value = { nickname: 'Admin' }
  }
})
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.admin-layout {
  display: flex;
  min-height: 100vh;
  background-color: wabi-color(bg-secondary);
}

.sidebar {
  width: 200px;
  background-color: wabi-color(bg-main);
  border-right: 1px solid wabi-color(border-light);
  display: flex;
  flex-direction: column;
  @include paper-texture;
}

.logo {
  padding: $spacing-xl $spacing-lg;
  text-align: center;
  border-bottom: 1px solid wabi-color(border-light);
  
  span { display: block; font-size: 28px; color: wabi-color(text-primary); }
  small { font-size: 11px; color: wabi-color(text-muted); letter-spacing: 2px; }
}

.nav {
  flex: 1;
  padding: $spacing-md;
  
  .nav-item {
    display: block;
    padding: $spacing-sm $spacing-md;
    margin-bottom: $spacing-xs;
    font-size: 13px;
    color: wabi-color(text-secondary);
    border-radius: $radius-sm;
    transition: all $transition-base;
    
    &:hover { background-color: wabi-color(bg-secondary); color: wabi-color(text-primary); }
    &.router-link-active { background-color: wabi-color(accent); color: wabi-color(bg-main); }
  }
}

.sidebar-footer {
  padding: $spacing-lg;
  border-top: 1px solid wabi-color(border-light);
  
  span {
    font-size: 12px;
    color: wabi-color(text-muted);
    cursor: pointer;
    &:hover { color: wabi-color(error); }
  }
}

.main {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.header {
  height: 56px;
  padding: 0 $spacing-xl;
  background-color: wabi-color(bg-main);
  border-bottom: 1px solid wabi-color(border-light);
  display: flex;
  justify-content: space-between;
  align-items: center;
  
  h2 { font-size: 15px; font-weight: 500; color: wabi-color(text-primary); }
  .admin-info { font-size: 13px; color: wabi-color(text-secondary); }
}

.content {
  flex: 1;
  padding: $spacing-xl;
  overflow: auto;
  min-width: 0;
}
</style>
