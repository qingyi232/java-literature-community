<template>
  <div class="container drafts-page">
    <div class="page-header">
      <h1>草稿箱</h1>
    </div>
    
    <div class="draft-list">
      <div class="draft-item" v-for="draft in drafts" :key="draft.id">
        <div class="draft-content" @click="editDraft(draft)">
          <h3>{{ draft.title || '无标题' }}</h3>
          <p>{{ draft.summary || getPreview(draft.content) }}</p>
          <span class="time">{{ formatTime(draft.updateTime) }}</span>
        </div>
        <div class="draft-actions">
          <button @click="deleteDraft(draft.id)">删除</button>
        </div>
      </div>
    </div>
    
    <div class="empty" v-if="drafts.length === 0">
      <p>暂无草稿</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '@/utils/request'

const router = useRouter()
const drafts = ref([])

const loadDrafts = async () => {
  try {
    const res = await request.get('/draft/list', { params: { page: 1, size: 50 } })
    drafts.value = res.data?.records || []
  } catch (e) { drafts.value = [] }
}

const editDraft = (draft) => {
  router.push({ path: '/write', query: { draftId: draft.id } })
}

const deleteDraft = async (id) => {
  try {
    await ElMessageBox.confirm('确定删除此草稿？', '提示', { type: 'warning' })
    await request.delete(`/draft/${id}`)
    drafts.value = drafts.value.filter(d => d.id !== id)
    ElMessage.success('已删除')
  } catch (e) {}
}

const getPreview = (content) => {
  if (!content) return '暂无内容'
  return content.substring(0, 100) + (content.length > 100 ? '...' : '')
}

const formatTime = (time) => {
  if (!time) return ''
  const d = new Date(time)
  return `${d.getMonth() + 1}.${d.getDate()} ${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`
}

onMounted(() => loadDrafts())
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.drafts-page { max-width: 700px; }

.page-header {
  margin-bottom: $spacing-xl;
  h1 { font-size: 22px; font-weight: 400; color: wabi-color(text-primary); letter-spacing: 2px; }
}

.draft-list {
  @include wabi-card;
}

.draft-item {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  padding: $spacing-lg;
  
  &:not(:last-child) { border-bottom: 1px solid wabi-color(border-light); }
}

.draft-content {
  flex: 1;
  cursor: pointer;
  
  h3 {
    font-size: 15px;
    font-weight: 500;
    color: wabi-color(text-primary);
    margin-bottom: $spacing-xs;
    transition: color $transition-base;
  }
  
  &:hover h3 { color: wabi-color(accent); }
  
  p {
    font-size: 13px;
    color: wabi-color(text-secondary);
    line-height: 1.6;
    margin-bottom: $spacing-xs;
    
    overflow: hidden;
    text-overflow: ellipsis;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
  }
  
  .time { font-size: 12px; color: wabi-color(text-muted); }
}

.draft-actions {
  button {
    @include wabi-button;
    padding: $spacing-xs $spacing-sm;
    font-size: 12px;
    color: wabi-color(error);
    border-color: wabi-color(error);
    
    &:hover { background-color: wabi-color(error); color: wabi-color(bg-main); }
  }
}

.empty {
  @include wabi-card;
  text-align: center;
  padding: $spacing-2xl;
  color: wabi-color(text-muted);
  font-size: 13px;
}
</style>
