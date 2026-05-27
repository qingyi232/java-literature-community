<template>
  <div class="circle-manage">
    <div class="toolbar">
      <el-button type="primary" @click="showAddDialog">新增圈子</el-button>
    </div>
    
    <el-table :data="circles" style="width: 100%" table-layout="fixed">
      <el-table-column prop="id" label="ID" width="70" />
      <el-table-column prop="name" label="名称" width="120" />
      <el-table-column prop="description" label="描述" min-width="200" show-overflow-tooltip />
      <el-table-column prop="memberCount" label="成员数" width="70" align="center" />
      <el-table-column prop="articleCount" label="文章数" width="70" align="center" />
      <el-table-column label="状态" width="80" align="center">
        <template #default="{ row }">
          <el-tag :type="row.status === 1 ? 'success' : 'danger'" size="small">
            {{ row.status === 1 ? '正常' : '禁用' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="160" fixed="right" align="center">
        <template #default="{ row }">
          <el-button size="small" @click="editCircle(row)">编辑</el-button>
          <el-button size="small" type="danger" @click="deleteCircle(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    
    <div class="pagination">
      <el-pagination v-model:current-page="page" :page-size="10" :total="total" layout="prev, pager, next" @current-change="loadCircles" />
    </div>
    
    <el-dialog v-model="dialogVisible" :title="editingCircle ? '编辑圈子' : '新增圈子'" width="400px">
      <el-form :model="form" label-width="60px">
        <el-form-item label="名称">
          <el-input v-model="form.name" placeholder="圈子名称" />
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="form.description" type="textarea" rows="3" placeholder="圈子描述" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveCircle">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '@/utils/request'

const circles = ref([])
const page = ref(1)
const total = ref(0)
const dialogVisible = ref(false)
const editingCircle = ref(null)

const form = reactive({ name: '', description: '' })

const loadCircles = async () => {
  try {
    const res = await request.get('/admin/circle/list', { params: { page: page.value, size: 10 } })
    circles.value = res.data?.records || []
    total.value = res.data?.total || 0
  } catch (e) { circles.value = [] }
}

const showAddDialog = () => {
  editingCircle.value = null
  form.name = ''
  form.description = ''
  dialogVisible.value = true
}

const editCircle = (circle) => {
  editingCircle.value = circle
  form.name = circle.name
  form.description = circle.description
  dialogVisible.value = true
}

const saveCircle = async () => {
  if (!form.name) { ElMessage.warning('请输入名称'); return }
  try {
    if (editingCircle.value) {
      await request.put(`/circle/${editingCircle.value.id}`, form)
    } else {
      await request.post('/circle', form)
    }
    dialogVisible.value = false
    loadCircles()
    ElMessage.success('保存成功')
  } catch (e) { ElMessage.error('保存失败') }
}

const deleteCircle = async (circle) => {
  try {
    await ElMessageBox.confirm('确定删除此圈子？', '提示', { type: 'warning' })
    await request.put(`/admin/circle/${circle.id}/status?status=0`)
    loadCircles()
    ElMessage.success('已删除')
  } catch (e) {}
}

onMounted(() => loadCircles())
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.circle-manage { width: 100%; overflow: hidden; }
.toolbar { margin-bottom: $spacing-lg; }
.pagination { margin-top: $spacing-lg; display: flex; justify-content: center; }
</style>
