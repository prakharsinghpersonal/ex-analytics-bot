import streamlit as st
import pandas as pd
import plotly.express as px
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_experimental.agents.agent_toolkits import create_pandas_dataframe_agent
from langchain.prompts import PromptTemplate

# --- 1. Load Environment & Data ---
load_dotenv()
CSV_PATH = 'employee_surveys.csv'

# Initialize LLM
llm = ChatOpenAI(model="gpt-4o", temperature=0)

# Load data
@st.cache_data
def load_data():
    try:
        df = pd.read_csv(CSV_PATH)
        return df
    except FileNotFoundError:
        return None

df = load_data()
if df is None:
    st.error("Error: employee_surveys.csv not found.")
    st.info("Please run `python setup_project2.py` from your terminal first.")
    st.stop()

# --- 2. Define App Pages ---
st.set_page_config(page_title="EX Analytics Bot", layout="wide")
st.title("Employee Experience (EX) Analytics Bot 📊")

page = st.sidebar.radio("Select a View", ["Analytics Dashboard", "Chat with Data"])

# --- 3. Page 1: Analytics Dashboard ---
if page == "Analytics Dashboard":
    st.header("Analytics Dashboard")
    st.info("This dashboard provides a high-level overview of employee sentiment and key themes from the latest survey.")
    
    # Combine all comments for a general analysis
    all_comments = " ".join(df['comment'].dropna())
    
    # Use a prompt to get themes and sentiment
    dashboard_prompt_template = """
    You are an expert HR analyst. Analyze the following collection of employee survey comments.
    Provide two lists:
    1.  The top 3-5 positive themes.
    2.  The top 3-5 negative themes.
    
    Also, provide an overall sentiment score from 0 (very negative) to 100 (very positive).
    
    Format your response *only* as a valid JSON object with keys: "positive_themes" (list of strings), "negative_themes" (list of strings), and "overall_sentiment" (integer).
    
    Comments:
    {comments}
    """
    
    dashboard_prompt = PromptTemplate.from_template(dashboard_prompt_template)
    analysis_chain = dashboard_prompt | llm
    
    with st.spinner("Analyzing all 100 comments..."):
        try:
            # We use a simple .invoke() and parse the JSON-like string
            response_str = analysis_chain.invoke({"comments": all_comments}).content
            # Clean the response string to be valid JSON
            import json
            response_json = json.loads(response_str.strip('```json\n').strip('```'))
            
            sentiment = response_json['overall_sentiment']
            positive_themes = response_json['positive_themes']
            negative_themes = response_json['negative_themes']
            
            # Display Metrics
            st.metric("Overall Sentiment Score", f"{sentiment}/100", delta=f"{sentiment - 50}")
            
            col1, col2 = st.columns(2)
            with col1:
                st.subheader("👍 Positive Themes")
                for theme in positive_themes:
                    st.success(f"- {theme}")
                    
            with col2:
                st.subheader("👎 Negative Themes")
                for theme in negative_themes:
                    st.warning(f"- {theme}")
            
            st.markdown("---")
            
            # Display Charts
            st.subheader("Ratings by Team")
            
            # Group by team and calculate mean ratings
            team_ratings = df.groupby('team')[['manager_rating', 'work_life_balance_rating']].mean().reset_index()
            
            fig1 = px.bar(team_ratings, x='team', y='manager_rating', title='Average Manager Rating by Team', color='team')
            st.plotly_chart(fig1, use_container_width=True)
            
            fig2 = px.bar(team_ratings, x='team', y='work_life_balance_rating', title='Average Work-Life Balance by Team', color='team')
            st.plotly_chart(fig2, use_container_width=True)

        except Exception as e:
            st.error("Failed to analyze comments. The LLM response might be malformed.")
            st.exception(e)

# --- 4. Page 2: Chat with Data ---
elif page == "Chat with Data":
    st.header("Chat with Your Data")
    st.info("Ask specific questions about the survey data (e.g., 'What is the average manager rating for the Engineering team?' or 'How many comments mentioned burnout?')")
    
    # Initialize the Pandas Agent
    @st.cache_resource
    def get_pandas_agent():
        return create_pandas_dataframe_agent(
            llm=llm,
            df=df,
            agent_type="openai-tools",
            verbose=True,
            allow_dangerous_code=True # Required for agent to execute pandas code
        )
    
    agent = get_pandas_agent()

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat messages from history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Accept user input
    if prompt := st.chat_input("Ask a question about the survey data..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        # Display user message in chat message container
        with st.chat_message("user"):
            st.markdown(prompt)

        # Get assistant response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    response = agent.invoke(prompt)
                    response_content = response['output']
                except Exception as e:
                    response_content = f"Sorry, I encountered an error: {e}"
                
                st.markdown(response_content)
                # Add assistant response to chat history
                st.session_state.messages.append({"role": "assistant", "content": response_content})
