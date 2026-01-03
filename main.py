from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
# from dotenv import load_dotenv
import os
import streamlit as st


# load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')


st.title("_AI 시인_ :sunglasses:")
# st.title("_Streamlit_ is :blue[cool] :sunglasses:")

title = st.text_input("시의 주제를 입력해 주세요", "겨울 캠핑")
st.write("시의 주제 : ", title)



llm = init_chat_model("gpt-4o-mini" , api_key = api_key)

if st.button("생성", type="primary"):
  with st.spinner("시를 생성중입니다.", show_time=True):
    # 프롬프트 템플릿 사용
    prompt = ChatPromptTemplate.from_messages([
      ("system" , "너는 시인이야"),
      ("user" , "{input}")
    ])

    # chain = prompt | llm
    # result = chain.invoke({"input" : "안녕하세요"})

    # 문자열 출력 파서 
    output_parser = StrOutputParser()
    
    #LLM 체인 구성
    chain = prompt | llm | output_parser
    result = chain.invoke({'input':f"{title}에 대한 시를 50자로 만들어줘"})
    st.write(result)



    
    



# result = llm.invoke("hello")

    #프롬프트 템플릿 사용
    # prompt = ChatPromptTemplate.from_messages([
    #   ("system" , "너는 시인이야"),
    #   ("user" , "{input}")
    # ])

    # chain = prompt | llm
    # result = chain.invoke({"input" : "안녕하세요"})

    # print(result)

    # # 문자열 출력 파서 
    # output_parser = StrOutputParser()

    #    #LLM 체인 구성
    # chain = prompt | llm | output_parser
    # result = chain.invoke({'input':'소주한잔으로 50자 시 만들어줘'})
    # print(result)




# print(type(result))

# print(result.content)