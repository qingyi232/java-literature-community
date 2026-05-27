<template>
  <div class="article-manage">
    <div class="toolbar">
      <el-input v-model="keyword" placeholder="搜索文章" style="width: 200px" @keyup.enter="loadArticles" />
      <el-button @click="loadArticles">搜索</el-button>
    </div>
    
    <el-table :data="articles" style="width: 100%" table-layout="fixed">
      <el-table-column prop="id" label="ID" width="70" />
      <el-table-column prop="title" label="标题" min-width="200" show-overflow-tooltip />
      <el-table-column prop="authorName" label="作者" width="100" />
      <el-table-column prop="viewCount" label="浏览" width="70" align="center" />
      <el-table-column prop="likeCount" label="点赞" width="70" align="center" />
      <el-table-column label="状态" width="80" align="center">
        <template #default="{ row }">
          <el-tag :type="row.status === 1 ? 'success' : 'info'" size="small">
            {{ row.status === 1 ? '已发布' : '草稿' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="createTime" label="发布时间" width="110">
        <template #default="{ row }">{{ formatDate(row.createTime) }}</template>
      </el-table-column>
      <el-table-column label="操作" width="90" fixed="right" align="center">
        <template #default="{ row }">
          <el-button size="small" type="danger" @click="deleteArticle(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    
    <div class="pagination">
      <el-pagination v-model:current-page="page" :page-size="10" :total="total" layout="prev, pager, next" @current-change="loadArticles" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '@/utils/request'

const articles = ref([])
const keyword = ref('')
const page = ref(1)
const total = ref(0)

const loadArticles = async () => {
  try {
    const res = await request.get('/admin/article/list', { params: { page: page.value, size: 10, keyword: keyword.value } })
    articles.value = res.data?.records || []
    total.value = res.data?.total || 0
  } catch (e) { articles.value = [] }
}

const deleteArticle = async (article) => {
  try {
    await ElMessageBox.confirm('确定删除此文章？', '提示', { type: 'warning' })
    await request.delete(`/admin/article/${article.id}`)
    loadArticles()
    ElMessage.success('已删除')
  } catch (e) {}
}

const formatDate = (date) => {
  if (!date) return ''
  const d = new Date(date)
  return `${d.getFullYear()}.${d.getMonth() + 1}.${d.getDate()}`
}

onMounted(() => loadArticles())
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.article-manage { width: 100%; overflow: hidden; }
.toolbar { display: flex; gap: $spacing-sm; margin-bottom: $spacing-lg; }
.pagination { margin-top: $spacing-lg; display: flex; justify-content: center; }
</style>
