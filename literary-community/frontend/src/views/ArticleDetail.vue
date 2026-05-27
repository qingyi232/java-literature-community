<template>
  <div class="container article-detail">
    <article class="article" v-if="article">
      <header class="article-header">
        <h1>{{ article.title }}</h1>
        <div class="meta">
          <span class="author" @click="router.push(`/user/${article.userId}`)">{{ article.authorName }}</span>
          <span class="divider">·</span>
          <span class="date">{{ formatDate(article.createTime) }}</span>
          <span class="circle" v-if="article.circleName" @click="router.push(`/circle/${article.circleId}`)">{{ article.circleName }}</span>
          <span class="category-tag" v-if="article.categoryName">{{ article.categoryName }}</span>
        </div>
      </header>
      
      <div class="article-content" v-html="renderedContent"></div>
      
      <footer class="article-footer">
        <div class="stats">
          <span>{{ article.viewCount }} 阅读</span>
          <span>{{ article.likeCount }} 赞</span>
          <span>{{ article.collectCount }} 收藏</span>
        </div>
        <div class="actions">
          <button :class="{ active: article.isLiked }" @click="toggleLike">{{ article.isLiked ? '已赞' : '赞' }}</button>
          <button :class="{ active: article.isCollected }" @click="toggleCollect">{{ article.isCollected ? '已收藏' : '收藏' }}</button>
          <button @click="shareArticle">分享</button>
          <button v-if="!isAuthor && userStore.isLoggedIn()" @click="showReportDialog = true" class="report-btn">举报</button>
          <button v-if="isAuthor" @click="editArticle">编辑</button>
        </div>
      </footer>
    </article>
    
    <section class="comments-section" v-if="article">
      <h3>评论 <span class="count">{{ article.commentCount }}</span></h3>
      
      <div class="comment-form" v-if="userStore.isLoggedIn()">
        <div class="reply-hint" v-if="replyTarget">
          <span>回复 @{{ replyTarget.userName }}</span>
          <span class="cancel-reply" @click="cancelReply">×</span>
        </div>
        <textarea v-model="commentContent" placeholder="写下你的想法..." rows="3" ref="commentInput"></textarea>
        <button @click="submitComment" :disabled="!commentContent.trim()">发表</button>
      </div>
      
      <div class="comment-list">
        <CommentItem v-for="comment in comments" :key="comment.id" :comment="comment" @reply="handleReply" />
      </div>
      
      <div class="empty-comments" v-if="comments.length === 0">
        <p>暂无评论</p>
      </div>
    </section>

    <el-dialog v-model="showReportDialog" title="举报文章" width="400px">
      <el-form label-width="70px">
        <el-form-item label="原因">
          <el-select v-model="reportForm.reason" placeholder="选择举报原因" style="width: 100%">
            <el-option label="内容违规" value="内容违规" />
            <el-option label="抄袭搬运" value="抄袭搬运" />
            <el-option label="广告推广" value="广告推广" />
            <el-option label="人身攻击" value="人身攻击" />
            <el-option label="其他" value="其他" />
          </el-select>
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="reportForm.description" type="textarea" :rows="3" placeholder="详细描述（选填）" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showReportDialog = false">取消</el-button>
        <el-button type="primary" @click="submitReport">提交举报</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, nextTick } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useUserStore } from '@/stores/user'
import request from '@/utils/request'
import CommentItem from '@/components/CommentItem.vue'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()

const article = ref(null)
const comments = ref([])
const commentContent = ref('')
const replyTarget = ref(null)
const commentInput = ref(null)
const showReportDialog = ref(false)
const reportForm = ref({ reason: '', description: '' })

const isAuthor = computed(() => {
  return userStore.userInfo?.id && article.value?.userId && userStore.userInfo.id === article.value.userId
})

const renderedContent = computed(() => {
  if (!article.value?.content) return ''
  return article.value.content.replace(/\n/g, '<br>')
})

const formatDate = (date) => {
  if (!date) return ''
  const d = new Date(date)
  return `${d.getFullYear()}.${String(d.getMonth() + 1).padStart(2, '0')}.${String(d.getDate()).padStart(2, '0')}`
}

const loadArticle = async () => {
  try {
    const res = await request.get(`/article/detail/${route.params.id}`)
    article.value = res.data
  } catch (e) {
    ElMessage.error('文章不存在')
    router.push('/')
  }
}

const loadComments = async () => {
  try {
    const res = await request.get(`/comment/article/${route.params.id}`, { params: { page: 1, size: 100 } })
    comments.value = res.data?.records || res.data || []
  } catch (e) {
    console.error('评论加载失败:', e)
    comments.value = []
  }
}

const toggleLike = async () => {
  if (!userStore.isLoggedIn()) { router.push('/login'); return }
  try {
    if (article.value.isLiked) {
      await request.delete(`/article/like/${article.value.id}`)
      article.value.isLiked = false
      article.value.likeCount--
    } else {
      await request.post(`/article/like/${article.value.id}`)
      article.value.isLiked = true
      article.value.likeCount++
    }
  } catch (e) { ElMessage.error(e.message || '操作失败') }
}

const toggleCollect = async () => {
  if (!userStore.isLoggedIn()) { router.push('/login'); return }
  try {
    if (article.value.isCollected) {
      await request.delete(`/article/collect/${article.value.id}`)
      article.value.isCollected = false
      article.value.collectCount--
    } else {
      await request.post(`/article/collect/${article.value.id}`)
      article.value.isCollected = true
      article.value.collectCount++
    }
  } catch (e) { ElMessage.error(e.message || '操作失败') }
}

const submitComment = async () => {
  if (!commentContent.value.trim()) return
  try {
    const data = { articleId: route.params.id, content: commentContent.value }
    if (replyTarget.value) {
      data.parentId = replyTarget.value.id
      data.replyUserId = replyTarget.value.userId
    }
    await request.post('/comment', data)
    commentContent.value = ''
    replyTarget.value = null
    loadComments()
    article.value.commentCount++
    ElMessage.success('评论成功')
  } catch (e) { ElMessage.error('评论失败') }
}

const handleReply = (comment) => {
  replyTarget.value = comment
  nextTick(() => { commentInput.value?.focus() })
}

const cancelReply = () => {
  replyTarget.value = null
}

const shareArticle = () => {
  const url = window.location.href
  if (navigator.clipboard) {
    navigator.clipboard.writeText(url).then(() => {
      ElMessage.success('链接已复制，可分享给朋友')
    })
  } else {
    const input = document.createElement('input')
    input.value = url
    document.body.appendChild(input)
    input.select()
    document.execCommand('copy')
    document.body.removeChild(input)
    ElMessage.success('链接已复制，可分享给朋友')
  }
}

const editArticle = () => {
  router.push({ path: '/write', query: { id: article.value.id } })
}

const submitReport = async () => {
  if (!reportForm.value.reason) { ElMessage.warning('请选择举报原因'); return }
  try {
    await request.post('/report', {
      targetType: 1,
      targetId: article.value.id,
      reason: reportForm.value.reason,
      description: reportForm.value.description
    })
    ElMessage.success('举报已提交，我们会尽快处理')
    showReportDialog.value = false
    reportForm.value = { reason: '', description: '' }
  } catch (e) { ElMessage.error(e.message || '举报失败') }
}

onMounted(() => { loadArticle(); loadComments() })
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.article-detail { max-width: 800px; }

.article {
  @include wabi-card;
  padding: $spacing-2xl;
  margin-bottom: $spacing-xl;
}

.article-header {
  text-align: center;
  margin-bottom: $spacing-2xl;
  padding-bottom: $spacing-xl;
  border-bottom: 1px solid wabi-color(border-light);
  
  h1 { font-size: 26px; font-weight: 500; color: wabi-color(text-primary); line-height: 1.5; margin-bottom: $spacing-md; }
  
  .meta {
    font-size: 13px; color: wabi-color(text-muted);
    .author { cursor: pointer; &:hover { color: wabi-color(accent); } }
    .divider { margin: 0 $spacing-sm; }
    .circle { @include stamp-label; margin-left: $spacing-md; cursor: pointer; }
  }
}

.article-content {
  font-size: 16px;
  line-height: 2;
  color: wabi-color(text-primary);
  
  :deep(p) { margin-bottom: $spacing-md; }
  :deep(blockquote) {
    padding-left: $spacing-md;
    border-left: 2px solid wabi-color(border);
    color: wabi-color(text-secondary);
    margin: $spacing-lg 0;
  }
}

.article-footer {
  margin-top: $spacing-2xl;
  padding-top: $spacing-lg;
  border-top: 1px solid wabi-color(border-light);
  display: flex;
  justify-content: space-between;
  align-items: center;
  
  .stats { font-size: 13px; color: wabi-color(text-muted); span { margin-right: $spacing-md; } }
  
  .actions {
    display: flex; gap: $spacing-sm;
    button {
      @include wabi-button;
      padding: $spacing-xs $spacing-md;
      font-size: 13px;
      &.active { background-color: wabi-color(accent); border-color: wabi-color(accent); color: wabi-color(bg-main); }
    }
  }
}

.comments-section {
  @include wabi-card;
  padding: $spacing-xl;
  
  h3 {
    font-size: 15px; font-weight: 500; color: wabi-color(text-primary);
    margin-bottom: $spacing-lg; padding-bottom: $spacing-md;
    border-bottom: 1px solid wabi-color(border-light);
    .count { font-size: 13px; color: wabi-color(text-muted); margin-left: $spacing-xs; }
  }
}

.reply-hint {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: $spacing-xs $spacing-sm;
  margin-bottom: $spacing-xs;
  background: wabi-color(bg-secondary);
  border-radius: $radius-sm;
  font-size: 12px;
  color: wabi-color(accent);
  
  .cancel-reply {
    cursor: pointer;
    font-size: 16px;
    &:hover { color: wabi-color(text-primary); }
  }
}

.comment-form {
  margin-bottom: $spacing-xl;
  
  textarea {
    @include wabi-input;
    width: 100%;
    resize: none;
    margin-bottom: $spacing-sm;
  }
  
  button {
    @include wabi-button-primary;
    padding: $spacing-xs $spacing-lg;
    font-size: 13px;
    &:disabled { opacity: 0.5; cursor: not-allowed; }
  }
}

.empty-comments {
  text-align: center;
  padding: $spacing-xl;
  color: wabi-color(text-muted);
  font-size: 13px;
}
</style>
