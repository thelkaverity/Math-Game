# 文件名：level2.py
import streamlit as st
import streamlit.components.v1 as components

def nav_to(page):
    st.session_state.current_page = page

# 互动图形组件
def interactive_magic_grid(title, color="#9C27B0", key_id="grid1"):
    html_code = f"""
    <div style="font-family: sans-serif; text-align: center;">
        <div style="margin-bottom: 8px; color: #555; font-weight: bold; font-size: 16px;">
            {title} <br>
            <span style="font-size: 14px; font-weight: normal;">已涂色: </span>
            <span id="count_{key_id}" style="color: {color}; font-size: 20px; font-weight: bold;">0</span>
            <span style="font-size: 14px; font-weight: normal;"> / 100</span>
        </div>
        <div style="display: grid; grid-template-columns: repeat(10, 20px); gap: 2px; justify-content: center;" id="{key_id}"></div>
        <button onclick="clearGrid('{key_id}')" style="margin-top: 15px; padding: 6px 15px; cursor: pointer; border: 1px solid #ccc; border-radius: 20px; background: #fff; font-size: 12px; transition: 0.2s;">🧹 清除重涂</button>
    </div>
    <script>
        const grid = document.getElementById('{key_id}');
        const countSpan = document.getElementById('count_{key_id}');
        let count = 0;
        for (let i = 0; i < 100; i++) {{
            let cell = document.createElement('div');
            cell.style.width = '20px'; cell.style.height = '20px';
            cell.style.backgroundColor = '#E0E0E0'; cell.style.borderRadius = '3px';
            cell.style.cursor = 'pointer'; cell.dataset.colored = 'false';
            cell.onclick = function() {{
                if (this.dataset.colored === 'false') {{
                    this.style.backgroundColor = '{color}'; this.dataset.colored = 'true'; count++;
                }} else {{
                    this.style.backgroundColor = '#E0E0E0'; this.dataset.colored = 'false'; count--;
                }}
                countSpan.innerText = count;
            }};
            grid.appendChild(cell);
        }}
        function clearGrid(id) {{
            const cells = document.getElementById(id).children;
            for(let cell of cells) {{ cell.style.backgroundColor = '#E0E0E0'; cell.dataset.colored = 'false'; }}
            count = 0; countSpan.innerText = count;
        }}
    </script>
    """
    components.html(html_code, height=350)

def show_level2():
    if "messages_level2" not in st.session_state:
        st.session_state.messages_level2 = [{"role": "assistant", "content": "欢迎来到第二关！如果要表示 0.5 和 0.45，它们分别需要在百格图里涂黑多少个格子呢？请点按下方魔法阵！"}]

    if st.button("⬅️ 返回地图", key="back_map_2"):
        nav_to("map")
        st.rerun()
        
    st.title("🔯 第二关：魔法阵试炼")
    
    col1, col2 = st.columns(2)
    with col1:
        interactive_magic_grid("图A：0.5 的魔法阵", color="#9C27B0", key_id="grid_A") 
    with col2:
        interactive_magic_grid("图B：0.45 的魔法阵", color="#FF9800", key_id="grid_B")

    for msg in st.session_state.messages_level2:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("说出你的图形思路..."):
        st.chat_message("user").markdown(prompt)
        st.session_state.messages_level2.append({"role": "user", "content": prompt})

        sys_prompt = """
        # 你是一个苏格拉底式的老师。引导启发你的学生学会知识，绝对不会自言自语，而是通过对话交互式，一步一步带着他得到真理。当然，如果这个学生已经会了的话，就让他再总结一遍这个知识就好了。任务：引导学生0.5和0.45在百格图中分别占据50格和45格。
        在回答时，如果需要用到分数，你不可以写分数的符号表现形式；只可以写分数的文字表现形式。
        判断学生是否已经会了这个知识点，如果会了要输出【通关成功】（加在末尾。）
        """
        
        ai_messages = [{"role": "system", "content": sys_prompt}] + st.session_state.messages_level2
        
        with st.chat_message("assistant"):
            placeholder = st.empty()
            full_response = ""
            with st.spinner("🧙‍♂️ 法师施法中..."):
                # 同样使用全局 R1 大脑和 0.9 的高智商温度！
                resp = st.session_state.client.chat.completions.create(
                    model=st.session_state.MODEL_NAME, 
                    messages=ai_messages, 
                    temperature=0.9, 
                    stream=True
                )
                for chunk in resp:
                    if chunk.choices and len(chunk.choices) > 0 and chunk.choices[0].delta.content:
                        full_response += chunk.choices[0].delta.content
                        placeholder.markdown(full_response + "▌")

        clean_response = full_response.strip()
        
        if "【通关成功】" in clean_response:
            display_text = clean_response.replace("【通关成功】", "").strip()
            placeholder.markdown(display_text)
            st.session_state.messages_level2.append({"role": "assistant", "content": display_text})
            
            st.snow()
            st.success("🎉 太不可思议了！你通过图形揭开了小数的伪装！")
            st.button("🏆 返回地图", on_click=nav_to, args=("map",), type="primary")
        else:
            placeholder.markdown(clean_response)
            st.session_state.messages_level2.append({"role": "assistant", "content": clean_response})