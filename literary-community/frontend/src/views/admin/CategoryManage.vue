<template>
  <div class="category-manage">
    <div class="toolbar">
      <el-button type="primary" size="small" @click="showAdd">添加分类</el-button>
    </div>

    <el-table :data="list" stripe style="width: 100%">
      <el-table-column prop="id" label="ID" width="70" />
      <el-table-column prop="name" label="分类名称" width="120" />
      <el-table-column prop="description" label="描述" min-width="200" show-overflow-tooltip />
      <el-table-column prop="icon" label="图标" width="100" />
      <el-table-column prop="sortOrder" label="排序" width="80" />
      <el-table-column prop="articleCount" label="文章数" width="80" />
      <el-table-column label="状态" width="80">
        <template #default="{ row }">
          <el-tag :type="row.status === 1 ? 'success' : 'danger'" size="small">
            {{ row.status === 1 ? '正常' : '禁用' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="150" fixed="right">
        <template #default="{ row }">
          <el-button type="primary" link size="small" @click="showEdit(row)">编辑</el-button>
          <el-button type="danger" link size="small" @click="handleDelete(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑分类' : '添加分类'" width="460px">
      <el-form :model="form" label-width="80px">
        <el-form-item label="分类名称">
          <el-input v-model="form.name" placeholder="请输入分类名称" />
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="form.description" type="textarea" :rows="2" placeholder="分类描述" />
        </el-form-item>
        <el-form-item label="图标">
          <el-input v-model="form.icon" placeholder="Element Plus 图标名" />
        </el-form-item>
        <el-form-item label="排序">
          <el-input-number v-model="form.sortOrder" :min="0" />
        </el-form-item>
        <el-form-item label="状态">
          <el-switch v-model="form.status" :active-value="1" :inactive-value="0" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '@/utils/request'

const list = ref([])
const dialogVisible = ref(false)
const isEdit = ref(false)
const editId = ref(null)

const form = reactive({
  name: '',
  description: '',
  icon: '',
  sortOrder: 0,
  status: 1
})

const loadList = async () => {
  try {
    const res = await request.get('/admin/category/list', { params: { page: 1, size: 100 } })
    list.value = res.data?.records || []
  } catch (e) { list.value = [] }
}

const resetForm = () => {
  form.name = ''
  form.description = ''
  form.icon = ''
  form.sortOrder = 0
  form.status = 1
}

const showAdd = () => {
  resetForm()
  isEdit.value = false
  dialogVisible.value = true
}

const showEdit = (row) => {
  form.name = row.name
  form.description = row.description || ''
  form.icon = row.icon || ''
  form.sortOrder = row.sortOrder || 0
  form.status = row.status
  editId.value = row.id
  isEdit.value = true
  dialogVisible.value = true
}

const handleSubmit = async () => {
  if (!form.name) { ElMessage.warning('请输入分类名称'); return }
  try {
    if (isEdit.value) {
      await request.put(`/admin/category/${editId.value}`, { ...form })
    } else {
      await request.post('/admin/category', { ...form })
    }
    ElMessage.success(isEdit.value ? '更新成功' : '添加成功')
    dialogVisible.value = false
    loadList()
  } catch (e) { ElMessage.error(e.message || '操作失败') }
}

const handleDelete = async (row) => {
  try {
    await ElMessageBox.confirm(`确定删除分类「${row.name}」吗？`, '提示', { type: 'warning' })
    await request.delete(`/admin/category/${row.id}`)
    ElMessage.success('删除成功')
    loadList()
  } catch (e) { if (e !== 'cancel') ElMessage.error(e.message || '删除失败') }
}

onMounted(loadList)
</script>

<style scoped>
.category-manage { width: 100%; overflow: hidden; }
.toolbar { margin-bottom: 16px; }
</style>
