<template>
  <div class="container write-page">
    <div class="page-header">
      <h1>写作</h1>
      <p>落笔生花，静心而作</p>
    </div>
    
    <div class="editor-area">
      <div class="form-item">
        <input v-model="form.title" placeholder="标题" class="title-input" />
      </div>
      
      <div class="form-row">
        <div class="form-item">
          <el-select v-model="form.circleId" placeholder="选择圈子" clearable>
            <el-option v-for="c in circles" :key="c.id" :label="c.name" :value="c.id" />
          </el-select>
        </div>
        <div class="form-item">
          <el-select v-model="form.categoryId" placeholder="选择分类" clearable>
            <el-option v-for="cat in categoryList" :key="cat.id" :label="cat.name" :value="cat.id" />
          </el-select>
        </div>
      </div>
      <div class="form-item">
        <input v-model="form.tags" placeholder="标签，用逗号分隔（如：读书笔记,文学评论）" class="tags-input" />
      </div>
      
      <div class="form-item">
        <label class="cover-label">封面图片</label>
        <div class="cover-upload">
          <div class="cover-preview" v-if="form.coverImage">
            <img :src="form.coverImage" alt="封面" />
            <span class="remove-cover" @click="form.coverImage = ''">×</span>
          </div>
          <div class="upload-btn" v-else @click="coverInput.click()">
            <span>+ 上传封面</span>
          </div>
          <input type="file" accept="image/*" @change="handleCoverUpload" ref="coverInput" hidden />
        </div>
      </div>
      
      <div class="form-item">
        <textarea v-model="form.summary" placeholder="摘要（可选）" class="summary-input" rows="2"></textarea>
      </div>
      
      <div class="form-item">
        <textarea v-model="form.content" placeholder="正文..." class="content-input" rows="16"></textarea>
      </div>
      
      <div class="actions">
        <button class="btn-secondary" @click="saveDraft" :disabled="saving">存草稿</button>
        <button class="btn-primary" @click="publish" :disabled="saving">发布</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import request from '@/utils/request'

const router = useRouter()
const route = useRoute()
const circles = ref([])
const categoryList = ref([])
const saving = ref(false)
const coverInput = ref(null)
const isEdit = ref(false)
const articleId = ref(null)

const form = reactive({
  title: '',
  summary: '',
  content: '',
  circleId: null,
  categoryId: null,
  tags: '',
  coverImage: ''
})

const loadCircles = async () => {
  try {
    const res = await request.get('/circle/list')
    circles.value = Array.isArray(res.data) ? res.data : []
  } catch (e) { 
    console.error('加载圈子失败:', e)
    circles.value = [] 
  }
}

const loadCategories = async () => {
  try {
    const res = await request.get('/category/list')
    categoryList.value = res.data || []
  } catch (e) { categoryList.value = [] }
}

const saveDraft = async () => {
  if (!form.title && !form.content) {
    ElMessage.warning('请输入内容')
    return
  }
  saving.value = true
  try {
    await request.post('/draft/save', form)
    ElMessage.success('已保存')
  } finally { saving.value = false }
}

const handleCoverUpload = async (e) => {
  const file = e.target.files[0]
  if (!file) return
  const formData = new FormData()
  formData.append('file', file)
  try {
    const res = await request.post('/file/upload', formData)
    form.coverImage = res.data
    ElMessage.success('封面上传成功')
  } catch (e) { ElMessage.error('上传失败') }
}

const loadArticle = async (id) => {
  try {
    const res = await request.get(`/article/detail/${id}`)
    const a = res.data
    form.title = a.title || ''
    form.summary = a.summary || ''
    form.content = a.content || ''
    form.circleId = a.circleId || null
    form.categoryId = a.categoryId || null
    form.tags = a.tags || ''
    form.coverImage = a.coverImage || ''
  } catch (e) { ElMessage.error('加载文章失败') }
}

const publish = async () => {
  if (!form.title) { ElMessage.warning('请输入标题'); return }
  if (!form.content) { ElMessage.warning('请输入正文'); return }
  
  saving.value = true
  try {
    if (isEdit.value) {
      await request.put(`/article/${articleId.value}`, { ...form, status: 1 })
      ElMessage.success('更新成功')
      router.push(`/article/${articleId.value}`)
    } else {
      const res = await request.post('/article', { ...form, status: 1 })
      ElMessage.success('发布成功')
      router.push(`/article/${res.data}`)
    }
  } catch (e) {
    ElMessage.error(e.message || '发布失败')
  } finally { saving.value = false }
}

const loadDraft = async (id) => {
  try {
    const res = await request.get(`/draft/${id}`)
    const d = res.data
    form.title = d.title || ''
    form.summary = d.summary || ''
    form.content = d.content || ''
    form.circleId = d.circleId || null
    form.categoryId = d.categoryId || null
    form.tags = d.tags || ''
    form.coverImage = d.coverImage || ''
  } catch (e) { ElMessage.error('加载草稿失败') }
}

onMounted(() => {
  loadCircles()
  loadCategories()
  if (route.query.id) {
    isEdit.value = true
    articleId.value = route.query.id
    loadArticle(route.query.id)
  } else if (route.query.draftId) {
    loadDraft(route.query.draftId)
  }
})
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.write-page { max-width: 800px; }

.page-header {
  text-align: center;
  padding: $spacing-lg 0 $spacing-xl;
  margin-bottom: $spacing-xl;
  border-bottom: 1px solid wabi-color(border-light);
  
  h1 { font-size: 24px; font-weight: 400; color: wabi-color(text-primary); letter-spacing: 4px; margin-bottom: $spacing-sm; }
  p { font-size: 13px; color: wabi-color(text-muted); }
}

.editor-area {
  @include wabi-card;
  padding: $spacing-xl;
}

.form-item { margin-bottom: $spacing-md; }

.form-row {
  display: flex;
  gap: $spacing-md;
  
  .form-item { flex: 1; }
  
  :deep(.el-select) { width: 100%; }
}

.title-input {
  @include wabi-input;
  width: 100%;
  font-size: 20px;
  font-weight: 500;
  padding: $spacing-md;
  border: none;
  border-bottom: 1px solid wabi-color(border-light);
  border-radius: 0;
  
  &:focus { border-bottom-color: wabi-color(accent); }
}

.tags-input, .summary-input {
  @include wabi-input;
  width: 100%;
}

.content-input {
  @include wabi-input;
  width: 100%;
  font-size: 15px;
  line-height: 2;
  resize: vertical;
  min-height: 300px;
}

.actions {
  display: flex;
  justify-content: flex-end;
  gap: $spacing-md;
  margin-top: $spacing-lg;
  padding-top: $spacing-lg;
  border-top: 1px solid wabi-color(border-light);
}

.btn-primary {
  @include wabi-button-primary;
  padding: $spacing-sm $spacing-xl;
}

.btn-secondary {
  @include wabi-button;
  padding: $spacing-sm $spacing-xl;
}

.cover-label {
  display: block;
  font-size: 13px;
  color: wabi-color(text-secondary);
  margin-bottom: $spacing-xs;
}

.cover-upload {
  .cover-preview {
    position: relative;
    width: 200px;
    height: 120px;
    border-radius: $radius-sm;
    overflow: hidden;
    border: 1px solid wabi-color(border-light);
    
    img { width: 100%; height: 100%; object-fit: cover; }
    
    .remove-cover {
      position: absolute;
      top: 4px;
      right: 4px;
      width: 20px;
      height: 20px;
      background: rgba(0,0,0,0.5);
      color: #fff;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      font-size: 14px;
    }
  }
  
  .upload-btn {
    width: 200px;
    height: 120px;
    border: 1px dashed wabi-color(border);
    border-radius: $radius-sm;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    color: wabi-color(text-muted);
    font-size: 13px;
    transition: all $transition-base;
    
    &:hover { border-color: wabi-color(accent); color: wabi-color(accent); }
  }
}
</style>
