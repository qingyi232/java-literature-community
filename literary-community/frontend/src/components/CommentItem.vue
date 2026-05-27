<template>
  <div class="comment-item">
    <div class="comment-main">
      <div class="avatar">
        <el-avatar :src="comment.userAvatar" :size="32">{{ comment.userName?.[0] || '墨' }}</el-avatar>
      </div>
      <div class="content">
        <div class="header">
          <span class="nickname">{{ comment.userName }}<span class="reply-to" v-if="comment.replyUserName"> 回复 @{{ comment.replyUserName }}</span></span>
          <span class="time">{{ formatTime(comment.createTime) }}</span>
        </div>
        <p class="text">{{ comment.content }}</p>
        <div class="actions">
          <span @click="$emit('reply', comment)">回复</span>
        </div>
      </div>
    </div>
    
    <div class="replies" v-if="comment.children && comment.children.length">
      <CommentItem v-for="child in comment.children" :key="child.id" :comment="child" @reply="$emit('reply', $event)" />
    </div>
  </div>
</template>

<script setup>
defineProps({
  comment: { type: Object, required: true }
})

defineEmits(['reply'])

const formatTime = (time) => {
  if (!time) return ''
  const d = new Date(time)
  const now = new Date()
  const diff = now - d
  
  if (diff < 60000) return '刚刚'
  if (diff < 3600000) return `${Math.floor(diff / 60000)} 分钟前`
  if (diff < 86400000) return `${Math.floor(diff / 3600000)} 小时前`
  if (diff < 604800000) return `${Math.floor(diff / 86400000)} 天前`
  
  return `${d.getMonth() + 1}.${d.getDate()}`
}
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.comment-item {
  padding: $spacing-md 0;
  
  & + & { border-top: 1px solid wabi-color(border-light); }
}

.comment-main {
  display: flex;
  gap: $spacing-md;
}

.avatar { flex-shrink: 0; }

.content { flex: 1; min-width: 0; }

.header {
  display: flex;
  align-items: center;
  gap: $spacing-sm;
  margin-bottom: $spacing-xs;
  
  .nickname { font-size: 13px; color: wabi-color(text-primary); }
  .reply-to { font-size: 12px; color: wabi-color(text-muted); margin-left: 4px; }
  .time { font-size: 12px; color: wabi-color(text-muted); }
}

.text {
  font-size: 14px;
  color: wabi-color(text-secondary);
  line-height: 1.7;
  margin-bottom: $spacing-xs;
}

.actions {
  font-size: 12px;
  color: wabi-color(text-muted);
  
  span {
    cursor: pointer;
    transition: color $transition-base;
    &:hover { color: wabi-color(accent); }
  }
}

.replies {
  margin-left: 44px;
  margin-top: $spacing-sm;
  padding-left: $spacing-md;
  border-left: 1px solid wabi-color(border-light);
}
</style>
