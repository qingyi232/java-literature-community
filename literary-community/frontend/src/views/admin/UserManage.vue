<template>
  <div class="user-manage">
    <div class="toolbar">
      <el-input v-model="keyword" placeholder="搜索用户" style="width: 200px" @keyup.enter="loadUsers" />
      <el-button @click="loadUsers">搜索</el-button>
    </div>
    
    <el-table :data="users" style="width: 100%" table-layout="fixed">
      <el-table-column prop="id" label="ID" width="60" />
      <el-table-column prop="username" label="用户名" width="100" />
      <el-table-column prop="nickname" label="昵称" width="100" />
      <el-table-column prop="email" label="邮箱" min-width="160" show-overflow-tooltip />
      <el-table-column prop="phone" label="手机号" width="120" />
      <el-table-column prop="articleCount" label="文章数" width="70" />
      <el-table-column prop="fansCount" label="粉丝数" width="70" />
      <el-table-column label="状态" width="70">
        <template #default="{ row }">
          <el-tag :type="row.status === 1 ? 'success' : 'danger'" size="small">
            {{ row.status === 1 ? '正常' : '禁用' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="createTime" label="注册时间" width="110">
        <template #default="{ row }">{{ formatDate(row.createTime) }}</template>
      </el-table-column>
      <el-table-column label="操作" width="90" fixed="right">
        <template #default="{ row }">
          <el-button size="small" :type="row.status === 1 ? 'danger' : 'success'" @click="toggleStatus(row)">
            {{ row.status === 1 ? '禁用' : '启用' }}
          </el-button>
        </template>
      </el-table-column>
    </el-table>
    
    <div class="pagination">
      <el-pagination v-model:current-page="page" :page-size="10" :total="total" layout="prev, pager, next" @current-change="loadUsers" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import request from '@/utils/request'

const users = ref([])
const keyword = ref('')
const page = ref(1)
const total = ref(0)

const loadUsers = async () => {
  try {
    const res = await request.get('/admin/user/list', { params: { page: page.value, size: 10, keyword: keyword.value } })
    users.value = res.data?.records || []
    total.value = res.data?.total || 0
  } catch (e) { users.value = [] }
}

const toggleStatus = async (user) => {
  try {
    await request.put(`/admin/user/${user.id}/status?status=${user.status === 1 ? 0 : 1}`)
    user.status = user.status === 1 ? 0 : 1
    ElMessage.success('操作成功')
  } catch (e) { ElMessage.error('操作失败') }
}

const formatDate = (date) => {
  if (!date) return ''
  const d = new Date(date)
  return `${d.getFullYear()}.${d.getMonth() + 1}.${d.getDate()}`
}

onMounted(() => loadUsers())
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.user-manage { width: 100%; overflow: hidden; }
.toolbar { display: flex; gap: $spacing-sm; margin-bottom: $spacing-lg; }
.pagination { margin-top: $spacing-lg; display: flex; justify-content: center; }
</style>
