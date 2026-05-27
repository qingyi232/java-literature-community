<template>
  <div class="comment-manage">
    <el-table :data="comments" style="width: 100%">
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="content" label="内容" min-width="250" show-overflow-tooltip />
      <el-table-column prop="userName" label="用户" width="100" />
      <el-table-column prop="articleTitle" label="文章" width="150" show-overflow-tooltip />
      <el-table-column prop="createTime" label="时间" width="120">
        <template #default="{ row }">{{ formatDate(row.createTime) }}</template>
      </el-table-column>
      <el-table-column label="操作" width="100">
        <template #default="{ row }">
          <el-button size="small" type="danger" @click="deleteComment(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    
    <div class="pagination">
      <el-pagination v-model:current-page="page" :page-size="10" :total="total" layout="prev, pager, next" @current-change="loadComments" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '@/utils/request'

const comments = ref([])
const page = ref(1)
const total = ref(0)

const loadComments = async () => {
  try {
    const res = await request.get('/admin/comment/list', { params: { page: page.value, size: 10 } })
    comments.value = res.data?.records || []
    total.value = res.data?.total || 0
  } catch (e) { comments.value = [] }
}

const deleteComment = async (comment) => {
  try {
    await ElMessageBox.confirm('确定删除此评论？', '提示', { type: 'warning' })
    await request.delete(`/admin/comment/${comment.id}`)
    loadComments()
    ElMessage.success('已删除')
  } catch (e) {}
}

const formatDate = (date) => {
  if (!date) return ''
  const d = new Date(date)
  return `${d.getMonth() + 1}.${d.getDate()} ${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`
}

onMounted(() => loadComments())
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.comment-manage { width: 100%; overflow: hidden; }
.pagination { margin-top: $spacing-lg; display: flex; justify-content: center; }
</style>
