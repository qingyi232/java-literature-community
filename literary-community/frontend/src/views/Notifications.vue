<template>
  <div class="container notifications-page">
    <div class="page-header">
      <h1>通知</h1>
      <button v-if="notifications.length > 0" @click="markAllRead">全部已读</button>
    </div>
    
    <div class="notification-list">
      <div class="notification-item" v-for="n in notifications" :key="n.id" :class="{ unread: !n.isRead }" @click="handleClick(n)">
        <div class="avatar">
          <el-avatar :src="n.senderAvatar" :size="36">{{ n.senderName?.[0] || '墨' }}</el-avatar>
        </div>
        <div class="content">
          <p><strong>{{ n.senderName }}</strong> {{ n.content }}</p>
          <span class="time">{{ formatTime(n.createTime) }}</span>
        </div>
        <span class="dot" v-if="!n.isRead"></span>
      </div>
    </div>
    
    <div class="empty" v-if="notifications.length === 0">
      <p>暂无通知</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import request from '@/utils/request'

const router = useRouter()
const notifications = ref([])

const loadNotifications = async () => {
  try {
    const res = await request.get('/notification/list', { params: { page: 1, size: 50 } })
    notifications.value = res.data?.records || []
  } catch (e) { notifications.value = [] }
}

const markAllRead = async () => {
  try {
    await request.put('/notification/read/all')
    notifications.value.forEach(n => n.isRead = 1)
  } catch (e) {}
}

const handleClick = async (n) => {
  if (!n.isRead) {
    try {
      await request.put(`/notification/read/${n.id}`)
      n.isRead = 1
    } catch (e) {}
  }
  if (n.targetId) router.push(`/article/${n.targetId}`)
}

const formatTime = (time) => {
  if (!time) return ''
  const d = new Date(time)
  const now = new Date()
  const diff = now - d
  
  if (diff < 60000) return '刚刚'
  if (diff < 3600000) return `${Math.floor(diff / 60000)} 分钟前`
  if (diff < 86400000) return `${Math.floor(diff / 3600000)} 小时前`
  return `${d.getMonth() + 1}.${d.getDate()}`
}

onMounted(() => loadNotifications())
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.notifications-page { max-width: 600px; }

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: $spacing-xl;
  
  h1 { font-size: 22px; font-weight: 400; color: wabi-color(text-primary); letter-spacing: 2px; }
  
  button {
    @include wabi-button;
    padding: $spacing-xs $spacing-md;
    font-size: 12px;
  }
}

.notification-list {
  @include wabi-card;
}

.notification-item {
  display: flex;
  align-items: flex-start;
  gap: $spacing-md;
  padding: $spacing-md $spacing-lg;
  cursor: pointer;
  position: relative;
  transition: background-color $transition-base;
  
  &:hover { background-color: wabi-color(bg-secondary); }
  
  &:not(:last-child) { border-bottom: 1px solid wabi-color(border-light); }
  
  &.unread { background-color: rgba(139, 154, 124, 0.05); }
}

.content {
  flex: 1;
  
  p {
    font-size: 14px;
    color: wabi-color(text-secondary);
    line-height: 1.5;
    margin-bottom: $spacing-xs;
    
    strong { color: wabi-color(text-primary); }
  }
  
  .time { font-size: 12px; color: wabi-color(text-muted); }
}

.dot {
  width: 6px;
  height: 6px;
  background-color: wabi-color(accent);
  border-radius: 50%;
  flex-shrink: 0;
  margin-top: 6px;
}

.empty {
  @include wabi-card;
  text-align: center;
  padding: $spacing-2xl;
  color: wabi-color(text-muted);
  font-size: 13px;
}
</style>
