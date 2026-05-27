<template>
  <div class="container achievement-page">
    <div class="page-header">
      <h1>成就</h1>
      <p>记录你的文学之旅</p>
    </div>
    
    <div class="stats-card">
      <div class="stat-item">
        <span class="value">{{ userStats.articleCount || 0 }}</span>
        <span class="label">文章</span>
      </div>
      <div class="stat-item">
        <span class="value">{{ userStats.likeCount || 0 }}</span>
        <span class="label">获赞</span>
      </div>
      <div class="stat-item">
        <span class="value">{{ userStats.fansCount || 0 }}</span>
        <span class="label">粉丝</span>
      </div>
      <div class="stat-item">
        <span class="value">{{ signInfo.totalDays || 0 }}</span>
        <span class="label">签到</span>
      </div>
    </div>
    
    <div class="sign-card">
      <div class="sign-info">
        <p>连续签到 <strong>{{ signInfo.continuousDays || 0 }}</strong> 天</p>
        <p class="sub">累计签到 {{ signInfo.totalDays || 0 }} 天</p>
      </div>
      <button :disabled="signInfo.signedToday" @click="handleSign">
        {{ signInfo.signedToday ? '已签到' : '签到' }}
      </button>
    </div>
    
    <div class="achievement-section">
      <h2>成就徽章</h2>
      <div class="achievement-grid">
        <div class="achievement-item" v-for="a in achievements" :key="a.id" :class="{ unlocked: a.unlocked }">
          <div class="badge">{{ a.unlocked ? '✓' : '○' }}</div>
          <div class="info">
            <h4>{{ a.name }}</h4>
            <p>{{ a.description }}</p>
          </div>
        </div>
      </div>
      
      <div class="empty" v-if="achievements.length === 0">
        <p>暂无成就数据</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { useUserStore } from '@/stores/user'
import request from '@/utils/request'

const userStore = useUserStore()
const achievements = ref([])
const signInfo = ref({})
const userStats = ref({})

const loadAchievements = async () => {
  try {
    const res = await request.get('/achievement/list')
    achievements.value = res.data || []
  } catch (e) { achievements.value = [] }
}

const loadSignInfo = async () => {
  try {
    const res = await request.get('/achievement/sign/info')
    signInfo.value = res.data || {}
  } catch (e) { signInfo.value = {} }
}

const handleSign = async () => {
  try {
    await request.post('/achievement/sign')
    signInfo.value.signedToday = true
    signInfo.value.continuousDays = (signInfo.value.continuousDays || 0) + 1
    signInfo.value.totalDays = (signInfo.value.totalDays || 0) + 1
    ElMessage.success('签到成功')
  } catch (e) { ElMessage.error(e.message || '签到失败') }
}

onMounted(() => {
  userStats.value = userStore.userInfo || {}
  loadAchievements()
  loadSignInfo()
})
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.achievement-page { max-width: 700px; }

.page-header {
  text-align: center;
  padding: $spacing-lg 0 $spacing-xl;
  margin-bottom: $spacing-xl;
  border-bottom: 1px solid wabi-color(border-light);
  
  h1 { font-size: 22px; font-weight: 400; color: wabi-color(text-primary); letter-spacing: 2px; margin-bottom: $spacing-xs; }
  p { font-size: 13px; color: wabi-color(text-muted); }
}

.stats-card {
  @include wabi-card;
  padding: $spacing-xl;
  display: flex;
  justify-content: space-around;
  margin-bottom: $spacing-lg;
}

.stat-item {
  text-align: center;
  
  .value { display: block; font-size: 28px; color: wabi-color(text-primary); margin-bottom: $spacing-xs; }
  .label { font-size: 12px; color: wabi-color(text-muted); }
}

.sign-card {
  @include wabi-card;
  padding: $spacing-lg $spacing-xl;
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: $spacing-xl;
  
  .sign-info {
    p { font-size: 14px; color: wabi-color(text-primary); strong { color: wabi-color(accent); } }
    .sub { font-size: 12px; color: wabi-color(text-muted); margin-top: $spacing-xs; }
  }
  
  button {
    @include wabi-button-primary;
    padding: $spacing-sm $spacing-xl;
    &:disabled { opacity: 0.5; cursor: not-allowed; background-color: wabi-color(bg-tertiary); border-color: wabi-color(bg-tertiary); }
  }
}

.achievement-section {
  h2 {
    font-size: 15px;
    font-weight: 500;
    color: wabi-color(text-primary);
    margin-bottom: $spacing-md;
    padding-bottom: $spacing-sm;
    border-bottom: 1px solid wabi-color(border-light);
  }
}

.achievement-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: $spacing-md;
}

.achievement-item {
  @include wabi-card;
  padding: $spacing-md;
  display: flex;
  gap: $spacing-md;
  opacity: 0.5;
  
  &.unlocked { opacity: 1; }
  
  .badge {
    width: 36px;
    height: 36px;
    border: 1px solid wabi-color(border);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 14px;
    color: wabi-color(text-muted);
    flex-shrink: 0;
  }
  
  &.unlocked .badge {
    background-color: wabi-color(accent);
    border-color: wabi-color(accent);
    color: wabi-color(bg-main);
  }
  
  .info {
    h4 { font-size: 14px; font-weight: 500; color: wabi-color(text-primary); margin-bottom: 2px; }
    p { font-size: 12px; color: wabi-color(text-muted); }
  }
}

.empty {
  text-align: center;
  padding: $spacing-xl;
  color: wabi-color(text-muted);
  font-size: 13px;
}
</style>
