# OminAgent

OminAgent 是一个基于领域驱动设计（DDD）架构构建的企业级智能体（Agent）开发与编排平台。它集成了 LangGraph、MCP协议、RAG（检索增强生成）管道以及基础设施级别的可观测性，旨在简化并强化复杂 AI Agent 的落地与管理。

## 🌟 核心特性

- **先进的 Agent 编排**：深度集成 LangGraph 与 MCP 协议，支持构建复杂逻辑与工作流的智能体。
- **强大的 RAG 能力**：内置高性能的 RAG（检索增强生成）管道，支持多格式文档解析与向量检索，提升知识回答的精准度。
- **全链路可观测性**：基于底层基础设施，支持追踪 Agent 执行链路、调用统计和花费管理。
- **高可用与安全性**：基于 Spring Boot 与 JWT 构建安全的后端服务，前端采用 Next.js 15 全栈保护，内置防范常见漏洞的最佳实践。
- **领域驱动设计（DDD）**：严格分层的 Java 后端架构，确保核心业务领域的独立性与高可维护性。

## 🛠️ 技术栈

### 后端 (Java & Spring Boot)
- **框架**：Spring Boot 3.2.3
- **持久层**：MyBatis-Plus
- **数据库**：PostgreSQL, Vector Store (支持 pgvector 等)
- **授权认证**：JWT (JSON Web Token)
- **核心组件**：Langchain4j, RabbitMQ, S3 兼容对象存储

### 前端 (Next.js & React)
- **框架**：Next.js 15, React 19
- **语言**：TypeScript
- **UI & 样式**：Tailwind CSS, Shadcn/ui
- **状态管理**：React Context API (配合 useReducer)

### 基础设施
- **容器化**：Docker & Docker Compose
- **构建工具**：Maven

## 📂 目录结构

```text
OminAgent/
├── OminAgent/                # Java后端核心代码 (基于DDD分层架构)
│   ├── src/main/java/org/xhy/domain/        # 领域层
│   ├── src/main/java/org/xhy/application/   # 应用层
│   ├── src/main/java/org/xhy/infrastructure/# 基础设施层
│   └── src/main/java/org/xhy/interfaces/    # 表现接口层
├── ominagent-frontend-plus/  # Next.js 15 前端工程
├── docker/                   # Docker 部署与编排脚本
├── script/                   # 相关的启动和初始化脚本
└── docs/                     # 项目文档
```

## 🚀 快速开始

我们推荐使用 Docker Compose 来启动本地开发环境，这可以一键启动所有相关服务（PostgreSQL, Redis, RabbitMQ 等）。

### 1. 启动基础设施服务
```bash
# 进入脚本目录
cd script

# 对于 Linux/macOS
./setup_with_compose.sh

# 对于 Windows
setup_with_compose.bat
```

### 2. 启动后端服务 (Spring Boot)
```bash
cd OminAgent
# 编译并运行
./mvn clean compile
./mvn spring-boot:run
```

### 3. 启动前端服务 (Next.js)
```bash
cd ominagent-frontend-plus
# 安装依赖
npm install --legacy-peer-deps
# 启动开发服务器
npm run dev
```

### 💡 默认账号密码
系统初始化完成后，可以使用以下默认账号进行体验：
- **管理员账号**：`admin@ominagent.ai` / `admin123`
- **测试账号**：`test@ominagent.ai` / `test123`

## 🔗 服务访问地址
- **前端门户**: `http://localhost:3000`
- **后端 API**: `http://localhost:8088`
- **高可用网关** (若启用): `http://localhost:8081`

## 📄 许可证

本项目遵循 [MIT License](LICENSE) 协议发布。
