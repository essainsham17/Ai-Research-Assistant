import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults
from typing import TypedDict,List
from langgraph.graph import StateGraph,END
import streamlit as st

# ------------LOAD KEYS--------------------
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
print("TAVILY KEY:", TAVILY_API_KEY[:8] if TAVILY_API_KEY else "NONE")

llm=ChatGroq(
    model='llama-3.3-70b-versatile',
    temperature=0.3,
    api_key=GROQ_API_KEY
)


search_tool=TavilySearchResults(
    max_results=3,
    api_key=TAVILY_API_KEY
)

# -----------STATE--------------------------

class ResearchState(TypedDict):
    topic: str
    sub_questions: List[str]
    search_result: List[str]
    final_report:str

# -----------AGENTS---------------------------

def planner_agent(state):
    print("🧠 planner is thinking")

    prompt=f""" you are a research planner. given the topic: {state['topic']}
    generate exacly 3 sub-questions that together give comprehensive understanding of this topic.
    return only a numbered list and nothing else. like this:
    1. question one
    2. question two
    3. question three"""

    response=llm.invoke(prompt)

    raw_text=response.content

    lines=raw_text.strip().split('\n')
    
    questions=[]
    for line in lines:
        line=line.strip()
        question=line.split('. ',1)[1]
        questions.append(question)
    for q in questions:
        print(repr(q))
    return {'sub_questions':questions}

def researcher_agent(state):
    print("researcher is searching")
    all_results=[]
    for i,question in enumerate(state['sub_questions']):
        print(f"searching question {i+1}: {question[:50]}")
        
        results= search_tool.invoke(question)
        
        combined = f"QUESTION: {question}"
        

        for result in results:
            combined += f"SOURCE URL: {result['url']}"
            combined += f"CONTENT: {result['content']}"
        all_results.append(combined)
    return {'search_result':all_results}

def writer_agent(state):
    print('writer is creating a report')

    research_context='\\n\\n'.join(state['search_result'])

    prompt=f""" You are an expert research writer.
    TOPIC: {state['topic']},
    write a comprehensive, well structured report with:
    1. excecutive summary of maximum 2-3 sentences
    2. clearly labelled sections matching the sub-questions
    3. key takeaways at the end
    4. keep it factual and professional
    research findings: {research_context}"""

    response=llm.invoke(prompt)

    print('report written')
    print('FINAL REPORT GENERATED IS',response.content)
    return {'final_report':response.content}

# ------------------BUILD LANGRAPH---------------------

def build_graph():
    graph=StateGraph(ResearchState)
    graph.add_node('Planner',planner_agent)
    graph.add_node('Researcher',researcher_agent)
    graph.add_node('Writer',writer_agent)

    graph.set_entry_point('Planner')
    graph.add_edge('Planner','Researcher')
    graph.add_edge('Researcher','Writer')
    graph.add_edge('Writer',END)

    return graph.compile()




# -----------------------STREAMLIT UI----------------------
st.set_page_config(
    page_title='AI RESEARCH ASSISTANT',
    page_icon= "🔬",
    layout='wide'
)

st.title('Multi-Agent AI research assistant')
st.caption('Powered by LangGraph · Groq · Llama 3.3 · Tavily')

topic =st.text_input(
    "Enter A Search Topic:",
    placeholder='eg: how is quantum computing affecting cryptography?'
)
if st.button("Generate Report") and topic:
    with st.status("Running Research Pipeline......", expanded=True) as status:
        st.write('Planner Breaking down your topic.....')
        app=build_graph()
        result=app.invoke({
            'topic':topic,
            'sub_questions':[],
            'search_result':[],
            'final_report':''
        })
        st.write('Researcher searching the web')
        st.write('Writer composing your report')
        status.update(label='report ready', state='complete')

    st.subheader('sub questions explored:')
    for i, q in enumerate(result['sub_questions']):
        st.markdown(f'**{i+1}**.** {q}**')
    st.divider()
    st.divider()
    st.subheader('report written')
    st.markdown(result['final_report'])