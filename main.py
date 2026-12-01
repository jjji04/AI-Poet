import os
import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

st.title("인공지능 시인")

subject = st.text_input("시의 주제를 입력해주세요.")
st.write("시의 주제 : " + subject)

if st.button("시 작성"):
    if not subject.strip():
        st.warning("시의 주제를 입력해주세요.")
    elif not os.getenv("OPENAI_API_KEY"):
        st.error("API 키를 설정해주세요.")
    else:
        with st.spinner("시 작성중 ..."):
            chat_model = ChatOpenAI(model="gpt-4o-mini")
            result = chat_model.invoke(subject + "에 대한 시를 써줘")
            st.write(result.content)
