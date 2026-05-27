<template>
  <div class="container settings-page">
    <div class="page-header">
      <h1>设置</h1>
    </div>
    
    <div class="settings-card">
      <div class="form-section">
        <h3>基本信息</h3>
        
        <div class="form-item">
          <label>头像</label>
          <div class="avatar-upload">
            <el-avatar :src="form.avatar" :size="64">{{ form.nickname?.[0] || '墨' }}</el-avatar>
            <input type="file" accept="image/*" @change="handleAvatarChange" ref="avatarInput" hidden />
            <button @click="avatarInput.click()">更换</button>
          </div>
        </div>
        
        <div class="form-item">
          <label>昵称</label>
          <input v-model="form.nickname" placeholder="昵称" />
        </div>
        
        <div class="form-item">
          <label>简介</label>
          <textarea v-model="form.bio" placeholder="一句话介绍自己" rows="3"></textarea>
        </div>
        
        <div class="form-item">
          <label>邮箱</label>
          <input v-model="form.email" placeholder="邮箱" />
        </div>
        
        <div class="form-item">
          <label>手机号</label>
          <input v-model="form.phone" placeholder="手机号" />
        </div>
        
        <div class="form-item">
          <label>性别</label>
          <el-select v-model="form.gender" placeholder="选择性别">
            <el-option label="保密" value="" />
            <el-option label="男" value="男" />
            <el-option label="女" value="女" />
          </el-select>
        </div>
      </div>
      
      <div class="form-actions">
        <button class="btn-primary" @click="saveProfile" :disabled="saving">保存</button>
      </div>
    </div>
    
    <div class="settings-card">
      <div class="form-section">
        <h3>修改密码</h3>
        
        <div class="form-item">
          <label>原密码</label>
          <input v-model="passwordForm.oldPassword" type="password" placeholder="原密码" />
        </div>
        
        <div class="form-item">
          <label>新密码</label>
          <input v-model="passwordForm.newPassword" type="password" placeholder="新密码" />
        </div>
        
        <div class="form-item">
          <label>确认密码</label>
          <input v-model="passwordForm.confirmPassword" type="password" placeholder="确认新密码" />
        </div>
      </div>
      
      <div class="form-actions">
        <button class="btn-secondary" @click="changePassword" :disabled="saving">修改密码</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, watch } from 'vue'
import { ElMessage } from 'element-plus'
import { useUserStore } from '@/stores/user'
import request from '@/utils/request'

const userStore = useUserStore()
const saving = ref(false)
const avatarInput = ref(null)

const form = reactive({
  nickname: '',
  bio: '',
  email: '',
  phone: '',
  gender: '',
  avatar: ''
})

const passwordForm = reactive({
  oldPassword: '',
  newPassword: '',
  confirmPassword: ''
})

const loadProfile = async () => {
  // 确保先获取最新的用户信息
  if (!userStore.userInfo) {
    await userStore.getUserInfo()
  }
  if (userStore.userInfo) {
    form.nickname = userStore.userInfo.nickname || ''
    form.bio = userStore.userInfo.bio || ''
    form.email = userStore.userInfo.email || ''
    form.phone = userStore.userInfo.phone || ''
    form.gender = userStore.userInfo.gender || ''
    form.avatar = userStore.userInfo.avatar || ''
  }
}

// 监听userStore变化，同步更新表单
watch(() => userStore.userInfo, (newVal) => {
  if (newVal) {
    form.nickname = newVal.nickname || ''
    form.bio = newVal.bio || ''
    form.email = newVal.email || ''
    form.phone = newVal.phone || ''
    form.gender = newVal.gender || ''
    form.avatar = newVal.avatar || ''
  }
}, { deep: true })

const handleAvatarChange = async (e) => {
  const file = e.target.files[0]
  if (!file) return
  
  const formData = new FormData()
  formData.append('file', file)
  
  try {
    const res = await request.post('/file/upload', formData)
    form.avatar = res.data
    ElMessage.success('上传成功')
  } catch (e) { ElMessage.error('上传失败') }
}

const saveProfile = async () => {
  if (!form.nickname) { ElMessage.warning('请输入昵称'); return }
  
  saving.value = true
  try {
    await request.put('/user/info', form)
    await userStore.getUserInfo()
    ElMessage.success('保存成功')
  } catch (e) {
    ElMessage.error(e.message || '保存失败')
  } finally { saving.value = false }
}

const changePassword = async () => {
  if (!passwordForm.oldPassword) { ElMessage.warning('请输入原密码'); return }
  if (!passwordForm.newPassword) { ElMessage.warning('请输入新密码'); return }
  if (passwordForm.newPassword !== passwordForm.confirmPassword) { ElMessage.warning('两次密码不一致'); return }
  
  saving.value = true
  try {
    await request.put('/user/info', passwordForm)
    ElMessage.success('密码修改成功')
    passwordForm.oldPassword = ''
    passwordForm.newPassword = ''
    passwordForm.confirmPassword = ''
  } catch (e) {
    ElMessage.error(e.message || '修改失败')
  } finally { saving.value = false }
}

onMounted(() => loadProfile())
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.settings-page { max-width: 600px; }

.page-header {
  margin-bottom: $spacing-xl;
  h1 { font-size: 22px; font-weight: 400; color: wabi-color(text-primary); letter-spacing: 2px; }
}

.settings-card {
  @include wabi-card;
  padding: $spacing-xl;
  margin-bottom: $spacing-lg;
}

.form-section {
  h3 {
    font-size: 14px; font-weight: 500; color: wabi-color(text-primary);
    margin-bottom: $spacing-lg; padding-bottom: $spacing-sm;
    border-bottom: 1px solid wabi-color(border-light);
  }
}

.form-item {
  margin-bottom: $spacing-md;
  
  label {
    display: block;
    font-size: 13px;
    color: wabi-color(text-secondary);
    margin-bottom: $spacing-xs;
  }
  
  input, textarea {
    @include wabi-input;
    width: 100%;
  }
  
  textarea { resize: vertical; }
  
  :deep(.el-select) { width: 100%; }
}

.avatar-upload {
  display: flex;
  align-items: center;
  gap: $spacing-md;
  
  button {
    @include wabi-button;
    padding: $spacing-xs $spacing-md;
    font-size: 12px;
  }
}

.form-actions {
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
</style>
