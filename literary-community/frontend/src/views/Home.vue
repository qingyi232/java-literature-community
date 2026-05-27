<template>
  <div class="container home">
    <div class="main-content">
      <div class="quote-banner">
        <p class="quote">「 文章千古事，得失寸心知 」</p>
        <p class="author">— 杜甫</p>
      </div>
      <div class="category-bar" v-if="categories.length">
        <span class="cat-item" :class="{ active: !selectedCategory }" @click="selectCategory(null)">全部</span>
        <span class="cat-item" v-for="cat in categories" :key="cat.id" :class="{ active: selectedCategory === cat.id }" @click="selectCategory(cat.id)">{{ cat.name }}</span>
      </div>
      <div class="tabs">
        <span class="tab-item" :class="{ active: orderBy === 'latest' }" @click="orderBy = 'latest'; loadArticles()">最新</span>
        <span class="tab-divider">·</span>
        <span class="tab-item" :class="{ active: orderBy === 'hot' }" @click="orderBy = 'hot'; loadArticles()">热门</span>
      </div>
      <div class="article-list">
        <ArticleCard v-for="article in displayArticles" :key="article.id" :article="article" />
      </div>
      <div class="empty-state" v-if="displayArticles.length === 0 && !loading">
        <p>暂无文章</p>
      </div>
      <div class="pagination" v-if="total > 10">
        <el-pagination v-model:current-page="page" :page-size="10" :total="total" layout="prev, pager, next" @current-change="loadArticles" />
      </div>
    </div>
    <aside class="sidebar">
      <div class="sidebar-section">
        <h3 class="section-title">热门</h3>
        <div class="hot-list">
          <div class="hot-item" v-for="(article, index) in displayHotArticles" :key="article.id" @click="goArticle(article.id)">
            <span class="rank">{{ index + 1 }}</span>
            <span class="title">{{ article.title }}</span>
          </div>
        </div>
      </div>
      <div class="sidebar-section">
        <h3 class="section-title">圈子</h3>
        <div class="circle-list">
          <div class="circle-item" v-for="circle in displayCircles" :key="circle.id" @click="router.push(`/circle/${circle.id}`)">
            <span class="name">{{ circle.name }}</span>
            <span class="count">{{ circle.memberCount || 0 }} 人</span>
          </div>
        </div>
      </div>
    </aside>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import request from '@/utils/request'
import ArticleCard from '@/components/ArticleCard.vue'

const router = useRouter()
const route = useRoute()
const articles = ref([])
const hotCircles = ref([])
const hotArticles = ref([])
const categories = ref([])
const selectedCategory = ref(null)
const loading = ref(false)
const page = ref(1)
const total = ref(0)
const orderBy = ref('latest')

const displayArticles = computed(() => articles.value)
const displayHotArticles = computed(() => hotArticles.value)
const displayCircles = computed(() => hotCircles.value)

const goArticle = (id) => {
  if (id && typeof id === 'number') {
    router.push(`/article/${id}`)
  }
}

const loadCategories = async () => { try { const res = await request.get('/category/list'); categories.value = res.data || [] } catch (e) { categories.value = [] } }
const selectCategory = (id) => { selectedCategory.value = id; page.value = 1; loadArticles() }
const loadHotArticles = async () => { try { const res = await request.get('/recommend/hot', { params: { limit: 5 } }); hotArticles.value = res.data || [] } catch (e) { hotArticles.value = [] } }
const loadArticles = async () => { loading.value = true; try { const res = await request.get('/article/list', { params: { page: page.value, size: 10, orderBy: orderBy.value, keyword: route.query.keyword, categoryId: selectedCategory.value } }); articles.value = res.data?.records || []; total.value = res.data?.total || 0 } catch (e) { articles.value = []; total.value = 0 } finally { loading.value = false } }
const loadHotCircles = async () => { try { const res = await request.get('/circle/hot', { params: { page: 1, size: 5 } }); hotCircles.value = res.data?.records || [] } catch (e) { hotCircles.value = [] } }

watch(() => route.query.keyword, () => { page.value = 1; loadArticles() })
onMounted(() => { loadCategories(); loadArticles(); loadHotCircles(); loadHotArticles() })
</script>

<style scoped>
.home { display: flex; gap: 48px; max-width: 1100px; margin: 0 auto; padding: 24px; }
.main-content { flex: 1; min-width: 0; }
.quote-banner { text-align: center; padding: 48px 0; margin-bottom: 32px; border-bottom: 1px solid #d8d4cc; }
.quote-banner .quote { font-size: 20px; color: #2d2a26; letter-spacing: 4px; margin-bottom: 8px; font-weight: 500; }
.quote-banner .author { font-size: 14px; color: #7a756e; }
.category-bar { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 20px; padding-bottom: 16px; border-bottom: 1px solid #e8e5de; }
.category-bar .cat-item { font-size: 13px; color: #7a756e; cursor: pointer; padding: 4px 14px; border-radius: 16px; border: 1px solid #e8e5de; transition: all 0.25s; background: transparent; }
.category-bar .cat-item:hover { color: #4a4640; border-color: #c0bab2; }
.category-bar .cat-item.active { color: #fff; background: #6b7a5c; border-color: #6b7a5c; }
.tabs { margin-bottom: 24px; }
.tabs .tab-item { font-size: 15px; color: #7a756e; cursor: pointer; padding-bottom: 6px; border-bottom: 2px solid transparent; transition: all 0.25s; font-weight: 500; }
.tabs .tab-item:hover { color: #4a4640; }
.tabs .tab-item.active { color: #2d2a26; border-bottom-color: #6b7a5c; }
.tabs .tab-divider { margin: 0 16px; color: #9a958e; }
.empty-state { text-align: center; padding: 48px; color: #7a756e; }
.pagination { margin-top: 32px; display: flex; justify-content: center; }

/* 侧边栏优化 */
.sidebar { width: 260px; flex-shrink: 0; }
.sidebar-section { 
  margin-bottom: 28px; 
  background: #faf9f7; 
  border: 1px solid #e8e5de; 
  border-radius: 8px; 
  padding: 20px; 
}
.section-title { 
  font-size: 14px; 
  font-weight: 600; 
  color: #3d3a35; 
  letter-spacing: 2px; 
  margin-bottom: 16px; 
  padding-bottom: 12px; 
  border-bottom: 1px solid #e8e5de; 
}
.hot-list .hot-item { 
  display: flex; 
  align-items: flex-start; 
  gap: 10px; 
  padding: 10px 0; 
  cursor: pointer; 
  transition: all 0.25s; 
  border-bottom: 1px solid #f0ede8;
}
.hot-list .hot-item:last-child { border-bottom: none; }
.hot-list .hot-item:hover { background: #f5f3f0; margin: 0 -12px; padding: 10px 12px; border-radius: 4px; }
.hot-list .hot-item:hover .title { color: #6b7a5c; }
.hot-list .rank { 
  font-size: 12px; 
  color: #fff; 
  background: #b5afa6; 
  min-width: 20px; 
  height: 20px; 
  border-radius: 4px; 
  display: flex; 
  align-items: center; 
  justify-content: center;
  font-weight: 600;
}
.hot-list .hot-item:nth-child(1) .rank { background: #c9a86c; }
.hot-list .hot-item:nth-child(2) .rank { background: #a8a8a8; }
.hot-list .hot-item:nth-child(3) .rank { background: #c4956a; }
.hot-list .title { font-size: 14px; color: #4a4640; line-height: 1.5; }
.circle-list .circle-item { 
  display: flex; 
  justify-content: space-between; 
  padding: 10px 0; 
  cursor: pointer; 
  transition: all 0.25s; 
  border-bottom: 1px solid #f0ede8;
}
.circle-list .circle-item:last-child { border-bottom: none; }
.circle-list .circle-item:hover { background: #f5f3f0; margin: 0 -12px; padding: 10px 12px; border-radius: 4px; }
.circle-list .circle-item:hover .name { color: #6b7a5c; }
.circle-list .name { font-size: 14px; color: #4a4640; font-weight: 500; }
.circle-list .count { font-size: 13px; color: #8a857e; }
</style>
