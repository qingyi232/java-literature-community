<template>
  <div class="container collections-page">
    <div class="page-header">
      <h1>收藏</h1>
      <p>珍藏的文字</p>
    </div>
    
    <div class="article-list">
      <ArticleCard v-for="article in articles" :key="article.id" :article="article" />
    </div>
    
    <div class="empty" v-if="articles.length === 0 && !loading">
      <p>暂无收藏</p>
      <p class="sub">去发现更多好文章吧</p>
    </div>
    
    <div class="pagination" v-if="total > 10">
      <el-pagination v-model:current-page="page" :page-size="10" :total="total" layout="prev, pager, next" @current-change="loadCollections" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import request from '@/utils/request'
import ArticleCard from '@/components/ArticleCard.vue'

const articles = ref([])
const loading = ref(false)
const page = ref(1)
const total = ref(0)

const loadCollections = async () => {
  loading.value = true
  try {
    const res = await request.get('/article/collections', { params: { page: page.value, size: 10 } })
    articles.value = res.data?.records || []
    total.value = res.data?.total || 0
  } catch (e) { articles.value = [] }
  finally { loading.value = false }
}

onMounted(() => loadCollections())
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.collections-page { max-width: 800px; }

.page-header {
  text-align: center;
  padding: $spacing-lg 0 $spacing-xl;
  margin-bottom: $spacing-xl;
  border-bottom: 1px solid wabi-color(border-light);
  
  h1 { font-size: 22px; font-weight: 400; color: wabi-color(text-primary); letter-spacing: 2px; margin-bottom: $spacing-xs; }
  p { font-size: 13px; color: wabi-color(text-muted); }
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
