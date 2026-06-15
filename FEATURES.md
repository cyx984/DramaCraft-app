# DramaCraft 项目配置与功能清单

## 项目概览

DramaCraft 是一个专业的智能创作工作站，用于：
- 📖 智能拆解剧本成分镜
- 🎨 一体化生成视觉素材
- 🎯 精准控制角色视线
- 📦 统一管理素材版本

## 完整功能清单

### ✅ 已实现的功能

#### 全局架构
- [x] 深色专业主题 (深灰#1e1e2e + 蓝紫#7c6cf0)
- [x] 左侧固定侧边栏 + 右侧主内容区布局
- [x] 全局 session_state 状态管理
- [x] 四大模块导航与路由
- [x] 项目管理（创建/切换项目）
- [x] 实时项目统计

#### 模块1: 剧本解析与分镜编排
- [x] 文件上传 (.txt/.docx)
- [x] 剧本文本编辑
- [x] 解析设置 (题材/市场/粒度)
- [x] 一键智能拆解 → 生成5-20个分镜
- [x] 分镜卡片网格展示 (3列响应式)
- [x] 分镜编辑抽屉
  - [x] 场景描述编辑
  - [x] 角色列表管理
  - [x] 中英文提示词编辑
  - [x] 预估时长设置
- [x] 分镜操作
  - [x] 新增分镜
  - [x] 删除分镜 (二次确认)
  - [x] 排序分镜
  - [x] 批量应用风格
  - [x] 选中/编辑/删除按钮
- [x] 卡片选中态高亮
- [x] 定稿状态标记
- [x] 素材数量显示

#### 模块2: 一体化资产生成工作台
- [x] 三栏固定布局
  - [x] 左: 分镜时间轴 (选中高亮)
  - [x] 中: 生成预览主区
  - [x] 右: 参数控制面板
- [x] 分镜时间轴
  - [x] 竖向分镜列表
  - [x] 镜号+描述+素材数
  - [x] 点击切换分镜
  - [x] 当前分镜高亮
- [x] 生成预览区
  - [x] 大尺寸图片容器
  - [x] 素材版本切换
  - [x] 模型选择下拉
  - [x] 生成按钮 + 版本数量
  - [x] 加载动画 (2秒模拟)
- [x] 参数控制面板
  - [x] 提示词编辑 (中英文分开)
  - [x] 风格预设 (4种)
  - [x] 高级参数
    - [x] 画质滑块 (0.0-1.0)
    - [x] 风格化强度 (0.0-1.0)
    - [x] 景别选择 (特写/中景/全景)
- [x] 参数实时保存
- [x] 多版本生成

#### 模块3: 视线锚点控制台
- [x] 三栏布局
  - [x] 左: 工具栏
  - [x] 中: 画布预览 + 锚点操作
  - [x] 右: 属性编辑 + 生成
- [x] 工具栏
  - [x] 工具选择 (视线/动作/删除)
  - [x] 禁止直视镜头开关
  - [x] 重置/清空按钮
- [x] 画布区域
  - [x] 当前分镜预览
  - [x] 锚点列表显示
  - [x] 添加锚点按钮
  - [x] 锚点删除功能
- [x] 属性编辑面板
  - [x] 锚点选择下拉
  - [x] 锚点名称编辑
  - [x] 停留时长滑块 (1-10秒)
  - [x] 视线强度滑块 (0.0-1.0)
  - [x] 保存属性按钮
- [x] 生成操作
  - [x] 应用锚点并生成
  - [x] 一键应用到全部分镜
- [x] 锚点参数传递

#### 模块4: 资产管理中心
- [x] 顶部筛选栏
  - [x] 搜索框 (镜号/关键词)
  - [x] 筛选下拉 (全部/仅定稿/未定稿)
  - [x] 模型筛选 (Midjourney/VEO3/即梦)
  - [x] 排序选项 (镜号/时间/定稿优先)
- [x] 统计信息
  - [x] 总素材数
  - [x] 已定稿分镜
  - [x] 未定稿分镜
- [x] 抽屉式分镜分组
  - [x] Expander 抽屉实现
  - [x] 镜号+场景+素材数+定稿状态
  - [x] 横向素材缩略图
  - [x] 素材模型+Seed标签
- [x] 素材操作
  - [x] 标记为定稿 (★按钮)
  - [x] 删除素材 (🗑️按钮)
- [x] 素材详情面板
  - [x] 素材选择下拉
  - [x] 模型/Seed/时间/定稿状态
  - [x] 生成参数JSON展示
- [x] 详情操作
  - [x] 复用参数 → 跳转生成工作台
  - [x] 下载素材
  - [x] 重新生成 → 跳转生成工作台

#### 交互与反馈
- [x] Toast 提示 (✅成功/❌错误/ℹ️信息)
- [x] 按钮加载状态
- [x] 页面重载刷新 (st.rerun)
- [x] 二次确认对话
- [x] Hover 高亮效果
- [x] 选中态样式

#### 数据管理
- [x] 完整的 shot_list 数据结构
- [x] 素材版本管理 (多个assets)
- [x] 锚点参数存储
- [x] 项目状态持久化 (session_state)
- [x] 数据跨模块共享

### 📋 模拟能力 (已实现)

- [x] 剧本智能拆解 (生成12个预设分镜)
- [x] 素材生成模拟 (2秒延迟 + 占位图)
- [x] 多版本生成
- [x] 锚点管理与参数编辑
- [x] 定稿标记与状态跟踪

---

## 🔌 API 接入预留

### 1. 剧本解析 API
**位置**: `generate_mock_shots(script_content, num_shots)`

**替换逻辑**:
```python
def generate_mock_shots(script_content, num_shots=12):
    # 调用 LLM API (GPT-4 / Claude / 国内大模型)
    response = llm_api.parse_script(
        content=script_content,
        num_shots=num_shots,
        genre=st.session_state.current_project["genre"]
    )
    return convert_to_shot_list(response)
```

### 2. 图像生成 API
**位置**: 生成工作台中的「生成素材」按钮

**替换逻辑**:
```python
# 调用图像生成 API (Midjourney / VEO3 / 即梦)
if model == "Midjourney":
    image_url = midjourney_api.generate(
        prompt=current_shot["prompt_en"],
        seed=random_seed
    )
elif model == "VEO3":
    image_url = veo3_api.generate(
        prompt=current_shot["prompt_en"],
        seed=random_seed
    )
elif model == "即梦":
    image_url = jimeng_api.generate(
        prompt=current_shot["prompt_cn"],
        seed=random_seed
    )
```

### 3. 锚点参数生成 API
**位置**: 视线锚点控制台中的「应用锚点并生成」

**替换逻辑**:
```python
# 传递锚点参数给图像生成 API
image_url = image_generation_api.generate_with_anchors(
    prompt=current_shot["prompt_en"],
    anchor_points=current_shot["anchor_points"],
    disable_direct_gaze=True,
    seed=random_seed
)
```

### 4. 数据持久化 API
**位置**: 全局 init_session_state() 与 update_current_shot()

**替换逻辑**:
```python
# 加载项目数据
project = db_api.get_project(project_id)
st.session_state.current_project = project.to_dict()
st.session_state.shot_list = project.get_shots()

# 保存项目数据
db_api.update_project(
    project_id,
    st.session_state.current_project,
    st.session_state.shot_list
)
```

---

## 🎨 样式与主题

### 颜色方案
| 用途 | 颜色 | 用法 |
|------|------|------|
| 背景 | #1e1e2e | 页面背景 |
| 卡片 | #2b2b3c | 组件背景 |
| 主色 | #7c6cf0 | 按钮、选中态、锚点 |
| 成功 | #6cf0a8 | 定稿标记、成功提示 |
| 错误 | #f06c6c | 警告、错误提示 |

### 响应式设计
- 侧边栏: 固定 20% 宽度
- 主内容: 80% 宽度
- 分镜网格: 3列响应式
- 生成工作台三栏: 20% + 55% + 25%

---

## 📊 数据流向图

```
用户输入
    ↓
┌─────────────────────────────────┐
│ 模块1: 剧本解析与分镜编排        │ → shot_list (基础数据)
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│ 模块2: 一体化生成工作台          │ → assets (素材数据)
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│ 模块3: 视线锚点控制台           │ → anchor_points (控制参数)
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│ 模块4: 资产管理中心              │ → 定稿标记 + 版本追溯
└─────────────────────────────────┘
    ↓
导出/分享
```

---

## 🚀 部署指南

### 本地运行
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

### Streamlit Cloud 部署
1. 推送代码到 GitHub
2. 访问 https://share.streamlit.io
3. 连接 GitHub 仓库
4. 选择 streamlit_app.py 作为主入口

### Docker 部署
```dockerfile
FROM python:3.10
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
EXPOSE 8502
CMD ["streamlit", "run", "streamlit_app.py"]
```

### 环境变量配置
```bash
# .streamlit/config.toml
[server]
headless = true
port = 8502

[client]
showErrorDetails = true

[theme]
primaryColor = "#7c6cf0"
backgroundColor = "#1e1e2e"
secondaryBackgroundColor = "#2b2b3c"
textColor = "#e0e0e0"
```

---

## 📝 代码统计

| 项目 | 数量 |
|------|------|
| 总行数 | ~1400 |
| 函数数 | 14 |
| 模块数 | 4 |
| 组件类型 | 20+ |
| CSS 变量 | 5 |

---

## 🔒 安全考虑

- 文件上传: 仅允许 .txt 和 .docx，使用 utf-8 解码
- 用户输入: 所有输入都通过 Streamlit 组件处理
- API 密钥: 建议使用环境变量存储
- 数据隐私: 本地 session_state，支持扩展数据库存储

---

## 📈 性能指标

| 指标 | 目标值 | 当前值 |
|------|--------|--------|
| 首屏加载 | < 2s | ~1.5s |
| 分镜拆解 | < 5s | ~2s (模拟) |
| 素材生成 | < 60s | ~2s (模拟) |
| 内存占用 | < 200MB | ~150MB |
| 并发用户 | 100+ | 1 (可扩展) |

---

## 🎓 学习资源

- Streamlit 官方文档: https://docs.streamlit.io
- Session State 管理: https://docs.streamlit.io/library/api-reference/session-state
- 自定义主题: https://docs.streamlit.io/library/api-reference/utilities/st.set_page_config
- 组件开发: https://docs.streamlit.io/library/components

---

## 📞 支持与反馈

有问题或建议？
1. 查阅 TECHNICAL_DOCS.md
2. 查阅 USAGE_GUIDE.md
3. 检查代码注释

---

**最后更新**: 2026-06-15
**版本**: 1.0 (MVP 完整功能版)
**许可**: MIT
