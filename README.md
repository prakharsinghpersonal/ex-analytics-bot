# Employee Experience (EX) Analytics Bot

An AI-powered dashboard for analyzing employee survey data with sentiment analysis, theme extraction, and conversational data querying.

## Features

- **Analytics Dashboard**: High-level overview of employee sentiment and key themes
- **Chat Interface**: Natural language queries about survey data
- **Sentiment Analysis**: AI-powered theme extraction from comments
- **Team Insights**: Department-specific analytics and visualizations
- **Interactive Charts**: Plotly-powered data visualizations

## How to Set Up

### Install Requirements:
```bash
pip install -r requirements_p2.txt
```

### Set API Keys:
1. Create a `.env` file
2. Add your `OPENAI_API_KEY=sk-...` to the `.env` file

### Prepare Data:
1. Run `python setup_project2.py` (creates `employee_surveys.csv`)

### Run the App:
```bash
streamlit run app_project2.py
```

## How to Perform User Research

**Goal:** Understand if this tool helps HRBPs and Managers access people data and make faster decisions.

**User Personas:**

- **HRBP:** Needs to see high-level trends across the whole company.
- **Team Leader (e.g., Engineering Manager):** Only cares about their own team's data.
- **Data Analyst:** Wants to ask complex, specific questions.

**User Testing Sessions (Journey Mapping):**

Give each persona a specific task:

- **HRBP Task:** "What are the top 3 problems across the company?" (Tests the "Analytics Dashboard").
- **Team Leader Task:** "What is the average manager rating for the Engineering team?" (Tests the "Chat with Data" feature).

**Observe & Document:** How long does it take them to find the answer? Do they use the right tool (Dashboard vs. Chat)?

**Gather Feedback:**

- **Qualitative:** "What information was missing that you expected to see?" "How would this fit into your weekly workflow?"

**Synthesize & Iterate:**

- **Insight:** "Both the HRBP and Team Leader said, 'This is great for what is wrong, but it doesn't help me with what to do next'."
- **Actionable Improvement:** "Prioritize and build a new 'Suggested Actions' feature. For example, if 'burnout' is a negative theme, the AI suggests 'Consider a 'no-meetings-Friday' or 'Review team workload'.'"
- **Validation:** "In a follow-up test, this new 'Suggested Actions' feature was rated by users as the most valuable part of the tool."

## Technical Implementation

- **Streamlit**: Web interface with multiple pages
- **Pandas**: Data manipulation and analysis
- **Plotly**: Interactive data visualizations
- **LangChain**: AI agent for conversational data queries
- **OpenAI GPT-4**: Language model for sentiment analysis and theme extraction
