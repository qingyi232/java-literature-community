<template>
  <div class="container search-page">
    <div class="search-header">
      <h1>搜索</h1>
      <div class="search-input-wrap">
        <input v-model="keyword" placeholder="输入关键词搜索文章..." class="search-input" @keyup.enter="doSearch" autofocus />
        <button class="search-btn" @click="doSearch">搜索</button>
      </div>
      <div class="filter-bar" v-if="categories.length">
        <span class="filter-item" :class="{ active: !filterCategory }" @click="filterCategory = null; doSearch()">全部分类</span>
        <span class="filter-item" v-for="cat in categories" :key="cat.id" :class="{ active: filterCategory === cat.id }" @click="filterCategory = cat.id; doSearch()">{{ cat.name }}</span>
      </div>
    </div>

    <div class="search-results" v-if="searched">
      <p class="result-info">共找到 <strong>{{ total }}</strong> 篇相关文章</p>
      <div class="article-list">
        <ArticleCard v-for="article in articles" :key="article.id" :article="article" />
      </div>
      <div class="empty" v-if="articles.length === 0 && !loading">
        <p>未找到相关文章，试试其他关键词？</p>
      </div>
      <div class="pagination" v-if="total > 10">
        <el-pagination v-model:current-page="page" :page-size="10" :total="total" layout="prev, pager, next" @current-change="doSearch" />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import request from '@/utils/request'
import ArticleCard from '@/components/ArticleCard.vue'

const route = useRoute()
const keyword = ref('')
const articles = ref([])
const categories = ref([])
const filterCategory = ref(null)
const loading = ref(false)
const searched = ref(false)
const page = ref(1)
const total = ref(0)

const loadCategories = async () => {
  try {
    const res = await request.get('/category/list')
    categories.value = res.data || []
  } catch (e) { categories.value = [] }
}

const doSearch = async () => {
  if (!keyword.value.trim() && !filterCategory.value) return
  loading.value = true
  searched.value = true
  try {
    const res = await request.get('/article/list', {
      params: {
        page: page.value,
        size: 10,
        keyword: keyword.value,
        categoryId: filterCategory.value
      }
    })
    articles.value = res.data?.records || []
    total.value = res.data?.total || 0
  } catch (e) {
    articles.value = []
    total.value = 0
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadCategories()
  if (route.query.keyword) {
    keyword.value = route.query.keyword
    doSearch()
  }
})
</script>

<style scoped>
.search-page { max-width: 800px; margin: 0 auto; padding: 24px; }
.search-header { text-align: center; margin-bottom: 32px; }
.search-header h1 { font-size: 24px; font-weight: 400; color: #2d2a26; letter-spacing: 4px; margin-bottom: 24px; }
.search-input-wrap { display: flex; gap: 8px; max-width: 560px; margin: 0 auto 20px; }
.search-input { flex: 1; padding: 10px 16px; border: 1px solid #d8d4cc; border-radius: 6px; font-size: 15px; background: #faf9f7; outline: none; transition: border-color 0.25s; }
.search-input:focus { border-color: #6b7a5c; }
.search-btn { padding: 10px 24px; background: #6b7a5c; color: #fff; border: none; border-radius: 6px; font-size: 14px; cursor: pointer; transition: background 0.25s; }
.search-btn:hover { background: #5a6a4d; }
.filter-bar { display: flex; flex-wrap: wrap; gap: 8px; justify-content: center; }
.filter-item { font-size: 13px; color: #7a756e; cursor: pointer; padding: 4px 14px; border-radius: 16px; border: 1px solid #e8e5de; transition: all 0.25s; }
.filter-item:hover { color: #4a4640; border-color: #c0bab2; }
.filter-item.active { color: #fff; background: #6b7a5c; border-color: #6b7a5c; }
.result-info { font-size: 14px; color: #7a756e; margin-bottom: 20px; }
.result-info strong { color: #2d2a26; }
.empty { text-align: center; padding: 48px; color: #7a756e; }
.pagination { margin-top: 32px; display: flex; justify-content: center; }
</style>
