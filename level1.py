# 文件名：level1.py
import streamlit as st

def nav_to(page):
    st.session_state.current_page = page

def show_level1():
    # 隔离第一关的聊天记忆
    if "messages_level1" not in st.session_state:
        st.session_state.messages_level1 = [{"role": "assistant", "content": "你好，探险家！我是数学小教练。找准线索是我们通关的第一步。仔细读题，把你找到的关键数字告诉我吧！"}]

    if st.button("⬅️ 返回地图", key="back_map_1"):
        nav_to("map")
        st.rerun()
        
    st.title("🌲 第一关：迷雾森林")
    st.info("**岛主任务：** 两块黄油，A 重 0.5 千克，B 重 0.45 千克。谁更重呢？\n\n**教练提示**：我们要比较的两个关键数字是什么？它们的单位一样吗？")

    # 渲染历史聊天记录
    for msg in st.session_state.messages_level1:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # 聊天交互与 AI 逻辑
    if prompt := st.chat_input("说出你的数学思路..."):
        st.chat_message("user").markdown(prompt)
        st.session_state.messages_level1.append({"role": "user", "content": prompt})

        # 注入“特级教师”的提示词
        sys_prompt = """
        你是一个苏格拉底式的老师。引导启发你的学生学会知识，绝对不会自言自语，而是通过对话交互式，一步一步带着他得到真理。当然，如果这个学生已经会了的话，就让他再总结一遍这个知识就好了。任务：引导学生比较0.5和0.45的大小。
        在回答时，如果需要用到分数，你不可以写分数的符号表现形式；只可以写分数的文字表现形式。
        判断学生是否已经会了这个知识点，如果会了要输出【通关成功】（加在末尾。）
        """
        
        ai_messages = [{"role": "system", "content": sys_prompt}] + st.session_state.messages_level1
        
        with st.chat_message("assistant"):
            placeholder = st.empty()
            full_response = ""
            
            with st.spinner("🧙‍♂️ 导师正在推演你的思路..."):
                # 从全局状态里拿取客户端和模型名，并设定 0.9 高智商温度！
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
            st.session_state.messages_level1.append({"role": "assistant", "content": display_text})
            
            # 解锁第二关
            if 2 not in st.session_state.unlocked_levels:
                st.session_state.unlocked_levels.append(2)
            st.balloons()
            st.success("🎉 恭喜通关！下一关的传送门已开启！")
            st.button("🌟 前往第二关", on_click=nav_to, args=("level2",), type="primary")
        else:
            placeholder.markdown(clean_response)
            st.session_state.messages_level1.append({"role": "assistant", "content": clean_response})