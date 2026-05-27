<template>
  <div class="login-page">
    <div class="login-card">
      <div class="card-header">
        <h1>墨</h1>
        <p>{{ isAdmin ? '管理后台' : '静心而入' }}</p>
      </div>

      <div class="login-tabs">
        <span :class="{ active: !isAdmin }" @click="isAdmin = false">用户登录</span>
        <span :class="{ active: isAdmin }" @click="isAdmin = true">管理员登录</span>
      </div>
      
      <el-form :model="form" :rules="rules" ref="formRef" class="login-form">
        <el-form-item prop="username">
          <el-input v-model="form.username" :placeholder="isAdmin ? '管理员账号' : '用户名'" size="large" />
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
        <el-form-item>
          <button type="button" class="submit-btn" @click="handleLogin" :disabled="loading">
            {{ loading ? '...' : '登录' }}
          </button>
        </el-form-item>
      </el-form>
      
      <div class="card-footer" v-if="!isAdmin">
        <span>尚无账号？</span>
        <router-link to="/register">注册</router-link>
      </div>
    </div>
    
    <!-- 装饰性诗句 -->
    <div class="poem">
      <p>「 落花人独立 」</p>
      <p>「 微雨燕双飞 」</p>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useUserStore } from '@/stores/user'
import request from '@/utils/request'

const router = useRouter()
const userStore = useUserStore()
const formRef = ref()
const loading = ref(false)
const isAdmin = ref(false)

const form = reactive({
  username: '',
  password: ''
})

const rules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }]
}

const handleLogin = async () => {
  await formRef.value.validate()
  loading.value = true
  try {
    if (isAdmin.value) {
      const res = await request.post('/admin/login', form)
      localStorage.setItem('adminToken', res.data)
      ElMessage.success('管理员登录成功')
      router.push('/admin/dashboard')
    } else {
      await userStore.login(form)
      ElMessage.success('欢迎回来')
      router.push('/')
    }
  } finally {
    loading.value = false
  }
}
</script>

<style lang="scss" scoped>
@import '@/styles/wabi-sabi.scss';

.login-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: wabi-color(bg-main);
  @include paper-texture;
  position: relative;
}

.login-card {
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

.login-tabs {
  display: flex;
  justify-content: center;
  gap: $spacing-lg;
  margin-bottom: $spacing-lg;
  
  span {
    font-size: 14px;
    color: wabi-color(text-muted);
    cursor: pointer;
    padding-bottom: $spacing-xs;
    border-bottom: 2px solid transparent;
    transition: all $transition-base;
    letter-spacing: 1px;
    
    &.active {
      color: wabi-color(text-primary);
      border-bottom-color: wabi-color(accent);
    }
    
    &:hover {
      color: wabi-color(text-secondary);
    }
  }
}

.login-form {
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
  right: $spacing-2xl;
  text-align: right;
  
  p {
    font-size: 13px;
    color: wabi-color(text-muted);
    letter-spacing: 2px;
    margin: $spacing-xs 0;
    opacity: 0.6;
  }
}
</style>
