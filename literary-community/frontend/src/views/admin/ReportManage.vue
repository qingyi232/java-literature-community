<template>
  <div class="report-manage">
    <div class="toolbar">
      <el-radio-group v-model="filterStatus" size="small" @change="loadList">
        <el-radio-button :label="null">全部</el-radio-button>
        <el-radio-button :label="0">待处理</el-radio-button>
        <el-radio-button :label="1">已处理</el-radio-button>
        <el-radio-button :label="2">已驳回</el-radio-button>
      </el-radio-group>
    </div>

    <el-table :data="list" stripe style="width: 100%">
      <el-table-column prop="id" label="ID" width="60" />
      <el-table-column prop="userName" label="举报人" width="100" />
      <el-table-column label="目标类型" width="90">
        <template #default="{ row }">
          <el-tag size="small" :type="row.targetType === 1 ? '' : row.targetType === 2 ? 'warning' : 'info'">
            {{ { 1: '文章', 2: '评论', 3: '用户' }[row.targetType] }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="targetTitle" label="目标内容" min-width="160" show-overflow-tooltip />
      <el-table-column prop="reason" label="举报原因" width="120" />
      <el-table-column prop="description" label="详细描述" min-width="140" show-overflow-tooltip />
      <el-table-column label="状态" width="90">
        <template #default="{ row }">
          <el-tag :type="row.status === 0 ? 'warning' : row.status === 1 ? 'success' : 'info'" size="small">
            {{ { 0: '待处理', 1: '已处理', 2: '已驳回' }[row.status] }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="140" fixed="right">
        <template #default="{ row }">
          <template v-if="row.status === 0">
            <el-button type="success" link size="small" @click="handleReport(row, 1)">通过</el-button>
            <el-button type="danger" link size="small" @click="handleReport(row, 2)">驳回</el-button>
          </template>
          <span v-else class="handled-text">{{ row.handleResult || '已处理' }}</span>
        </template>
      </el-table-column>
    </el-table>

    <div class="pagination" v-if="total > 10">
      <el-pagination v-model:current-page="page" :page-size="10" :total="total" layout="prev, pager, next" @current-change="loadList" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '@/utils/request'

const list = ref([])
const filterStatus = ref(null)
const page = ref(1)
const total = ref(0)

const loadList = async () => {
  try {
    const params = { page: page.value, size: 10 }
    if (filterStatus.value !== null) params.status = filterStatus.value
    const res = await request.get('/admin/report/list', { params })
    list.value = res.data?.records || []
    total.value = res.data?.total || 0
  } catch (e) { list.value = []; total.value = 0 }
}

const handleReport = async (row, status) => {
  const action = status === 1 ? '通过' : '驳回'
  try {
    const { value } = await ElMessageBox.prompt(`请输入${action}原因（可选）`, `${action}举报`, {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      inputPlaceholder: '处理意见...'
    })
    await request.put(`/admin/report/${row.id}/handle`, null, {
      params: { status, handleResult: value || `已${action}` }
    })
    ElMessage.success(`已${action}`)
    loadList()
  } catch (e) { if (e !== 'cancel') ElMessage.error(e.message || '操作失败') }
}

onMounted(loadList)
</script>

<style scoped>
.report-manage { width: 100%; overflow: hidden; }
.toolbar { margin-bottom: 16px; }
.pagination { margin-top: 16px; display: flex; justify-content: center; }
.handled-text { font-size: 12px; color: #999; }
</style>
