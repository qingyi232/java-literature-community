<template>
  <div class="container circle-detail">
    <div class="circle-header" v-if="circle">
      <div class="header-content">
        <h1>{{ circle.name }}</h1>
        <p class="desc">{{ circle.description || '暂无简介' }}</p>
        <div class="stats">
          <span>{{ circle.memberCount || 0 }} 成员</span>
          <span>{{ circle.articleCount || 0 }} 文章</span>
        </div>
      </div>
      <div class="header-action">
        <button :class="{ active: circle.isJoined }" @click="toggleJoin">
          {{ circle.isJoined ? '已加入' : '加入' }}
        </button>
      </div>
    </div>
    
    <div class="circle-content">
      <div class="tabs">
        <span class="tab-item active">文章</span>
      </div>
      
      <div class="article-list">
        <ArticleCard v-for="article in articles" :key="article.id" :article="article" />
      </div>
      
      <div class="empty" v-if="articles.length === 0">
        <p>暂无文章</p>
        <p class="sub">成为第一个发布者</p>
      </div>
      
      <div class="pagination" v-if="total > 10">
        <el-pagination v-model:current-page="page" :page-size="10" :total="total" layout="prev, pager, next" @current-change="loadArticles" />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useUserStore } from '@/stores/user'
import request from '@/utils/request'
import ArticleCard from '@/components/ArticleCard.vue'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()

const circle = ref(null)
const articles = ref([])
const page = ref(1)
const total = ref(0)

const loadCircle = async () => {
  try {
    const res = await request.get(`/circle/detail/${route.params.id}`)
    circle.value = res.data
  } catch (e) {
    ElMessage.error('圈子不存在')
    router.push('/circle')
  }
}

const loadArticles = async () => {
  try {
    const res = await request.get('/article/list', { params: { page: page.value, size: 10, circleId: route.params.id } })
    articles.value = res.data?.records || []
    total.value = res.data?.total || 0
  } catch (e) { articles.value = [] }
}

const toggleJoin = async () => {
  if (!userStore.isLoggedIn()) { router.push('/login'); return }
  try {
    if (circle.value.isJoined) {
      await request.delete(`/circle/quit/${circle.value.id}`)
      circle.value.isJoined = false
      circle.value.memberCount--
    } else {
      await request.post(`/circle/join/${circle.value.id}`)
      circle.value.isJoined = true
      circle.value.memberCount++
    }
  } catch (e) { ElMessage.error(e.message || '操作失败') }
}

watch(() => route.params.id, () => { loadCircle(); loadArticles() })
onMounted(() => { loadCircle(); loadArticles() })
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.circle-detail { max-width: 800px; }

.circle-header {
  @include wabi-card;
  padding: $spacing-xl;
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: $spacing-xl;
}

.header-content {
  h1 { font-size: 24px; font-weight: 500; color: wabi-color(text-primary); margin-bottom: $spacing-sm; }
  .desc { font-size: 14px; color: wabi-color(text-secondary); margin-bottom: $spacing-md; line-height: 1.6; }
  .stats { font-size: 13px; color: wabi-color(text-muted); span { margin-right: $spacing-lg; } }
}

.header-action {
  button {
    @include wabi-button;
    padding: $spacing-sm $spacing-xl;
    &.active { background-color: wabi-color(bg-secondary); }
  }
}

.circle-content {
  @include wabi-card;
  padding: $spacing-xl;
}

.tabs {
  margin-bottom: $spacing-lg;
  padding-bottom: $spacing-md;
  border-bottom: 1px solid wabi-color(border-light);
  
  .tab-item {
    font-size: 14px;
    color: wabi-color(text-primary);
    padding-bottom: $spacing-xs;
    border-bottom: 1px solid wabi-color(accent);
  }
}

.empty {
  text-align: center;
  padding: $spacing-2xl;
  color: wabi-color(text-muted);
  
  p { margin: $spacing-xs 0; }
  .sub { font-size: 13px; }
}

.pagination { margin-top: $spacing-xl; display: flex; justify-content: center; }
</style>
