<template>
  <div class="admin-login-page">
    <div class="login-card">
      <div class="card-header">
        <h1>墨</h1>
        <p>管理后台</p>
      </div>
      
      <el-form :model="form" :rules="rules" ref="formRef" class="login-form">
        <el-form-item prop="username">
          <el-input v-model="form.username" placeholder="管理员账号" size="large" />
        </el-form-item>
        <el-form-item prop="password">
          <el-input v-model="form.password" type="password" placeholder="密码" size="large" show-password />
        </el-form-item>
        <el-form-item>
          <button type="button" class="submit-btn" @click="handleLogin" :disabled="loading">
            {{ loading ? '...' : '登录' }}
          </button>
        </el-form-item>
      </el-form>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import request from '@/utils/request'

const router = useRouter()
const formRef = ref()
const loading = ref(false)

const form = reactive({ username: '', password: '' })
const rules = {
  username: [{ required: true, message: '请输入账号', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }]
}

const handleLogin = async () => {
  await formRef.value.validate()
  loading.value = true
  try {
    const res = await request.post('/admin/login', form)
    localStorage.setItem('adminToken', res.data)
    ElMessage.success('登录成功')
    router.push('/admin/dashboard')
  } finally { loading.value = false }
}
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.admin-login-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: wabi-color(bg-secondary);
  @include linen-texture;
}

.login-card {
  width: 340px;
  padding: $spacing-2xl $spacing-xl;
  @include wabi-card;
  background-color: wabi-color(bg-main);
}

.card-header {
  text-align: center;
  margin-bottom: $spacing-xl;
  
  h1 { font-size: 36px; font-weight: 400; color: wabi-color(text-primary); margin-bottom: $spacing-xs; }
  p { font-size: 12px; color: wabi-color(text-muted); letter-spacing: 4px; }
}

.login-form {
  :deep(.el-form-item) { margin-bottom: $spacing-md; }
  :deep(.el-input__wrapper) { background-color: transparent !important; }
}

.submit-btn {
  width: 100%;
  padding: 12px;
  margin-top: $spacing-sm;
  background-color: wabi-color(text-primary);
  border: 1px solid wabi-color(text-primary);
  color: wabi-color(bg-main);
  font-family: $font-family-base;
  font-size: 14px;
  letter-spacing: 2px;
  cursor: pointer;
  transition: all $transition-base;
  
  &:hover { opacity: 0.8; }
  &:disabled { opacity: 0.5; cursor: not-allowed; }
}
</style>
