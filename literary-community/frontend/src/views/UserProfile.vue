<template>
  <div class="container profile-page">
    <div class="profile-header" v-if="user">
      <div class="avatar-section">
        <el-avatar :src="user.avatar" :size="80">{{ user.nickname?.[0] || '墨' }}</el-avatar>
      </div>
      <div class="info-section">
        <h1>{{ user.nickname }}</h1>
        <p class="bio">{{ user.bio || '这个人很懒，什么都没写' }}</p>
        <div class="stats">
          <span><strong>{{ user.articleCount || 0 }}</strong> 文章</span>
          <span><strong>{{ user.fansCount || 0 }}</strong> 粉丝</span>
          <span><strong>{{ user.followCount || 0 }}</strong> 关注</span>
          <span><strong>{{ user.likeCount || 0 }}</strong> 获赞</span>
        </div>
      </div>
      <div class="action-section" v-if="!isMe">
        <button :class="{ active: user.isFollowed }" @click="toggleFollow">
          {{ user.isFollowed ? '已关注' : '关注' }}
        </button>
      </div>
    </div>
    
    <div class="profile-content">
      <div class="tabs">
        <span class="tab-item" :class="{ active: tab === 'articles' }" @click="switchTab('articles')">文章</span>
        <span class="tab-divider">·</span>
        <span class="tab-item" :class="{ active: tab === 'follows' }" @click="switchTab('follows')">关注 {{ user?.followCount || 0 }}</span>
        <span class="tab-divider">·</span>
        <span class="tab-item" :class="{ active: tab === 'fans' }" @click="switchTab('fans')">粉丝 {{ user?.fansCount || 0 }}</span>
      </div>
      
      <div class="article-list" v-if="tab === 'articles'">
        <ArticleCard v-for="article in articles" :key="article.id" :article="article" />
        <div class="empty" v-if="articles.length === 0">暂无文章</div>
      </div>
      
      <div class="user-list" v-if="tab === 'follows'">
        <div class="user-item" v-for="u in followList" :key="u.id" @click="router.push(`/user/${u.id}`)">
          <el-avatar :src="u.avatar" :size="40">{{ u.nickname?.[0] || '墨' }}</el-avatar>
          <div class="user-info">
            <span class="name">{{ u.nickname }}</span>
            <span class="desc">{{ u.bio || '这个人很懒，什么都没写' }}</span>
          </div>
        </div>
        <div class="empty" v-if="followList.length === 0">暂无关注</div>
      </div>
      
      <div class="user-list" v-if="tab === 'fans'">
        <div class="user-item" v-for="u in fansList" :key="u.id" @click="router.push(`/user/${u.id}`)">
          <el-avatar :src="u.avatar" :size="40">{{ u.nickname?.[0] || '墨' }}</el-avatar>
          <div class="user-info">
            <span class="name">{{ u.nickname }}</span>
            <span class="desc">{{ u.bio || '这个人很懒，什么都没写' }}</span>
          </div>
        </div>
        <div class="empty" v-if="fansList.length === 0">暂无粉丝</div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useUserStore } from '@/stores/user'
import request from '@/utils/request'
import ArticleCard from '@/components/ArticleCard.vue'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()

const user = ref(null)
const articles = ref([])
const followList = ref([])
const fansList = ref([])
const tab = ref('articles')

const isMe = computed(() => userStore.userInfo?.id == route.params.id)

const loadUser = async () => {
  try {
    const res = await request.get(`/user/info/${route.params.id}`)
    user.value = res.data
  } catch (e) {
    ElMessage.error('用户不存在')
    router.push('/')
  }
}

const loadArticles = async () => {
  try {
    const res = await request.get(`/article/user/${route.params.id}`, { params: { page: 1, size: 20 } })
    articles.value = res.data?.records || []
  } catch (e) { articles.value = [] }
}

const loadFollowList = async () => {
  try {
    const res = await request.get(`/user/follow/list/${route.params.id}`)
    followList.value = res.data || []
  } catch (e) { followList.value = [] }
}

const loadFansList = async () => {
  try {
    const res = await request.get(`/user/fans/list/${route.params.id}`)
    fansList.value = res.data || []
  } catch (e) { fansList.value = [] }
}

const switchTab = (t) => {
  tab.value = t
  if (t === 'follows' && followList.value.length === 0) loadFollowList()
  if (t === 'fans' && fansList.value.length === 0) loadFansList()
}

const toggleFollow = async () => {
  if (!userStore.isLoggedIn()) { router.push('/login'); return }
  try {
    if (user.value.isFollowed) {
      await request.delete(`/user/follow/${user.value.id}`)
      user.value.isFollowed = false
      user.value.fansCount--
    } else {
      await request.post(`/user/follow/${user.value.id}`)
      user.value.isFollowed = true
      user.value.fansCount++
    }
  } catch (e) { ElMessage.error(e.message || '操作失败') }
}

watch(() => route.params.id, () => { loadUser(); loadArticles(); followList.value = []; fansList.value = []; tab.value = 'articles' })
onMounted(() => { loadUser(); loadArticles() })
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.profile-page { max-width: 800px; }

.profile-header {
  @include wabi-card;
  padding: $spacing-xl;
  display: flex;
  gap: $spacing-xl;
  align-items: flex-start;
  margin-bottom: $spacing-xl;
}

.avatar-section { flex-shrink: 0; }

.info-section {
  flex: 1;
  
  h1 { font-size: 22px; font-weight: 500; color: wabi-color(text-primary); margin-bottom: $spacing-xs; }
  .bio { font-size: 13px; color: wabi-color(text-secondary); margin-bottom: $spacing-md; }
  
  .stats {
    display: flex; gap: $spacing-lg;
    font-size: 13px; color: wabi-color(text-muted);
    strong { color: wabi-color(text-primary); margin-right: 2px; }
  }
}

.action-section {
  button {
    @include wabi-button;
    padding: $spacing-xs $spacing-lg;
    font-size: 13px;
    &.active { background-color: wabi-color(bg-secondary); }
  }
}

.profile-content {
  @include wabi-card;
  padding: $spacing-xl;
}

.tabs {
  margin-bottom: $spacing-lg;
  padding-bottom: $spacing-md;
  border-bottom: 1px solid wabi-color(border-light);
  
  .tab-item {
    font-size: 14px; color: wabi-color(text-muted); cursor: pointer;
    padding-bottom: $spacing-xs; border-bottom: 1px solid transparent;
    &.active { color: wabi-color(text-primary); border-bottom-color: wabi-color(accent); }
  }
  
  .tab-divider { margin: 0 $spacing-md; color: wabi-color(text-muted); }
}

.user-list {
  .user-item {
    display: flex;
    align-items: center;
    gap: $spacing-md;
    padding: $spacing-md 0;
    cursor: pointer;
    transition: background-color $transition-base;
    
    &:not(:last-child) { border-bottom: 1px solid wabi-color(border-light); }
    &:hover { .name { color: wabi-color(accent); } }
  }
  
  .user-info {
    flex: 1;
    min-width: 0;
    
    .name { display: block; font-size: 14px; color: wabi-color(text-primary); font-weight: 500; transition: color $transition-base; }
    .desc { display: block; font-size: 12px; color: wabi-color(text-muted); margin-top: 2px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  }
}

.empty { text-align: center; padding: $spacing-xl; color: wabi-color(text-muted); font-size: 13px; }
</style>
