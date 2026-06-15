import streamlit as st
import json
from datetime import datetime
from typing import List, Dict, Any
import random

# ============================================================================
# 全局配置
# ============================================================================
st.set_page_config(
    page_title="DramaCraft 智能创作工作站",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 深色主题CSS注入
st.markdown("""
<style>
    :root {
        --primary-bg: #1e1e2e;
        --card-bg: #2b2b3c;
        --primary-color: #7c6cf0;
        --success-color: #6cf0a8;
        --error-color: #f06c6c;
    }
    
    [data-testid="stAppViewContainer"] {
        background-color: #1e1e2e;
        color: #e0e0e0;
    }
    
    [data-testid="stSidebar"] {
        background-color: #1a1a28;
    }
    
    .stMetric {
        background-color: #2b2b3c;
        padding: 15px;
        border-radius: 8px;
        border-left: 3px solid #7c6cf0;
    }
    
    .shot-card {
        background-color: #2b2b3c;
        padding: 15px;
        border-radius: 8px;
        border: 2px solid transparent;
        transition: all 0.2s;
        cursor: pointer;
        margin-bottom: 10px;
    }
    
    .shot-card:hover {
        border-color: #7c6cf0;
        transform: translateX(2px);
    }
    
    .shot-card-selected {
        border-color: #7c6cf0;
        background-color: #333344;
    }
    
    .success-badge {
        background-color: #6cf0a8;
        color: #000;
        padding: 4px 8px;
        border-radius: 4px;
        font-size: 12px;
        font-weight: bold;
    }
    
    .error-badge {
        background-color: #f06c6c;
        color: #fff;
        padding: 4px 8px;
        border-radius: 4px;
        font-size: 12px;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# Session State 初始化
# ============================================================================
def init_session_state():
    """初始化全局session_state数据结构"""
    if "current_project" not in st.session_state:
        st.session_state.current_project = {
            "project_name": "新项目",
            "script_content": "",
            "target_market": "北美",
            "genre": "哥特超自然"
        }
    
    if "shot_list" not in st.session_state:
        st.session_state.shot_list = []
    
    if "current_shot_id" not in st.session_state:
        st.session_state.current_shot_id = None
    
    if "current_page" not in st.session_state:
        st.session_state.current_page = "剧本解析"
    
    if "projects" not in st.session_state:
        st.session_state.projects = ["新项目"]

init_session_state()

# ============================================================================
# 工具函数
# ============================================================================
def generate_mock_shots(script_content: str, num_shots: int = 12) -> List[Dict[str, Any]]:
    """生成模拟分镜数据"""
    genres = {
        "哥特超自然": ["诡异的走廊", "吸血鬼城堡大厅", "午夜墓地场景"],
        "美式黑帮": ["酒吧密室谈判", "街头对峙", "赌场内部"],
        "赛博朋克": ["霓虹街道", "公司大楼", "地下基地"],
        "日常写实": ["办公室", "咖啡馆", "住宅客厅"]
    }
    
    characters = ["角色A", "角色B", "角色C", "角色D"]
    genre = st.session_state.current_project.get("genre", "哥特超自然")
    scenes = genres.get(genre, ["场景A", "场景B"])
    
    shots = []
    for i in range(num_shots):
        shot_id = f"shot_{i+1:03d}"
        shots.append({
            "shot_id": shot_id,
            "shot_num": i + 1,
            "scene_desc": f"{random.choice(scenes)} - 第{i+1}镜",
            "characters": random.sample(characters, random.randint(1, 3)),
            "prompt_cn": f"镜号{i+1}的场景，需要表现出紧张的气氛和角色情感",
            "prompt_en": f"Shot {i+1}: Scene with tension and character emotion",
            "anchor_points": [],
            "assets": [
                {
                    "asset_id": f"asset_{i+1}_1",
                    "model": random.choice(["Midjourney", "VEO3", "即梦"]),
                    "url": f"https://via.placeholder.com/800x600?text=Shot+{i+1}+Version+1",
                    "seed": random.randint(10000, 99999),
                    "created_at": datetime.now().isoformat(),
                    "is_final": False,
                    "params": {"quality": 0.8, "style_strength": 0.6, "shot_type": "中景"}
                }
            ],
            "is_final": False
        })
    
    return shots


def get_current_shot() -> Dict[str, Any] | None:
    """获取当前选中分镜"""
    if st.session_state.current_shot_id is None:
        return None
    return next((s for s in st.session_state.shot_list if s["shot_id"] == st.session_state.current_shot_id), None)


def update_current_shot(shot_data: Dict[str, Any]):
    """更新当前选中分镜"""
    for i, shot in enumerate(st.session_state.shot_list):
        if shot["shot_id"] == st.session_state.current_shot_id:
            st.session_state.shot_list[i] = shot_data
            break


def show_toast(message: str, message_type: str = "info"):
    """显示提示信息"""
    if message_type == "success":
        st.success(f"✅ {message}")
    elif message_type == "error":
        st.error(f"❌ {message}")
    else:
        st.info(f"ℹ️ {message}")

# ============================================================================
# 模块1：剧本解析与分镜编排页
# ============================================================================
def render_script_analysis_page():
    """剧本解析与分镜编排模块"""
    st.header("📖 剧本解析与分镜编排")
    
    # 上半区：剧本导入与解析
    st.subheader("剧本导入与解析", divider="blue")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.write("**上传剧本文件**")
        uploaded_file = st.file_uploader(
            "支持 .txt 和 .docx 格式",
            type=["txt", "docx"],
            key="script_upload"
        )
        if uploaded_file:
            st.session_state.current_project["script_content"] = uploaded_file.getvalue().decode("utf-8", errors="ignore")
            st.success("文件上传成功")
    
    with col2:
        st.write("**解析设置**")
        genre = st.selectbox(
            "选择题材",
            ["哥特超自然", "美式黑帮", "赛博朋克", "日常写实"],
            index=0,
            key="genre_select"
        )
        st.session_state.current_project["genre"] = genre
        
        target_market = st.selectbox(
            "目标市场",
            ["北美", "欧洲", "亚太", "全球"],
            index=0
        )
        st.session_state.current_project["target_market"] = target_market
        
        shot_granularity = st.radio(
            "镜头粒度",
            ["粗粒度(5-10个)", "中粒度(10-15个)", "细粒度(15-20个)"],
            index=1,
            horizontal=True
        )
        granularity_map = {"粗粒度(5-10个)": 8, "中粒度(10-15个)": 12, "细粒度(15-20个)": 18}

import streamlit as st
import json
from datetime import datetime
from typing import List, Dict, Any
import random

# ============================================================================
# 全局配置
# ============================================================================
st.set_page_config(
    page_title="DramaCraft 智能创作工作站",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 深色主题CSS注入
st.markdown("""
<style>
    :root {
        --primary-bg: #1e1e2e;
        --card-bg: #2b2b3c;
        --primary-color: #7c6cf0;
        --success-color: #6cf0a8;
        --error-color: #f06c6c;
    }
    
    [data-testid="stAppViewContainer"] {
        background-color: #1e1e2e;
        color: #e0e0e0;
    }
    
    [data-testid="stSidebar"] {
        background-color: #1a1a28;
    }
    
    .stMetric {
        background-color: #2b2b3c;
        padding: 15px;
        border-radius: 8px;
        border-left: 3px solid #7c6cf0;
    }
    
    .shot-card {
        background-color: #2b2b3c;
        padding: 15px;
        border-radius: 8px;
        border: 2px solid transparent;
        transition: all 0.2s;
        cursor: pointer;
        margin-bottom: 10px;
    }
    
    .shot-card:hover {
        border-color: #7c6cf0;
        transform: translateX(2px);
    }
    
    .shot-card-selected {
        border-color: #7c6cf0;
        background-color: #333344;
    }
    
    .success-badge {
        background-color: #6cf0a8;
        color: #000;
        padding: 4px 8px;
        border-radius: 4px;
        font-size: 12px;
        font-weight: bold;
    }
    
    .error-badge {
        background-color: #f06c6c;
        color: #fff;
        padding: 4px 8px;
        border-radius: 4px;
        font-size: 12px;
    }
</style>
""", unsafe_allow_html=True)


# ============================================================================
# Session State 初始化
# ============================================================================
def init_session_state():
    """初始化全局session_state数据结构"""
    if "current_project" not in st.session_state:
        st.session_state.current_project = {
            "project_name": "新项目",
            "script_content": "",
            "target_market": "北美",
            "genre": "哥特超自然"
        }
    
    if "shot_list" not in st.session_state:
        st.session_state.shot_list = []
    
    if "current_shot_id" not in st.session_state:
        st.session_state.current_shot_id = None
    
    if "current_page" not in st.session_state:
        st.session_state.current_page = "剧本解析"
    
    if "projects" not in st.session_state:
        st.session_state.projects = ["新项目"]

init_session_state()


# ============================================================================
# 工具函数
# ============================================================================
def generate_mock_shots(script_content: str, num_shots: int = 12) -> List[Dict[str, Any]]:
    """生成模拟分镜数据"""
    genres = {
        "哥特超自然": ["诡异的走廊", "吸血鬼城堡大厅", "午夜墓地场景"],
        "美式黑帮": ["酒吧密室谈判", "街头对峙", "赌场内部"],
        "赛博朋克": ["霓虹街道", "公司大楼", "地下基地"],
        "日常写实": ["办公室", "咖啡馆", "住宅客厅"]
    }
    
    characters = ["角色A", "角色B", "角色C", "角色D"]
    genre = st.session_state.current_project.get("genre", "哥特超自然")
    scenes = genres.get(genre, ["场景A", "场景B"])
    
    shots = []
    for i in range(num_shots):
        shot_id = f"shot_{i+1:03d}"
        shots.append({
            "shot_id": shot_id,
            "shot_num": i + 1,
            "scene_desc": f"{random.choice(scenes)} - 第{i+1}镜",
            "characters": random.sample(characters, random.randint(1, 3)),
            "prompt_cn": f"镜号{i+1}的场景，需要表现出紧张的气氛和角色情感",
            "prompt_en": f"Shot {i+1}: Scene with tension and character emotion",
            "anchor_points": [],
            "assets": [
                {
                    "asset_id": f"asset_{i+1}_1",
                    "model": random.choice(["Midjourney", "VEO3", "即梦"]),
                    "url": f"https://via.placeholder.com/800x600?text=Shot+{i+1}+Version+1",
                    "seed": random.randint(10000, 99999),
                    "created_at": datetime.now().isoformat(),
                    "is_final": False,
                    "params": {"quality": 0.8, "style_strength": 0.6, "shot_type": "中景"}
                }
            ],
            "is_final": False
        })
    
    return shots

def get_current_shot() -> Dict[str, Any] | None:
    """获取当前选中分镜"""
    if st.session_state.current_shot_id is None:
        return None
    return next((s for s in st.session_state.shot_list if s["shot_id"] == st.session_state.current_shot_id), None)

def update_current_shot(shot_data: Dict[str, Any]):
    """更新当前选中分镜"""
    for i, shot in enumerate(st.session_state.shot_list):
        if shot["shot_id"] == st.session_state.current_shot_id:
            st.session_state.shot_list[i] = shot_data
            break

def show_toast(message: str, message_type: str = "info"):
    """显示提示信息"""
    if message_type == "success":
        st.success(f"✅ {message}")
    elif message_type == "error":
        st.error(f"❌ {message}")
    else:
        st.info(f"ℹ️ {message}")


# ============================================================================
# 模块1：剧本解析与分镜编排页
# ============================================================================
def render_script_analysis_page():
    """剧本解析与分镜编排模块"""
    st.header("📖 剧本解析与分镜编排")
    
    # 上半区：剧本导入与解析
    st.subheader("剧本导入与解析", divider="blue")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.write("**上传剧本文件**")
        uploaded_file = st.file_uploader(
            "支持 .txt 和 .docx 格式",
            type=["txt", "docx"],
            key="script_upload"
        )
        if uploaded_file:
            st.session_state.current_project["script_content"] = uploaded_file.getvalue().decode("utf-8", errors="ignore")
            st.success("文件上传成功")
    
    with col2:
        st.write("**解析设置**")
        genre = st.selectbox(
            "选择题材",
            ["哥特超自然", "美式黑帮", "赛博朋克", "日常写实"],
            index=0,
            key="genre_select"
        )
        st.session_state.current_project["genre"] = genre
        
        target_market = st.selectbox(
            "目标市场",
            ["北美", "欧洲", "亚太", "全球"],
            index=0
        )
        st.session_state.current_project["target_market"] = target_market
        
        shot_granularity = st.radio(
            "镜头粒度",
            ["粗粒度(5-10个)", "中粒度(10-15个)", "细粒度(15-20个)"],
            index=1,
            horizontal=True
        )
        granularity_map = {"粗粒度(5-10个)": 8, "中粒度(10-15个)": 12, "细粒度(15-20个)": 18}
    
    # 剧本文本框
    st.write("**剧本原文**")
    script_content = st.text_area(
        "编辑或粘贴剧本内容",
        value=st.session_state.current_project.get("script_content", ""),
        height=200,
        key="script_content_area"
    )
    st.session_state.current_project["script_content"] = script_content
    
    # 拆解按钮
    col1, col2, col3 = st.columns([2, 1, 2])
    with col2:
        if st.button("🚀 一键智能拆解分镜", use_container_width=True, type="primary"):
            if script_content.strip():
                num_shots = granularity_map.get(shot_granularity, 12)
                st.session_state.shot_list = generate_mock_shots(script_content, num_shots)
                if st.session_state.shot_list:
                    st.session_state.current_shot_id = st.session_state.shot_list[0]["shot_id"]
                show_toast(f"已成功拆解为 {len(st.session_state.shot_list)} 个分镜", "success")
                st.rerun()
            else:
                show_toast("请先输入或上传剧本内容", "error")

    # 下半区：分镜卡片编排
    st.divider()
    st.subheader("分镜卡片编排", divider="blue")
    
    if not st.session_state.shot_list:
        st.info("💡 上传剧本后点击「一键智能拆解分镜」开始编排")
        return

    # 批量操作栏
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        if st.button("➕ 新增分镜", use_container_width=True):
            new_shot = {
                "shot_id": f"shot_{len(st.session_state.shot_list)+1:03d}",
                "shot_num": len(st.session_state.shot_list) + 1,
                "scene_desc": "新分镜",
                "characters": [],
                "prompt_cn": "",
                "prompt_en": "",
                "anchor_points": [],
                "assets": [],
                "is_final": False
            }
            st.session_state.shot_list.append(new_shot)
            st.rerun()

    with col2:
        if st.button("🔄 重新排序", use_container_width=True):
            st.session_state.shot_list = sorted(
                st.session_state.shot_list,
                key=lambda x: x["shot_num"]
            )
            st.rerun()

    with col3:
        if st.button("✨ 批量应用风格", use_container_width=True):
            st.session_state.show_style_panel = True

    # 分镜卡片网格
    st.write("**分镜列表**")
    
    # 响应式网格布局
    cols = st.columns(3)
    for idx, shot in enumerate(st.session_state.shot_list):
        col = cols[idx % 3]
        with col:
            # 构建卡片HTML
            is_selected = shot["shot_id"] == st.session_state.current_shot_id
            selected_class = "shot-card-selected" if is_selected else ""
            final_badge = '<span class="success-badge">✓ 定稿</span>' if shot["is_final"] else ""
            
            card_html = f"""
            <div class="shot-card {selected_class}">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
                    <strong>镜号 #{shot['shot_num']}</strong>
                    {final_badge}
                </div>
                <p style="margin: 8px 0; font-size: 12px; color: #aaa;">
                    {shot['scene_desc'][:30]}...
                </p>
                <p style="margin: 8px 0; font-size: 11px;">
                    👥 {', '.join(shot['characters']) if shot['characters'] else '无角色'}
                </p>
                <p style="margin: 8px 0; font-size: 11px; color: #7c6cf0;">
                    📷 {len(shot['assets'])} 个素材
                </p>
            </div>
            """
            st.markdown(card_html, unsafe_allow_html=True)
            
            # 按钮操作
            col1, col2 = st.columns(2)
            with col1:
                if st.button(f"✏️ 编辑", key=f"edit_{shot['shot_id']}", use_container_width=True):
                    st.session_state.current_shot_id = shot["shot_id"]
                    st.session_state.editing_shot = True
                    st.rerun()
            
            with col2:
                if st.button(f"🗑️ 删除", key=f"delete_{shot['shot_id']}", use_container_width=True):
                    st.session_state.confirm_delete = shot["shot_id"]
            
            # 选择卡片
            if st.button(f"📌 选中", key=f"select_{shot['shot_id']}", use_container_width=True):
                st.session_state.current_shot_id = shot["shot_id"]
                st.rerun()

    # 删除确认
    if "confirm_delete" in st.session_state and st.session_state.confirm_delete:
        st.warning(f"确定删除分镜？")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("确认删除", type="secondary"):
                st.session_state.shot_list = [
                    s for s in st.session_state.shot_list 
                    if s["shot_id"] != st.session_state.confirm_delete
                ]
                st.session_state.confirm_delete = None
                st.rerun()
        with col2:
            if st.button("取消"):
                st.session_state.confirm_delete = None
                st.rerun()

    # 分镜编辑抽屉
    if "editing_shot" in st.session_state and st.session_state.editing_shot:
        st.divider()
        st.subheader("编辑分镜")
        current_shot = get_current_shot()
        
        if current_shot:
            with st.expander("分镜详细信息", expanded=True):
                col1, col2 = st.columns(2)
                
                with col1:
                    scene_desc = st.text_input(
                        "场景描述",
                        value=current_shot["scene_desc"],
                        key="scene_desc_edit"
                    )
                
                with col2:
                    characters_input = st.text_input(
                        "角色列表（逗号分隔）",
                        value=", ".join(current_shot["characters"]),
                        key="characters_edit"
                    )
                
                prompt_cn = st.text_area(
                    "中文提示词",
                    value=current_shot["prompt_cn"],
                    height=100,
                    key="prompt_cn_edit"
                )
                
                prompt_en = st.text_area(
                    "英文提示词",
                    value=current_shot["prompt_en"],
                    height=100,
                    key="prompt_en_edit"
                )
                
                duration = st.number_input(
                    "预估时长（秒）",
                    value=5,
                    min_value=1,
                    max_value=60,
                    key="duration_edit"
                )
                
                # 保存编辑
                if st.button("💾 保存编辑", type="primary", use_container_width=True):
                    updated_shot = current_shot.copy()
                    updated_shot["scene_desc"] = scene_desc
                    updated_shot["characters"] = [c.strip() for c in characters_input.split(",") if c.strip()]
                    updated_shot["prompt_cn"] = prompt_cn
                    updated_shot["prompt_en"] = prompt_en
                    update_current_shot(updated_shot)
                    st.session_state.editing_shot = False
                    show_toast("分镜已更新", "success")
                    st.rerun()


# ============================================================================
# 模块2：一体化资产生成工作台
# ============================================================================
def render_generation_workspace():
    """一体化资产生成工作台模块"""
    st.header("🎨 一体化资产生成工作台")
    
    if not st.session_state.shot_list:
        st.info("💡 请先在「剧本解析」模块中拆解分镜")
        return
    
    # 三栏布局
    col_timeline, col_preview, col_params = st.columns([1, 2.5, 1.5])
    
    # 左栏：分镜时间轴
    with col_timeline:
        st.subheader("分镜时间轴")
        for shot in st.session_state.shot_list:
            is_current = shot["shot_id"] == st.session_state.current_shot_id
            
            badge = "✓" if shot["is_final"] else ""
            thumbnail_count = len(shot["assets"])
            
            if is_current:
                st.markdown(f"""
                <div style="background-color: #7c6cf0; padding: 10px; border-radius: 8px; margin-bottom: 8px; cursor: pointer;">
                    <strong>#{shot['shot_num']} {badge}</strong><br>
                    <small>{shot['scene_desc'][:20]}...</small><br>
                    <small style="color: #ddd;">📷 {thumbnail_count}</small>
                </div>
                """, unsafe_allow_html=True)
            else:
                if st.button(
                    f"#{shot['shot_num']} {badge}\n{shot['scene_desc'][:20]}...\n📷 {thumbnail_count}",
                    key=f"timeline_shot_{shot['shot_id']}",
                    use_container_width=True
                ):
                    st.session_state.current_shot_id = shot["shot_id"]
                    st.rerun()
    
    current_shot = get_current_shot()
    
    # 中栏：生成预览主区
    with col_preview:
        st.subheader("生成预览")
        
        if current_shot:
            st.write(f"**#️⃣ 镜号 {current_shot['shot_num']}**")
            st.caption(current_shot["scene_desc"])
            
            # 预览图
            if current_shot["assets"]:
                current_asset = current_shot["assets"][0]  # 显示最新的
                st.image(
                    current_asset["url"],
                    use_column_width=True,
                    caption=f"模型: {current_asset['model']} | Seed: {current_asset['seed']}"
                )
                
                # 多版本切换
                if len(current_shot["assets"]) > 1:
                    st.write("**版本切换**")
                    selected_version = st.radio(
                        "选择版本",
                        range(len(current_shot["assets"])),
                        format_func=lambda i: f"V{i+1} - {current_shot['assets'][i]['model']}",
                        horizontal=True,
                        key=f"version_select_{current_shot['shot_id']}"
                    )
                    selected_asset = current_shot["assets"][selected_version]
                    st.image(selected_asset["url"], use_column_width=True)
            else:
                st.image("https://via.placeholder.com/800x600?text=无生成结果", use_column_width=True)
            
            # 生成操作栏
            st.divider()
            st.write("**生成控制**")
            col1, col2 = st.columns([1, 1])
            
            with col1:
                model = st.selectbox(
                    "选择模型",
                    ["Midjourney", "VEO3", "即梦"],
                    key=f"model_select_{current_shot['shot_id']}"
                )
            
            with col2:
                version_num = st.number_input(
                    "版本数量",
                    value=1,
                    min_value=1,
                    max_value=5,
                    key=f"version_num_{current_shot['shot_id']}"
                )
            
            if st.button("🚀 生成素材", type="primary", use_container_width=True):
                with st.spinner("生成中..."):
                    import time
                    time.sleep(2)
                    
                    # 生成新素材
                    for i in range(int(version_num)):
                        new_asset = {
                            "asset_id": f"asset_{current_shot['shot_num']}_{len(current_shot['assets'])+1}",
                            "model": model,
                            "url": f"https://via.placeholder.com/800x600?text=Shot+{current_shot['shot_num']}+Generated",
                            "seed": random.randint(10000, 99999),
                            "created_at": datetime.now().isoformat(),
                            "is_final": False,
                            "params": {"quality": 0.85, "style_strength": 0.7, "shot_type": "中景"}
                        }
                        current_shot["assets"].insert(0, new_asset)
                    
                    update_current_shot(current_shot)
                    show_toast(f"已生成 {int(version_num)} 个版本", "success")
                    st.rerun()

    # 右栏：参数控制面板
    with col_params:
        st.subheader("参数控制")
        
        if current_shot:
            with st.expander("📝 提示词编辑", expanded=True):
                new_prompt_cn = st.text_area(
                    "中文提示词",
                    value=current_shot.get("prompt_cn", ""),
                    height=80,
                    key=f"param_prompt_cn_{current_shot['shot_id']}"
                )
                
                new_prompt_en = st.text_area(
                    "英文提示词",
                    value=current_shot.get("prompt_en", ""),
                    height=80,
                    key=f"param_prompt_en_{current_shot['shot_id']}"
                )
                
                if new_prompt_cn != current_shot.get("prompt_cn") or new_prompt_en != current_shot.get("prompt_en"):
                    if st.button("保存提示词", size="small", use_container_width=True):
                        current_shot["prompt_cn"] = new_prompt_cn
                        current_shot["prompt_en"] = new_prompt_en
                        update_current_shot(current_shot)
                        st.rerun()
            
            with st.expander("🎨 风格预设"):
                style_preset = st.selectbox(
                    "选择风格",
                    ["哥特暗黑", "美式黑帮", "赛博朋克", "日常写实", "自定义"],
                    key=f"style_preset_{current_shot['shot_id']}"
                )
                
                if st.button("应用风格", size="small", use_container_width=True):
                    show_toast(f"已应用风格: {style_preset}", "success")
            
            with st.expander("⚙️ 高级参数"):
                quality = st.slider(
                    "画质",
                    0.0, 1.0, 0.8,
                    step=0.1,
                    key=f"quality_slider_{current_shot['shot_id']}"
                )
                
                style_strength = st.slider(
                    "风格化强度",
                    0.0, 1.0, 0.6,
                    step=0.1,
                    key=f"style_strength_{current_shot['shot_id']}"
                )
                
                shot_type = st.radio(
                    "景别",
                    ["特写", "中景", "全景"],
                    horizontal=True,
                    key=f"shot_type_{current_shot['shot_id']}"
                )
                
                if st.button("应用参数", size="small", use_container_width=True):
                    show_toast("参数已应用", "success")


# ============================================================================
# 模块3：视线锚点控制台（简化版 - 无需画布库）
# ============================================================================
def render_anchor_points_console():
    """视线锚点控制台模块"""
    st.header("🎯 空间视线锚点控制台")
    
    if not st.session_state.shot_list:
        st.info("💡 请先在「剧本解析」模块中拆解分镜")
        return
    
    current_shot = get_current_shot()
    
    col_tools, col_canvas, col_params = st.columns([0.8, 2, 1.2])
    
    # 左栏：工具栏
    with col_tools:
        st.subheader("工具栏")
        
        tool_mode = st.radio(
            "选择工具",
            ["视线锚点", "动作方向", "删除工具"],
            key="tool_mode"
        )
        
        st.divider()
        
        disable_direct_gaze = st.checkbox(
            "禁止直视镜头",
            value=True,
            key="disable_direct_gaze"
        )
        
        st.divider()
        
        if st.button("🔄 重置为原图", use_container_width=True):
            if current_shot:
                current_shot["anchor_points"] = []
                update_current_shot(current_shot)
                show_toast("已重置", "success")
                st.rerun()
        
        if st.button("🗑️ 清空所有锚点", use_container_width=True):
            if current_shot:
                current_shot["anchor_points"] = []
                update_current_shot(current_shot)
                show_toast("锚点已清空", "success")
                st.rerun()
    
    # 中栏：画布区（简化版 - 用卡片展示）
    with col_canvas:
        st.subheader("可编辑画布区")
        
        if current_shot:
            # 显示当前分镜预览
            if current_shot["assets"]:
                st.image(
                    current_shot["assets"][0]["url"],
                    use_column_width=True,
                    caption="点击下方按钮在画布上添加锚点"
                )
            else:
                st.image(
                    "https://via.placeholder.com/800x600?text=画布预览",
                    use_column_width=True
                )
            
            # 模拟锚点操作
            st.write("**当前锚点**")
            anchor_points = current_shot.get("anchor_points", [])
            
            if anchor_points:
                for i, anchor in enumerate(anchor_points):
                    col1, col2, col3 = st.columns([2, 2, 1])
                    with col1:
                        st.text(f"🎯 {anchor.get('name', f'锚点{i+1}')} ({anchor.get('x', 0)}, {anchor.get('y', 0)})")
                    with col2:
                        st.text(f"时长: {anchor.get('duration', 2)}s | 强度: {anchor.get('intensity', 0.8)}")
                    with col3:
                        if st.button("删除", key=f"delete_anchor_{i}", use_container_width=True):
                            current_shot["anchor_points"].pop(i)
                            update_current_shot(current_shot)
                            st.rerun()
            else:
                st.caption("暂无锚点，点击下方「添加锚点」开始")
            
            # 添加锚点按钮
            if st.button("➕ 添加视线锚点", use_container_width=True):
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
    
    # 右栏：属性与生成
    with col_params:
        st.subheader("属性编辑")
        
        if current_shot and anchor_points:
            selected_anchor_idx = st.selectbox(
                "选择锚点编辑",
                range(len(anchor_points)),
                format_func=lambda i: anchor_points[i].get("name", f"锚点{i+1}"),
                key="anchor_select"
            )
            
            selected_anchor = anchor_points[selected_anchor_idx]
            
            anchor_name = st.text_input(
                "锚点名称",
                value=selected_anchor.get("name", ""),
                key="anchor_name_edit"
            )
            
            anchor_duration = st.slider(
                "停留时长（秒）",
                1, 10, selected_anchor.get("duration", 2),
                key="anchor_duration_edit"
            )
            
            anchor_intensity = st.slider(
                "视线强度",
                0.0, 1.0, selected_anchor.get("intensity", 0.8),
                step=0.1,
                key="anchor_intensity_edit"
            )
            
            # 保存锚点属性
            if st.button("💾 保存属性", type="primary", use_container_width=True):
                current_shot["anchor_points"][selected_anchor_idx] = {
                    "name": anchor_name,
                    "x": selected_anchor.get("x", 0),
                    "y": selected_anchor.get("y", 0),
                    "duration": anchor_duration,
                    "intensity": anchor_intensity,
                    "type": selected_anchor.get("type", "gaze")
                }
                update_current_shot(current_shot)
                show_toast("锚点属性已更新", "success")
                st.rerun()
        
        st.divider()
        
        # 应用生成
        if current_shot and anchor_points:
            st.write("**应用锚点生成**")
            
            if st.button("🚀 应用锚点并生成", type="primary", use_container_width=True):
                with st.spinner("应用锚点中..."):
                    import time
                    time.sleep(1.5)
                    
                    # 添加带锚点的新素材版本
                    new_asset = {
                        "asset_id": f"asset_anchor_{len(current_shot['assets'])+1}",
                        "model": "VEO3_with_anchors",
                        "url": f"https://via.placeholder.com/800x600?text=With+Anchor+Points",
                        "seed": random.randint(10000, 99999),
                        "created_at": datetime.now().isoformat(),
                        "is_final": False,
                        "params": {
                            "quality": 0.9,
                            "style_strength": 0.8,
                            "anchor_points": len(anchor_points),
                            "disable_direct_gaze": disable_direct_gaze
                        }
                    }
                    current_shot["assets"].insert(0, new_asset)
                    update_current_shot(current_shot)
                    show_toast("已应用锚点并生成新版本", "success")
                    st.rerun()
            
            # 批量应用
            if st.button("📢 一键应用到全部分镜", use_container_width=True):
                for shot in st.session_state.shot_list:
                    shot["anchor_points"] = current_shot["anchor_points"].copy()
                show_toast(f"已将锚点应用到所有 {len(st.session_state.shot_list)} 个分镜", "success")
                st.rerun()


# ============================================================================
# 模块4：资产管理中心
# ============================================================================
def render_asset_management():
    """资产管理中心模块"""
    st.header("📦 资产管理中心")
    
    if not st.session_state.shot_list:
        st.info("💡 请先在「剧本解析」模块中拆解分镜")
        return
    
    # 顶部筛选栏
    st.subheader("筛选与搜索", divider="blue")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        search_keyword = st.text_input("🔍 搜索（镜号/关键词）", placeholder="例：镜号 001")
    
    with col2:
        filter_type = st.selectbox(
            "筛选",
            ["全部素材", "仅定稿", "未定稿"],
            key="filter_type"
        )
    
    with col3:
        filter_model = st.selectbox(
            "模型筛选",
            ["全部", "Midjourney", "VEO3", "即梦"],
            key="filter_model"
        )
    
    with col4:
        sort_by = st.selectbox(
            "排序",
            ["按镜号升序", "按生成时间降序", "已定稿优先"],
            key="sort_by"
        )
    
    # 统计信息
    total_assets = sum(len(shot["assets"]) for shot in st.session_state.shot_list)
    final_shots = sum(1 for shot in st.session_state.shot_list if shot["is_final"])
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("总素材数", total_assets)
    with col2:
        st.metric("定稿分镜", final_shots)
    with col3:
        st.metric("未定稿分镜", len(st.session_state.shot_list) - final_shots)
    
    st.divider()
    
    # 抽屉式分镜分组
    st.subheader("素材库", divider="blue")
    
    for shot in st.session_state.shot_list:
        # 筛选逻辑
        if search_keyword.strip():
            if search_keyword.lower() not in shot["scene_desc"].lower() and \
               search_keyword != str(shot["shot_num"]):
                continue
        
        if filter_type == "仅定稿" and not shot["is_final"]:
            continue
        if filter_type == "未定稿" and shot["is_final"]:
            continue
        
        # 构建expander标题
        final_tag = "✅ 已定稿" if shot["is_final"] else "⏳ 编辑中"
        expander_title = f"#{shot['shot_num']} - {shot['scene_desc'][:30]}... ({len(shot['assets'])} 个素材) {final_tag}"
        
        with st.expander(expander_title, expanded=False):
            if not shot["assets"]:
                st.info("暂无素材")
                continue
            
            # 横向排列素材缩略图
            asset_cols = st.columns(min(4, len(shot["assets"])))
            
            for asset_idx, asset in enumerate(shot["assets"]):
                with asset_cols[asset_idx % 4]:
                    st.image(
                        asset["url"],
                        use_column_width=True,
                        caption=f"{asset['model']}\nSeed: {asset['seed']}"
                    )
                    
                    # 素材操作
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("★", key=f"mark_final_{shot['shot_id']}_{asset_idx}", use_container_width=True):
                            # 标记定稿
                            for a in shot["assets"]:
                                a["is_final"] = False
                            shot["assets"][asset_idx]["is_final"] = True
                            shot["is_final"] = True
                            update_current_shot(shot)
                            show_toast("已标记为定稿", "success")
                            st.rerun()
                    
                    with col2:
                        if st.button("🗑️", key=f"delete_asset_{shot['shot_id']}_{asset_idx}", use_container_width=True):
                            shot["assets"].pop(asset_idx)
                            update_current_shot(shot)
                            show_toast("素材已删除", "success")
                            st.rerun()
            
            # 素材详情面板
            st.divider()
            st.write("**素材详情**")
            
            selected_asset_idx = st.selectbox(
                "选择素材查看详情",
                range(len(shot["assets"])),
                format_func=lambda i: f"版本 {i+1} - {shot['assets'][i]['model']}",
                key=f"asset_detail_select_{shot['shot_id']}"
            )
            
            selected_asset = shot["assets"][selected_asset_idx]
            
            col1, col2 = st.columns(2)
            with col1:
                st.text_input("模型", value=selected_asset["model"], disabled=True)
                st.text_input("Seed", value=str(selected_asset["seed"]), disabled=True)
            
            with col2:
                st.text_input("生成时间", value=selected_asset["created_at"][:10], disabled=True)
                st.text_input("定稿状态", value="✓ 已定稿" if selected_asset.get("is_final") else "编辑中", disabled=True)
            
            st.write("**生成参数**")
            st.json(selected_asset.get("params", {}))
            
            # 详情操作
            col1, col2, col3 = st.columns(3)
            with col1:
                if st.button("📥 复用参数", use_container_width=True, key=f"reuse_{shot['shot_id']}"):
                    st.session_state.current_shot_id = shot["shot_id"]
                    st.session_state.current_page = "一体化生成工作台"
                    show_toast("已回填参数，请到生成工作台重新生成", "success")
                    st.rerun()
            
            with col2:
                if st.button("⬇️ 下载", use_container_width=True, key=f"download_{shot['shot_id']}"):
                    show_toast("下载链接已准备", "success")
            
            with col3:
                if st.button("🔄 重新生成", use_container_width=True, key=f"regen_{shot['shot_id']}"):
                    st.session_state.current_shot_id = shot["shot_id"]
                    st.session_state.current_page = "一体化生成工作台"
                    st.rerun()


# ============================================================================
# 主应用入口
# ============================================================================
def main():
    """主应用"""
    
    # 侧边栏导航
    with st.sidebar:
        st.image("https://via.placeholder.com/200x60?text=DramaCraft", use_column_width=True)
        
        st.markdown("## 🎬 DramaCraft 智能创作工作站")
        st.divider()
        
        # 项目选择
        st.write("**当前项目**")
        project_name = st.selectbox(
            "选择项目",
            st.session_state.projects,
            key="project_select"
        )
        
        if st.button("➕ 新建项目", use_container_width=True):
            new_project_name = st.text_input("输入项目名称", key="new_project_name")
            if new_project_name:
                st.session_state.projects.append(new_project_name)
                st.session_state.current_project["project_name"] = new_project_name
                st.rerun()
        
        st.divider()
        
        # 主导航菜单
        st.write("**主菜单**")
        pages = [
            "📖 剧本解析与分镜编排",
            "🎨 一体化生成工作台",
            "🎯 视线锚点控制台",
            "📦 资产管理中心"
        ]
        
        selected_page = st.radio(
            "选择模块",
            pages,
            key="page_radio",
            label_visibility="collapsed"
        )
        
        # 更新当前页面
        page_map = {
            "📖 剧本解析与分镜编排": "剧本解析",
            "🎨 一体化生成工作台": "一体化生成工作台",
            "🎯 视线锚点控制台": "视线锚点",
            "📦 资产管理中心": "资产管理"
        }
        st.session_state.current_page = page_map[selected_page]
        
        st.divider()
        
        # 底部信息
        st.write("**项目统计**")
        if st.session_state.shot_list:
            col1, col2 = st.columns(2)
            with col1:
                st.metric("分镜数", len(st.session_state.shot_list))
            with col2:
                final_count = sum(1 for s in st.session_state.shot_list if s["is_final"])
                st.metric("已定稿", final_count)
        
        st.divider()
        
        if st.button("⚙️ 设置", use_container_width=True):
            st.info("设置功能开发中...")
        
        if st.button("❓ 帮助", use_container_width=True):
            st.info("📚 使用帮助：按照模块顺序从上到下操作，每个模块都会生成数据供下一个模块使用。")
    
    # 主内容区
    if st.session_state.current_page == "剧本解析":
        render_script_analysis_page()
    elif st.session_state.current_page == "一体化生成工作台":
        render_generation_workspace()
    elif st.session_state.current_page == "视线锚点":
        render_anchor_points_console()
    elif st.session_state.current_page == "资产管理":
        render_asset_management()

if __name__ == "__main__":
    main()
