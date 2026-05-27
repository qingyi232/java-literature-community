<template>
  <div class="register-page">
    <div class="register-card">
      <div class="card-header">
        <h1>墨</h1>
        <p>开启文学之旅</p>
      </div>
      
      <el-form :model="form" :rules="rules" ref="formRef" class="register-form">
        <el-form-item prop="username">
          <el-input v-model="form.username" placeholder="用户名" size="large" />
        </el-form-item>
        <el-form-item prop="nickname">
          <el-input v-model="form.nickname" placeholder="昵称" size="large" />
        </el-form-item>
        <el-form-item prop="email">
          <el-input v-model="form.email" placeholder="邮箱" size="large" />
        </el-form-item>
        <el-form-item prop="phone">
          <el-input v-model="form.phone" placeholder="手机号" size="large" />
        </el-form-item>
        <el-form-item prop="password">
          <el-input 
            v-model="form.password" 
            type="password" 
            placeholder="密码" 
            size="large" 
            show-password 
          />
        </el-form-item>
        <el-form-item prop="confirmPassword">
          <el-input 
            v-model="form.confirmPassword" 
            type="password" 
            placeholder="确认密码" 
            size="large" 
            show-password 
          />
        </el-form-item>
        <el-form-item>
          <button type="button" class="submit-btn" @click="handleRegister" :disabled="loading">
            {{ loading ? '...' : '注册' }}
          </button>
        </el-form-item>
      </el-form>
      
      <div class="card-footer">
        <span>已有账号？</span>
        <router-link to="/login">登录</router-link>
      </div>
    </div>
    
    <div class="poem">
      <p>「 问渠那得清如许 」</p>
      <p>「 为有源头活水来 」</p>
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

const form = reactive({
  username: '',
  nickname: '',
  email: '',
  phone: '',
  password: '',
  confirmPassword: ''
})

const validateConfirmPassword = (rule, value, callback) => {
  if (value !== form.password) {
    callback(new Error('两次密码不一致'))
  } else {
    callback()
  }
}

const rules = {
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' },
    { min: 3, max: 20, message: '用户名长度3-20位', trigger: 'blur' }
  ],
  nickname: [
    { required: true, message: '请输入昵称', trigger: 'blur' }
  ],
  email: [
    { required: true, message: '请输入邮箱', trigger: 'blur' },
    { type: 'email', message: '请输入正确的邮箱格式', trigger: 'blur' }
  ],
  phone: [
    { required: true, message: '请输入手机号', trigger: 'blur' },
    { pattern: /^1[3-9]\d{9}$/, message: '请输入正确的手机号', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, message: '密码至少6位', trigger: 'blur' }
  ],
  confirmPassword: [
    { required: true, message: '请确认密码', trigger: 'blur' },
    { validator: validateConfirmPassword, trigger: 'blur' }
  ]
}

const handleRegister = async () => {
  await formRef.value.validate()
  loading.value = true
  try {
    await request.post('/user/register', {
      username: form.username,
      nickname: form.nickname,
      email: form.email,
      phone: form.phone,
      password: form.password
    })
    ElMessage.success('注册成功')
    router.push('/login')
  } finally {
    loading.value = false
  }
}
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.register-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: wabi-color(bg-main);
  @include paper-texture;
  position: relative;
}

.register-card {
  width: 340px;
  padding: $spacing-2xl $spacing-xl;
  @include wabi-card;
  border: 1px solid wabi-color(border);
  @include fade-in;
}

.card-header {
  text-align: center;
  margin-bottom: $spacing-xl;
  
  h1 {
    font-size: 48px;
    font-weight: 400;
    color: wabi-color(text-primary);
    margin-bottom: $spacing-sm;
  }
  
  p {
    font-size: 13px;
    color: wabi-color(text-muted);
    letter-spacing: 4px;
  }
}

.register-form {
  :deep(.el-form-item) {
    margin-bottom: $spacing-md;
  }
  
  :deep(.el-input__wrapper) {
    background-color: transparent !important;
  }
}

.submit-btn {
  width: 100%;
  padding: 12px;
  margin-top: $spacing-sm;
  background-color: wabi-color(accent);
  border: 1px solid wabi-color(accent);
  color: wabi-color(bg-main);
  font-family: $font-family-base;
  font-size: 14px;
  letter-spacing: 2px;
  cursor: pointer;
  transition: all $transition-base;
  
  &:hover {
    background-color: wabi-color(accent-light);
    border-color: wabi-color(accent-light);
  }
  
  &:disabled {
    opacity: 0.6;
    cursor: not-allowed;
  }
}

.card-footer {
  text-align: center;
  margin-top: $spacing-lg;
  padding-top: $spacing-lg;
  border-top: 1px solid wabi-color(border-light);
  font-size: 13px;
  color: wabi-color(text-muted);
  
  a {
    color: wabi-color(accent);
    margin-left: $spacing-xs;
    
    &:hover {
      color: wabi-color(text-primary);
    }
  }
}

.poem {
  position: absolute;
  bottom: $spacing-2xl;
  left: $spacing-2xl;
  
  p {
    font-size: 13px;
    color: wabi-color(text-muted);
    letter-spacing: 2px;
    margin: $spacing-xs 0;
    opacity: 0.6;
  }
}
</style>
