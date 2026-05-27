<template>
  <div class="dashboard">
    <div class="stats-grid">
      <div class="stat-card" v-for="item in statCards" :key="item.label">
        <span class="value">{{ item.value }}</span>
        <span class="label">{{ item.label }}</span>
        <span class="today" v-if="item.today !== undefined">今日 +{{ item.today }}</span>
      </div>
    </div>

    <div class="charts-row">
      <div class="chart-card">
        <h3>近 7 日数据趋势</h3>
        <div ref="trendChartRef" class="chart-container"></div>
      </div>
      <div class="chart-card chart-small">
        <h3>文章分类分布</h3>
        <div ref="categoryChartRef" class="chart-container"></div>
      </div>
    </div>

    <div class="sections-row">
      <div class="section">
        <h3>最新文章</h3>
        <div class="list">
          <div class="list-item" v-for="a in recentArticles" :key="a.id">
            <span class="title">{{ a.title }}</span>
            <span class="meta">{{ a.authorName }} · {{ formatDate(a.createTime) }}</span>
          </div>
          <div class="empty" v-if="recentArticles.length === 0">暂无数据</div>
        </div>
      </div>
      <div class="section">
        <h3>最新用户</h3>
        <div class="list">
          <div class="list-item" v-for="u in recentUsers" :key="u.id">
            <span class="title">{{ u.nickname }}</span>
            <span class="meta">@{{ u.username }} · {{ formatDate(u.createTime) }}</span>
          </div>
          <div class="empty" v-if="recentUsers.length === 0">暂无数据</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, nextTick } from 'vue'
import request from '@/utils/request'
import * as echarts from 'echarts'

const stats = ref({})
const recentArticles = ref([])
const recentUsers = ref([])
const trendData = ref([])
const categoryData = ref([])
const trendChartRef = ref(null)
const categoryChartRef = ref(null)
let trendChart = null
let categoryChart = null

const statCards = computed(() => [
  { label: '用户总数', value: stats.value.userCount || 0, today: stats.value.todayUserCount },
  { label: '文章总数', value: stats.value.articleCount || 0, today: stats.value.todayArticleCount },
  { label: '评论总数', value: stats.value.commentCount || 0, today: stats.value.todayCommentCount },
  { label: '圈子总数', value: stats.value.circleCount || 0 }
])

const loadStats = async () => {
  try {
    const res = await request.get('/admin/dashboard')
    stats.value = res.data || {}
  } catch (e) { stats.value = {} }
}

const loadTrend = async () => {
  try {
    const res = await request.get('/admin/stats/trend', { params: { days: 7 } })
    trendData.value = res.data || []
    await nextTick()
    renderTrendChart()
  } catch (e) { trendData.value = [] }
}

const loadCategoryStats = async () => {
  try {
    const res = await request.get('/admin/stats/category')
    categoryData.value = res.data || []
    await nextTick()
    renderCategoryChart()
  } catch (e) { categoryData.value = [] }
}

const renderTrendChart = () => {
  if (!trendChartRef.value || !trendData.value.length) return
  if (trendChart) trendChart.dispose()
  trendChart = echarts.init(trendChartRef.value)
  const dates = trendData.value.map(d => d.date?.substring(5) || '')
  trendChart.setOption({
    tooltip: { trigger: 'axis' },
    legend: { data: ['新增用户', '新增文章', '新增评论'], bottom: 0, textStyle: { fontSize: 12 } },
    grid: { top: 20, right: 20, bottom: 40, left: 40 },
    xAxis: { type: 'category', data: dates, axisLabel: { fontSize: 11 } },
    yAxis: { type: 'value', minInterval: 1, axisLabel: { fontSize: 11 } },
    series: [
      { name: '新增用户', type: 'line', smooth: true, data: trendData.value.map(d => d.userCount || 0), lineStyle: { color: '#6b7a5c' }, itemStyle: { color: '#6b7a5c' } },
      { name: '新增文章', type: 'line', smooth: true, data: trendData.value.map(d => d.articleCount || 0), lineStyle: { color: '#c9a86c' }, itemStyle: { color: '#c9a86c' } },
      { name: '新增评论', type: 'line', smooth: true, data: trendData.value.map(d => d.commentCount || 0), lineStyle: { color: '#a8a8a8' }, itemStyle: { color: '#a8a8a8' } }
    ]
  })
}

const renderCategoryChart = () => {
  if (!categoryChartRef.value || !categoryData.value.length) return
  if (categoryChart) categoryChart.dispose()
  categoryChart = echarts.init(categoryChartRef.value)
  categoryChart.setOption({
    tooltip: { trigger: 'item', formatter: '{b}: {c} 篇 ({d}%)' },
    legend: { bottom: 0, textStyle: { fontSize: 11 } },
    series: [{
      type: 'pie',
      radius: ['35%', '65%'],
      center: ['50%', '45%'],
      avoidLabelOverlap: true,
      label: { show: true, formatter: '{b}', fontSize: 11 },
      data: categoryData.value.map((d, i) => ({
        name: d.name,
        value: d.value,
        itemStyle: { color: ['#6b7a5c', '#c9a86c', '#a8a8a8', '#c4956a', '#7a8b99', '#b5a089', '#8b9a7c', '#d4c4a8'][i % 8] }
      }))
    }]
  })
}

const loadRecentArticles = async () => {
  try {
    const res = await request.get('/admin/article/list', { params: { page: 1, size: 5 } })
    recentArticles.value = res.data?.records || []
  } catch (e) { recentArticles.value = [] }
}

const loadRecentUsers = async () => {
  try {
    const res = await request.get('/admin/user/list', { params: { page: 1, size: 5 } })
    recentUsers.value = res.data?.records || []
  } catch (e) { recentUsers.value = [] }
}

const formatDate = (date) => {
  if (!date) return ''
  const d = new Date(date)
  return `${d.getMonth() + 1}.${d.getDate()}`
}

const handleResize = () => {
  trendChart?.resize()
  categoryChart?.resize()
}

onMounted(() => {
  loadStats()
  loadTrend()
  loadCategoryStats()
  loadRecentArticles()
  loadRecentUsers()
  window.addEventListener('resize', handleResize)
})

onUnmounted(() => {
  window.removeEventListener('resize', handleResize)
  trendChart?.dispose()
  categoryChart?.dispose()
})
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.dashboard { width: 100%; }

.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: $spacing-md;
  margin-bottom: $spacing-lg;
}

.stat-card {
  @include wabi-card;
  padding: $spacing-lg;
  text-align: center;
  position: relative;

  .value { display: block; font-size: 32px; color: wabi-color(text-primary); margin-bottom: $spacing-xs; }
  .label { font-size: 12px; color: wabi-color(text-muted); }
  .today { display: block; font-size: 11px; color: wabi-color(accent); margin-top: 4px; }
}

.charts-row {
  display: flex;
  gap: $spacing-lg;
  margin-bottom: $spacing-lg;
}

.chart-card {
  @include wabi-card;
  padding: $spacing-lg;
  flex: 1;
  min-width: 0;

  h3 {
    font-size: 14px;
    font-weight: 500;
    color: wabi-color(text-primary);
    margin-bottom: $spacing-md;
  }
}

.chart-small { flex: 0 0 340px; }

.chart-container { width: 100%; height: 280px; }

.sections-row {
  display: flex;
  gap: $spacing-lg;
}

.section {
  @include wabi-card;
  padding: $spacing-lg;
  flex: 1;
  min-width: 0;

  h3 {
    font-size: 14px;
    font-weight: 500;
    color: wabi-color(text-primary);
    margin-bottom: $spacing-md;
    padding-bottom: $spacing-sm;
    border-bottom: 1px solid wabi-color(border-light);
  }
}

.list-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: $spacing-sm 0;

  &:not(:last-child) { border-bottom: 1px solid wabi-color(border-light); }

  .title { font-size: 13px; color: wabi-color(text-primary); flex: 1; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; margin-right: 12px; }
  .meta { font-size: 12px; color: wabi-color(text-muted); white-space: nowrap; }
}

.empty { text-align: center; padding: $spacing-lg; color: wabi-color(text-muted); font-size: 13px; }
</style>
