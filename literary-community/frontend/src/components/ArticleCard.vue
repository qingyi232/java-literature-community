<template>
  <article class="article-card" @click="goDetail">
    <div class="card-content">
      <h2 class="title">{{ article.title }}</h2>
      <p class="summary">{{ article.summary }}</p>
      <div class="meta">
        <span class="author">{{ article.authorName || '佚名' }}</span>
        <span class="divider">·</span>
        <span class="date">{{ formatDate(article.createTime) }}</span>
        <span class="cat-badge" v-if="article.categoryName">{{ article.categoryName }}</span>
        <span class="stats">
          <span>{{ article.viewCount || 0 }} 阅</span>
          <span>{{ article.likeCount || 0 }} 赞</span>
        </span>
      </div>
    </div>
    <div class="card-cover" v-if="article.coverImage">
      <img :src="article.coverImage" :alt="article.title" />
    </div>
  </article>
</template>

<script setup>
import { useRouter } from 'vue-router'

const props = defineProps({
  article: { type: Object, required: true }
})

const router = useRouter()

const goDetail = () => {
  if (props.article.id && !String(props.article.id).startsWith('demo')) {
    router.push(`/article/${props.article.id}`)
  }
}

const formatDate = (date) => {
  if (!date) return ''
  const d = new Date(date)
  return `${d.getFullYear()}.${String(d.getMonth() + 1).padStart(2, '0')}.${String(d.getDate()).padStart(2, '0')}`
}
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.article-card {
  display: flex;
  gap: $spacing-lg;
  padding: $spacing-lg;
  margin-bottom: $spacing-md;
  border: 1px solid wabi-color(border-light);
  border-radius: $radius-md;
  background-color: wabi-color(bg-main);
  cursor: pointer;
  transition: all $transition-base;
  
  &:hover {
    border-color: wabi-color(accent);
    box-shadow: 0 2px 8px rgba(61, 58, 53, 0.06);
    .title { color: wabi-color(accent); }
  }
}

.card-content {
  flex: 1;
  min-width: 0;
}

.title {
  font-size: 17px;
  font-weight: 500;
  color: #2d2a26;
  line-height: 1.5;
  margin-bottom: $spacing-sm;
  transition: color $transition-base;
  
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}

.summary {
  font-size: 14px;
  color: #5a5650;
  line-height: 1.8;
  margin-bottom: $spacing-md;
  
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}

.meta {
  display: flex;
  align-items: center;
  font-size: 13px;
  color: #7a756e;
  
  .divider { margin: 0 $spacing-sm; }
  
  .cat-badge {
    font-size: 11px;
    padding: 1px 8px;
    background: rgba(107, 122, 92, 0.1);
    color: #6b7a5c;
    border-radius: 10px;
    margin-left: 6px;
  }
  
  .stats {
    margin-left: auto;
    display: flex;
    gap: $spacing-md;
  }
}

.card-cover {
  width: 140px;
  height: 90px;
  flex-shrink: 0;
  overflow: hidden;
  border-radius: $radius-sm;
  
  img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    filter: grayscale(20%);
    transition: filter $transition-base;
  }
  
  &:hover img { filter: grayscale(0); }
}
</style>
