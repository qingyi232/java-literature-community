# 文学兴趣社区平台

基于 Spring Boot + Vue 3 的文学兴趣社区平台

## 技术栈

### 后端
- Spring Boot 2.7.18
- MyBatis-Plus 3.5.4
- MySQL 8.0
- Redis
- JWT 认证

### 前端
- Vue 3 + Vite
- Element Plus
- Pinia
- Vue Router
- WangEditor 富文本编辑器

## 功能模块

### 用户端
- 用户管理：注册、登录、个人信息管理、关注/粉丝
- 文章管理：发布、编辑、删除、点赞、收藏、自动保存草稿
- 评论系统：支持楼中楼回复
- 圈子功能：创建圈子、加入/退出圈子
- 消息通知：点赞、评论、关注等通知（WebSocket实时推送）
- 成就系统：签到、成就徽章
- 推荐系统：热门文章、相似文章推荐

### 管理后台
- 仪表盘：数据统计、趋势图表
- 用户管理：用户列表、禁用/启用
- 文章管理：文章审核、删除
- 评论管理：评论删除
- 圈子管理：圈子禁用/启用

## 运行说明

### 1. 数据库初始化

```sql
-- 执行 database/init.sql 创建数据库和表
mysql -u root -p < database/init.sql
```

### 2. 启动 Redis

```bash
redis-server
```

### 3. 后端启动

```bash
cd backend

# 修改 application.yml 中的数据库配置

# Maven 打包运行
mvn spring-boot:run

# 或者打包后运行
mvn clean package
java -jar target/literary-community-1.0.0.jar
```

后端启动后访问：http://localhost:8080
Swagger 文档：http://localhost:8080/swagger-ui/index.html

### 4. 前端启动

```bash
cd frontend

# 安装依赖
npm install

# 开发模式运行
npm run dev

# 生产构建
npm run build
```

前端启动后访问：http://localhost:3000

### 5. 管理后台

访问：http://localhost:3000/admin/login
默认账号：admin
默认密码：admin123

## 项目结构

```
literary-community/
├── backend/                    # 后端项目
│   ├── src/main/java/com/literary/
│   │   ├── common/            # 通用类
│   │   ├── config/            # 配置类
│   │   ├── controller/        # 控制器
│   │   ├── dto/               # 数据传输对象
│   │   ├── entity/            # 实体类
│   │   ├── exception/         # 异常处理
│   │   ├── interceptor/       # 拦截器
│   │   ├── mapper/            # MyBatis Mapper
│   │   ├── service/           # 服务层
│   │   ├── utils/             # 工具类
│   │   └── vo/                # 视图对象
│   └── src/main/resources/
│       └── application.yml    # 配置文件
├── frontend/                   # 前端项目
│   ├── src/
│   │   ├── components/        # 组件
│   │   ├── layouts/           # 布局
│   │   ├── router/            # 路由
│   │   ├── stores/            # Pinia 状态管理
│   │   ├── styles/            # 样式
│   │   ├── utils/             # 工具
│   │   └── views/             # 页面
│   └── package.json
└── database/
    └── init.sql               # 数据库初始化脚本
```

## 配置说明

### 后端配置 (application.yml)

- 数据库连接：修改 `spring.datasource` 配置
- Redis 连接：修改 `spring.redis` 配置
- 文件上传路径：修改 `file.upload-path` 配置
- JWT 密钥：修改 `jwt.secret` 配置

### 前端配置 (vite.config.js)

- API 代理：默认代理到 `http://localhost:8080`
