# 文件名：main.py
import streamlit as st
from openai import OpenAI
import level1  # 导入你的第一关模块
import level2  # 导入你的第二关模块

# ==========================================
# 1. 核心配置与全局 AI 初始化
# ==========================================
st.set_page_config(page_title="数思闯关岛", page_icon="🏝️", layout="centered")

# 【架构师技巧】把 AI 客户端存入 session_state，这样子文件也能随便用，不用重复登录！
if "client" not in st.session_state:
    st.session_state.client = OpenAI(
        api_key="sk-ixuhtdeuytisdwcfeedtqvlgaezvhbnbohfcrwdtpfvriqgl", # 你的Key
        base_url="https://api.siliconflow.cn/v1"
    )
    # 全局使用最聪明的推理大脑
    st.session_state.MODEL_NAME = "Pro/deepseek-ai/DeepSeek-V3.2"

# ==========================================
# 2. 状态管理 (路由与记忆)
# ==========================================
if "current_page" not in st.session_state:
    st.session_state.current_page = "map"
if "unlocked_levels" not in st.session_state:
    st.session_state.unlocked_levels = [1]

def go_to_page(page_name):
    st.session_state.current_page = page_name

# ==========================================
# 3. 页面呈现：🗺️ 冒险地图
# ==========================================
def show_map():
    st.title("🗺️ 数思闯关岛 - 冒险地图")
    st.markdown("欢迎来到魔法烘焙岛！请选择你要挑战的关卡：")
    
    st.write("---")
    st.subheader("🌲 第一关：迷雾森林 (寻找线索)")
    st.button("⚔️ 进入第一关", on_click=go_to_page, args=("level1",), key="btn_lv1")
    
    st.write("---")
    st.subheader("🔯 第二关：魔法阵试炼 (图形操作)")
    if 2 in st.session_state.unlocked_levels:
        st.button("⚔️ 进入第二关", on_click=go_to_page, args=("level2",), key="btn_lv2")
    else:
        st.button("🔒 未解锁（请先通关第一关）", disabled=True, key="btn_lv2_locked")

# ==========================================
# 4. 交通警察 (路由控制器)
# ==========================================
if st.session_state.current_page == "map":
    show_map()
elif st.session_state.current_page == "level1":
    level1.show_level1() # 呼叫 level1 文件里的函数
elif st.session_state.current_page == "level2":
    level2.show_level2() # 呼叫 level2 文件里的函数