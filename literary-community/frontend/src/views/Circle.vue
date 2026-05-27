<template>
  <div class="container circle-page">
    <div class="page-header">
      <h1>圈子</h1>
      <p>志同道合，以文会友</p>
    </div>
    
    <div class="circle-grid">
      <div class="circle-card" v-for="circle in displayCircles" :key="circle.id" @click="router.push(`/circle/${circle.id}`)">
        <div class="card-header">
          <h3>{{ circle.name }}</h3>
          <span class="stamp">{{ circle.memberCount || 0 }} 人</span>
        </div>
        <p class="desc">{{ circle.description || '暂无简介' }}</p>
        <div class="card-footer">
          <span>{{ circle.articleCount || 0 }} 篇文章</span>
        </div>
      </div>
    </div>
    
    <div class="pagination" v-if="total > 12">
      <el-pagination v-model:current-page="page" :page-size="12" :total="total" layout="prev, pager, next" @current-change="loadCircles" />
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import request from '@/utils/request'

const router = useRouter()
const circles = ref([])
const page = ref(1)
const total = ref(0)

const displayCircles = computed(() => circles.value)

const loadCircles = async () => {
  try {
    const res = await request.get('/circle/list')
    // 后端返回的是数组，不是分页对象
    circles.value = Array.isArray(res.data) ? res.data : []
    total.value = circles.value.length
  } catch (e) { 
    console.error('加载圈子失败:', e)
    circles.value = [] 
  }
}

onMounted(() => loadCircles())
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.circle-page { max-width: 900px; }

.page-header {
  text-align: center;
  padding: $spacing-xl 0 $spacing-2xl;
  border-bottom: 1px solid wabi-color(border-light);
  margin-bottom: $spacing-xl;
  
  h1 { font-size: 24px; font-weight: 400; color: wabi-color(text-primary); letter-spacing: 4px; margin-bottom: $spacing-sm; }
  p { font-size: 13px; color: wabi-color(text-muted); }
}

.circle-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: $spacing-lg;
}

.circle-card {
  @include wabi-card;
  padding: $spacing-lg;
  cursor: pointer;
  transition: all $transition-base;
  
  &:hover {
    border-color: wabi-color(accent);
    h3 { color: wabi-color(accent); }
  }
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: $spacing-sm;
  
  h3 { font-size: 16px; font-weight: 500; color: wabi-color(text-primary); transition: color $transition-base; }
}

.stamp {
  @include stamp-label;
}

.desc {
  font-size: 13px;
  color: wabi-color(text-secondary);
  line-height: 1.7;
  margin-bottom: $spacing-md;
  
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}

.card-footer {
  font-size: 12px;
  color: wabi-color(text-muted);
}

.pagination { margin-top: $spacing-xl; display: flex; justify-content: center; }
</style>
