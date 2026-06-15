# DramaCraft 技术文档

## 代码结构概览

```
streamlit_app.py
├── 全局配置 (st.set_page_config + CSS)
├── Session State 初始化 (init_session_state)
├── 工具函数集
│   ├── generate_mock_shots()
│   ├── get_current_shot()
│   ├── update_current_shot()
│   └── show_toast()
├── 模块1: render_script_analysis_page()
├── 模块2: render_generation_workspace()
├── 模块3: render_anchor_points_console()
├── 模块4: render_asset_management()
└── 主入口 main()
```

---

## Session State 数据结构

### 全局配置
```python
st.session_state = {
    # 项目信息
    "current_project": {
        "project_name": str,           # 项目名称
        "script_content": str,         # 原始剧本内容
        "target_market": str,          # 目标市场
        "genre": str                   # 题材分类
    },
    
    # 分镜列表（核心数据）
    "shot_list": [
        {
            "shot_id": str,            # 唯一ID (shot_001)
            "shot_num": int,           # 镜号
            "scene_desc": str,         # 场景描述
            "characters": list,        # 角色列表
            "prompt_cn": str,          # 中文提示词
            "prompt_en": str,          # 英文提示词
            "anchor_points": [
                {
                    "name": str,       # 锚点名称
                    "x": int,          # X坐标
                    "y": int,          # Y坐标
                    "duration": int,   # 停留时长(秒)
                    "intensity": float,# 视线强度(0-1)
                    "type": str        # 类型(gaze/action)
                }
            ],
            "assets": [
                {
                    "asset_id": str,   # 素材ID
                    "model": str,      # 生成模型
                    "url": str,        # 图片URL
                    "seed": int,       # 随机种子
                    "created_at": str, # 生成时间
                    "is_final": bool,  # 是否定稿
                    "params": dict     # 生成参数
                }
            ],
            "is_final": bool           # 是否定稿
        }
    ],
    
    # 当前选中状态
    "current_shot_id": str,            # 当前选中分镜ID
    "current_page": str,               # 当前页面
    "projects": list,                  # 项目列表
    
    # UI状态
    "editing_shot": bool,              # 编辑模式
    "confirm_delete": str,             # 删除确认
    "show_style_panel": bool           # 风格面板显示
}
```

---

## 核心工具函数

### `init_session_state()`
初始化所有 session_state 字段。在应用启动时调用一次。

```python
def init_session_state():
    if "current_project" not in st.session_state:
        st.session_state.current_project = {...}
    # ... 初始化其他字段
```

**用途**: 确保应用重启不会因缺失字段而崩溃

---

### `generate_mock_shots(script_content, num_shots=12)`
生成模拟分镜数据

**参数**:
- `script_content`: 剧本内容（当前未使用，可扩展为API调用）
- `num_shots`: 生成分镜数量

**返回**: 分镜列表

**模拟逻辑**:
1. 根据题材从预设场景库随机选择
2. 为每个分镜生成ID、镜号、角色、提示词
3. 创建初始素材版本（占位图）

**API 接入**:
```python
# 替换为真实API调用
def generate_mock_shots(script_content, num_shots=12):
    # 调用 LLM 拆解 API
    response = llm_api.parse_script(script_content, num_shots)
    return response.get("shots")
```

---

### `get_current_shot()`
获取当前选中分镜对象

```python
current_shot = get_current_shot()
if current_shot:
    print(f"当前分镜: #{current_shot['shot_num']}")
```

---

### `update_current_shot(shot_data)`
保存当前分镜的修改

```python
current_shot["scene_desc"] = "新描述"
update_current_shot(current_shot)
```

---

### `show_toast(message, message_type="info")`
显示状态提示

```python
show_toast("操作成功", "success")  # ✅
show_toast("出错了", "error")     # ❌
show_toast("提示信息", "info")    # ℹ️
```

---

## 模块详解

### 模块1: 剧本解析与分镜编排

#### 页面结构
```
┌─ 上半区 (40%)
│  ├─ 左: 文件上传 + 剧本文本框
│  └─ 右: 解析设置 + 拆解按钮
│
└─ 下半区 (60%)
   ├─ 批量操作栏
   └─ 分镜卡片网格 (3列)
```

#### 核心逻辑

**文件上传处理**:
```python
uploaded_file = st.file_uploader("支持 .txt 和 .docx 格式", type=["txt", "docx"])
if uploaded_file:
    content = uploaded_file.getvalue().decode("utf-8", errors="ignore")
    st.session_state.current_project["script_content"] = content
```

**智能拆解**:
```python
if st.button("🚀 一键智能拆解分镜"):
    if script_content.strip():
        st.session_state.shot_list = generate_mock_shots(script_content, num_shots)
        st.session_state.current_shot_id = st.session_state.shot_list[0]["shot_id"]
        show_toast(f"已成功拆解为 {len(shot_list)} 个分镜", "success")
        st.rerun()
```

**分镜编辑**:
- 点击「编辑」展开编辑面板
- 支持修改: 场景描述、角色、中英文提示词、预估时长
- 保存后立即更新 shot_list

**分镜操作**:
- ✏️ 编辑: 展开编辑面板
- 🗑️ 删除: 二次确认后移除
- 📌 选中: 设为当前分镜

---

### 模块2: 一体化资产生成工作台

#### 页面结构
```
┌──────────────────────────────────────────────┐
│ 左栏(20%)  │ 中栏(55%)  │ 右栏(25%)         │
├────────────┼────────────┼──────────────────┤
│分镜时间轴  │生成预览    │参数控制          │
│            │            │├─提示词编辑      │
│·镜001      │·预览图     │├─风格预设        │
│·镜002      │·版本切换   │└─高级参数        │
│·镜003      │·生成控制   │                  │
│            │            │                  │
└────────────┴────────────┴──────────────────┘
```

#### 核心逻辑

**分镜时间轴选择**:
```python
for shot in st.session_state.shot_list:
    is_current = shot["shot_id"] == st.session_state.current_shot_id
    if st.button(...):
        st.session_state.current_shot_id = shot["shot_id"]
        st.rerun()
```

**素材生成**:
```python
if st.button("🚀 生成素材", type="primary"):
    with st.spinner("生成中..."):
        time.sleep(2)  # 模拟API调用
        
        for i in range(int(version_num)):
            new_asset = {
                "asset_id": f"asset_{current_shot['shot_num']}_{len(...)+1}",
                "model": model,
                "url": placeholder,  # 真实API会返回图片URL
                "seed": random.randint(10000, 99999),
                "created_at": datetime.now().isoformat(),
                "is_final": False,
                "params": {...}
            }
            current_shot["assets"].insert(0, new_asset)
        
        update_current_shot(current_shot)
        show_toast(f"已生成 {version_num} 个版本", "success")
        st.rerun()
```

**参数更新**:
- 提示词: 实时保存到 current_shot
- 风格预设: 追加提示词
- 高级参数: 保存到生成参数

---

### 模块3: 视线锚点控制台

#### 核心概念
- **视线锚点**: 角色应该看向的位置
- **禁止直视**: 防止角色正对摄像机
- **批量应用**: 同一视线逻辑应用到所有分镜

#### 页面结构
```
┌──────────────────────────────────┐
│ 左工具栏 │ 中画布 │ 右属性面板    │
├──────────┼────────┼─────────────┤
│·视线工具 │·预览图 │·锚点属性    │
│·动作工具 │·锚点列 │·生成按钮    │
│·删除工具 │·        │·批量应用    │
│         │        │             │
└──────────┴────────┴─────────────┘
```

#### 核心逻辑

**添加锚点**:
```python
if st.button("➕ 添加视线锚点"):
    new_anchor = {
        "name": f"锚点{len(anchor_points)+1}",
        "x": random.randint(200, 600),
        "y": random.randint(150, 450),
        "duration": 2,
        "intensity": 0.8,
        "type": "gaze"
    }
    current_shot["anchor_points"].append(new_anchor)
    update_current_shot(current_shot)
    st.rerun()
```

**编辑锚点属性**:
```python
if st.button("💾 保存属性"):
    current_shot["anchor_points"][selected_idx] = {
        "name": anchor_name,
        "x": ...,
        "y": ...,
        "duration": anchor_duration,
        "intensity": anchor_intensity,
        "type": "gaze"
    }
    update_current_shot(current_shot)
    st.rerun()
```

**应用生成**:
```python
if st.button("🚀 应用锚点并生成"):
    new_asset = {
        "model": "VEO3_with_anchors",
        "params": {
            "anchor_points": len(anchor_points),
            "disable_direct_gaze": disable_direct_gaze
        }
    }
    # 传递锚点参数给图像生成API
    current_shot["assets"].insert(0, new_asset)
```

**批量应用**:
```python
if st.button("📢 一键应用到全部分镜"):
    for shot in st.session_state.shot_list:
        shot["anchor_points"] = current_shot["anchor_points"].copy()
    show_toast(f"已应用到所有分镜")
```

---

### 模块4: 资产管理中心

#### 页面结构
```
┌─ 顶部筛选栏
│  ├─ 搜索框
│  ├─ 筛选下拉 (全部/仅定稿/未定稿)
│  ├─ 模型筛选
│  └─ 排序选项
│
├─ 统计信息
│
└─ 抽屉式分镜分组
   └─ 素材详情面板
```

#### 核心逻辑

**筛选逻辑**:
```python
for shot in st.session_state.shot_list:
    # 关键词搜索
    if search_keyword.strip():
        if search_keyword.lower() not in shot["scene_desc"].lower():
            continue
    
    # 定稿筛选
    if filter_type == "仅定稿" and not shot["is_final"]:
        continue
    
    # 模型筛选
    if filter_model != "全部":
        has_model = any(a["model"] == filter_model for a in shot["assets"])
        if not has_model:
            continue
```

**定稿标记**:
```python
if st.button("★"):  # 标记为定稿
    for a in shot["assets"]:
        a["is_final"] = False
    shot["assets"][asset_idx]["is_final"] = True
    shot["is_final"] = True
    update_current_shot(shot)
```

**复用参数**:
```python
if st.button("📥 复用参数"):
    st.session_state.current_shot_id = shot["shot_id"]
    st.session_state.current_page = "一体化生成工作台"
    st.rerun()
```

---

## UI 样式系统

### CSS 变量
```css
:root {
    --primary-bg: #1e1e2e;        /* 主背景 */
    --card-bg: #2b2b3c;           /* 卡片背景 */
    --primary-color: #7c6cf0;     /* 主色 */
    --success-color: #6cf0a8;     /* 成功色 */
    --error-color: #f06c6c;       /* 错误色 */
}
```

### 卡片样式 `.shot-card`
- 基础: #2b2b3c 背景 + 圆角 + 边距
- Hover: 边框变色为 #7c6cf0 + 轻微位移
- 选中: 边框高亮 + 背景加深

### 徽章样式
- `.success-badge`: 绿色背景 + 黑字
- `.error-badge`: 红色背景 + 白字

---

## 扩展指南

### 添加新的解析模型
```python
def generate_mock_shots_advanced(script_content, model="gpt4"):
    # 调用不同的AI模型
    if model == "gpt4":
        api = OpenAI(model="gpt-4")
    elif model == "claude":
        api = Anthropic(model="claude-3")
    
    response = api.parse_script(script_content)
    return response
```

### 集成数据库
```python
from sqlalchemy import create_engine

engine = create_engine("postgresql://...")
project = db.session.query(Project).get(project_id)

# 加载到 session_state
st.session_state.shot_list = project.shots
```

### 添加多用户支持
```python
import streamlit_authenticator as stauth

authenticator = stauth.Authenticate(...)
name, authentication_status, username = authenticator.login()

if authentication_status:
    # 基于用户ID加载数据
    user_projects = db.query_user_projects(username)
```

### 集成实时协作
```python
from firebase_admin import firestore

db = firestore.client()

def sync_to_firebase():
    db.collection("projects").document(project_id).set({
        "shot_list": st.session_state.shot_list,
        "timestamp": datetime.now()
    })
```

---

## 性能优化建议

1. **虚拟滚动**: 分镜很多时，使用虚拟滚动优化性能
2. **图片缓存**: CDN缓存生成的素材图片
3. **数据库查询**: 分页加载分镜数据
4. **WebSocket**: 实时协作时使用WebSocket代替频繁的HTTP请求

---

## 调试技巧

### 查看当前状态
```python
st.write(st.session_state)
```

### 打印日志
```python
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)
logger.info(f"生成分镜: {shot_list}")
```

### 清除缓存
```bash
streamlit cache clear
rm -rf .streamlit
```

---

## 常见问题排查

**Q: 页面切换后数据丢失？**
A: 检查是否正确调用 `update_current_shot()` 保存修改

**Q: 按钮点击无反应？**
A: 确保使用 `st.rerun()` 触发页面重载

**Q: 图片显示失败？**
A: 检查图片URL是否正确，确保占位图服务可用

---

## 相关资源

- [Streamlit 文档](https://docs.streamlit.io/)
- [Session State 管理](https://docs.streamlit.io/library/api-reference/session-state)
- [Streamlit Columns 布局](https://docs.streamlit.io/library/api-reference/layout/st.columns)
