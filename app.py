"""
Graph Visualizer 2.0 - Streamlit Web UI
A beautiful web interface for the multi-agent data analysis system.
"""
import streamlit as st
import pandas as pd
import base64
import json
import plotly.express as px
import plotly.graph_objects as go
from state import create_empty_state
from graph import create_graph_workflow
import traceback

# Page configuration
st.set_page_config(
    page_title="Agentic Data Analyst - Epic Lanka PVT LTD",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        padding: 1rem 0;
    }
    .stButton>button {
        width: 100%;
        background-color: #667eea;
        color: white;
        font-weight: bold;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        border: none;
    }
    .stButton>button:hover {
        background-color: #764ba2;
    }
    .upload-box {
        border: 2px dashed #667eea;
        border-radius: 10px;
        padding: 2rem;
        text-align: center;
        background-color: #f8f9fa;
    }
    .info-box {
        background-color: #e7f3ff;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #d4edda;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
    .error-box {
        background-color: #f8d7da;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #dc3545;
        margin: 1rem 0;
    }
    
    /* Chat-like interface styles */
    .user-message {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .ai-message {
        background-color: #ffffff;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        border: 1px solid #e0e0e0;
    }
    
    /* Make main content scrollable */
    .main .block-container {
        padding-bottom: 150px !important;
    }
    
    /* User message - blended with background */
    .user-message {
        background-color: transparent !important;
        color: #e0e0e0 !important;
        padding: 1rem 0 !important;
        margin: 1rem 0 !important;
        border-left: 3px solid #667eea !important;
        padding-left: 1rem !important;
    }
    
    .user-message p {
        color: #e0e0e0 !important;
        margin: 0 !important;
    }
    
    /* AI message - blended with background */
    .ai-message {
        background-color: transparent !important;
        color: #ffffff !important;
        padding: 1rem 0 !important;
        margin: 1rem 0 !important;
        border-left: 3px solid #764ba2 !important;
        padding-left: 1rem !important;
    }
    
    .ai-message p, .ai-message strong, .ai-message li {
        color: #ffffff !important;
    }
    
    /* Better table styling for technical details */
    .ai-message table {
        border-collapse: collapse !important;
        width: 100% !important;
        margin: 1rem 0 !important;
        background-color: #1a1a1a !important;
    }
    
    .ai-message table th {
        background-color: #667eea !important;
        color: white !important;
        padding: 0.75rem !important;
        text-align: left !important;
        font-weight: bold !important;
        border: 1px solid #444 !important;
    }
    
    .ai-message table td {
        padding: 0.6rem !important;
        border: 1px solid #444 !important;
        color: #e0e0e0 !important;
    }
    
    .ai-message table tr:nth-child(even) {
        background-color: #252525 !important;
    }
    
    .ai-message table tr:hover {
        background-color: #2d2d2d !important;
    }
    
    /* Code blocks in messages */
    .ai-message pre {
        background-color: #1a1a1a !important;
        border: 1px solid #444 !important;
        border-radius: 5px !important;
        padding: 1rem !important;
        overflow-x: auto !important;
        color: #e0e0e0 !important;
    }
    
    .ai-message code {
        background-color: #2d2d2d !important;
        color: #f8f8f2 !important;
        padding: 0.2rem 0.4rem !important;
        border-radius: 3px !important;
        font-family: 'Courier New', monospace !important;
    }
    
    /* Thinking indicator */
    .thinking-indicator {
        background-color: transparent !important;
        color: #aaaaaa !important;
        padding: 0.8rem 0 !important;
        margin: 0.5rem 0 !important;
        border-left: 3px solid #667eea !important;
        padding-left: 1rem !important;
        font-style: italic !important;
        animation: pulse 1.5s ease-in-out infinite !important;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 0.6; }
        50% { opacity: 1; }
    }
    
    .node-status {
        display: inline-block;
        padding: 0.2rem 0.6rem;
        background-color: #667eea;
        border-radius: 12px;
        font-size: 0.85rem;
        margin-left: 0.5rem;
    }
    
    /* Conversation container */
    .conversation-container {
        background-color: transparent !important;
    }
    
    /* Text area styling */
    .stTextArea textarea {
        border-radius: 20px !important;
        padding: 1rem 1.5rem !important;
        font-size: 1rem !important;
        min-height: 80px !important;
        color: #333333 !important;
        background-color: #f9f9f9 !important;
        border: 2px solid #e0e0e0 !important;
    }
    
    .stTextArea textarea:focus {
        border-color: #667eea !important;
        background-color: #ffffff !important;
        box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.1) !important;
    }
    
    /* Send button styling */
    .stButton>button[kind="primary"] {
        background-color: #667eea !important;
        border-radius: 10px !important;
        padding: 0.5rem 2rem !important;
        font-size: 1rem !important;
        height: 45px !important;
    }
    
    .stButton>button[kind="primary"]:hover {
        background-color: #5568d3 !important;
        box-shadow: 0 2px 8px rgba(102, 126, 234, 0.3) !important;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'workflow' not in st.session_state:
    st.session_state.workflow = None
if 'dataset' not in st.session_state:
    st.session_state.dataset = None
if 'history' not in st.session_state:
    st.session_state.history = []
if 'processing' not in st.session_state:
    st.session_state.processing = False
if 'current_node' not in st.session_state:
    st.session_state.current_node = ""
if 'pending_query' not in st.session_state:
    st.session_state.pending_query = None
if 'chart_counter' not in st.session_state:
    st.session_state.chart_counter = 0
if 'current_insight' not in st.session_state:
    st.session_state.current_insight = None
if 'current_viz' not in st.session_state:
    st.session_state.current_viz = None


def init_workflow():
    """Initialize the LangGraph workflow"""
    if st.session_state.workflow is None:
        with st.spinner("🔧 Initializing AI workflow..."):
            try:
                st.session_state.workflow = create_graph_workflow()
                return True
            except Exception as e:
                st.error(f"❌ Failed to initialize workflow: {str(e)}")
                with st.expander("Show error details"):
                    st.code(traceback.format_exc())
                return False
    return True


def display_base64_image(base64_str):
    """Display a base64 encoded image (deprecated - kept for backwards compatibility)"""
    if base64_str:
        # Remove data URL prefix if present
        if base64_str.startswith("data:image"):
            base64_str = base64_str.split(",")[1]
        
        image_data = base64.b64decode(base64_str)
        st.image(image_data, width='stretch')


def render_visualization(viz_config_str: str):
    """
    Renders an interactive Plotly visualization based on the configuration.
    
    Args:
        viz_config_str: JSON string containing visualization configuration
    """
    try:
        config = json.loads(viz_config_str)
        
        if "error" in config:
            st.error(f"❌ Visualization error: {config['error']}")
            return
        
        chart_type = config.get("chart_type")
        data = pd.DataFrame(config.get("data", []))
        
        if data.empty:
            st.warning("⚠️ No data to visualize")
            return
        
        # Route to appropriate chart function
        if chart_type == "bar":
            render_bar_chart(data, config)
        elif chart_type == "line":
            render_line_chart(data, config)
        elif chart_type == "scatter":
            render_scatter_chart(data, config)
        elif chart_type == "histogram":
            render_histogram(data, config)
        elif chart_type == "pie":
            render_pie_chart(data, config)
        elif chart_type == "box":
            render_box_plot(data, config)
        elif chart_type == "heatmap":
            render_heatmap(data, config)
        else:
            st.error(f"❌ Unknown chart type: {chart_type}")
            
    except json.JSONDecodeError as e:
        st.error(f"❌ Failed to parse visualization config: {e}")
    except Exception as e:
        st.error(f"❌ Visualization rendering error: {e}")
        with st.expander("Show error details"):
            st.code(traceback.format_exc())


def render_bar_chart(data: pd.DataFrame, config: dict):
    """Renders an interactive bar chart"""
    x_col = config.get("x_column")
    y_col = config.get("y_column")
    title = config.get("title", "Bar Chart")
    
    fig = px.bar(
        data,
        x=x_col,
        y=y_col,
        title=f"<b>{title}</b>",
        color=y_col,
        color_continuous_scale="Viridis"
    )
    fig.update_layout(
        xaxis_title=x_col,
        yaxis_title=y_col,
        hovermode='x unified',
        title_font_size=18
    )
    st.session_state.chart_counter += 1
    st.plotly_chart(fig, key=f"bar_{st.session_state.chart_counter}")


def render_line_chart(data: pd.DataFrame, config: dict):
    """Renders an interactive line chart"""
    x_col = config.get("x_column")
    y_cols = config.get("y_columns", [])
    title = config.get("title", "Line Chart")
    
    fig = px.line(
        data,
        x=x_col,
        y=y_cols,
        title=f"<b>{title}</b>",
        markers=True
    )
    fig.update_layout(
        xaxis_title=x_col,
        yaxis_title="Value",
        hovermode='x unified',
        title_font_size=18
    )
    st.session_state.chart_counter += 1
    st.plotly_chart(fig, key=f"line_{st.session_state.chart_counter}")


def render_scatter_chart(data: pd.DataFrame, config: dict):
    """Renders an interactive scatter plot"""
    x_col = config.get("x_column")
    y_col = config.get("y_column")
    color_col = config.get("color_column")
    title = config.get("title", "Scatter Plot")
    
    fig = px.scatter(
        data,
        x=x_col,
        y=y_col,
        color=color_col,
        title=f"<b>{title}</b>",
        size_max=10
    )
    fig.update_layout(
        xaxis_title=x_col,
        yaxis_title=y_col,
        hovermode='closest',
        title_font_size=18
    )
    st.session_state.chart_counter += 1
    st.plotly_chart(fig, key=f"scatter_{st.session_state.chart_counter}")


def render_histogram(data: pd.DataFrame, config: dict):
    """Renders an interactive histogram"""
    col = config.get("column")
    title = config.get("title", "Histogram")
    bins = config.get("bins", 20)
    
    fig = px.histogram(
        data,
        x=col,
        nbins=bins,
        title=f"<b>{title}</b>",
        color_discrete_sequence=['#636EFA']
    )
    fig.update_layout(
        xaxis_title=col,
        yaxis_title="Frequency",
        showlegend=False,
        title_font_size=18
    )
    st.session_state.chart_counter += 1
    st.plotly_chart(fig, key=f"hist_{st.session_state.chart_counter}")


def render_pie_chart(data: pd.DataFrame, config: dict):
    """Renders an interactive pie chart"""
    labels_col = config.get("labels_column")
    values_col = config.get("values_column")
    title = config.get("title", "Pie Chart")
    
    # If no values column, count occurrences
    if values_col is None or values_col not in data.columns:
        value_counts = data[labels_col].value_counts()
        fig = px.pie(
            values=value_counts.values,
            names=value_counts.index,
            title=f"<b>{title}</b>"
        )
    else:
        fig = px.pie(
            data,
            values=values_col,
            names=labels_col,
            title=f"<b>{title}</b>"
        )
    
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(title_font_size=18)
    st.session_state.chart_counter += 1
    st.plotly_chart(fig, key=f"pie_{st.session_state.chart_counter}")


def render_box_plot(data: pd.DataFrame, config: dict):
    """Renders an interactive box plot"""
    cols = config.get("columns", [])
    title = config.get("title", "Box Plot")
    
    fig = go.Figure()
    for col in cols:
        fig.add_trace(go.Box(y=data[col], name=col))
    
    fig.update_layout(
        title=f"<b>{title}</b>",
        yaxis_title="Value",
        showlegend=True,
        title_font_size=18
    )
    st.session_state.chart_counter += 1
    st.plotly_chart(fig, key=f"box_{st.session_state.chart_counter}")


def render_heatmap(data: pd.DataFrame, config: dict):
    """Renders a correlation heatmap"""
    cols = config.get("columns", [])
    title = config.get("title", "Correlation Heatmap")
    
    # Calculate correlation matrix
    corr_matrix = data[cols].corr()
    
    fig = px.imshow(
        corr_matrix,
        text_auto='.2f',
        title=f"<b>{title}</b>",
        color_continuous_scale='RdBu_r',
        aspect='auto'
    )
    fig.update_layout(
        xaxis_title="",
        yaxis_title="",
        title_font_size=18
    )
    st.session_state.chart_counter += 1
    st.plotly_chart(fig, key=f"heatmap_{st.session_state.chart_counter}")


def process_query(query: str):
    """Process a user query through the workflow with real-time streaming updates"""
    if not query.strip():
        st.warning("⚠️ Please enter a query!")
        return
    
    # Reset current rendering state
    st.session_state.current_insight = None
    st.session_state.current_viz = None
    
    # Create status placeholder
    status_placeholder = st.empty()
    
    # Create containers for progressive display
    insight_container = st.empty()
    viz_container = st.empty()
    
    # Node display names
    node_names = {
        "controller": "🎯 Routing Query",
        "query_parser": "🔍 Parsing Query",
        "graph_pipeline": "📊 Creating Visualization",
        "insight_pipeline": "💡 Generating Insights",
        "merge_results": "🔗 Merging Results",
        "graph_helper": "🎨 Graph Helper",
        "insight_helper": "📝 Insight Helper",
        "end": "✅ Complete"
    }
    
    # Create state
    state = create_empty_state()
    state["user_input"] = query
    state["dataset"] = st.session_state.dataset
    
    # Execute workflow with streaming
    try:
        final_result = None
        current_step = 0
        total_steps = 6
        
        # Stream through workflow
        for output in st.session_state.workflow.stream(state):
            # Get the node name that just executed
            node_name = list(output.keys())[0] if output else "unknown"
            display_name = node_names.get(node_name, f"🔄 {node_name}")
            current_state = output.get(node_name, {})
            
            # Update status with progress
            current_step += 1
            progress = min(current_step / total_steps, 1.0)
            
            status_placeholder.markdown(f"""
            <div class="thinking-indicator">
                <strong>🤔 Processing...</strong>
                <span class="node-status">{display_name}</span>
                <div style="margin-top: 0.5rem;">
                    <div style="background-color: #555; border-radius: 10px; height: 6px; width: 100%;">
                        <div style="background: linear-gradient(90deg, #667eea 0%, #764ba2 100%); 
                                    border-radius: 10px; height: 6px; width: {progress*100}%; 
                                    transition: width 0.3s ease;"></div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Progressive rendering: Show insights as soon as they're ready
            if node_name == "insight_pipeline" and current_state.get("insight_text"):
                st.session_state.current_insight = current_state.get("insight_text")
                
                # Render insight immediately
                with insight_container.container():
                    st.markdown(f"""
                    <div class="ai-message">
                        <strong>💡 Insights:</strong><br>
                        {st.session_state.current_insight}
                    </div>
                    """, unsafe_allow_html=True)
            
            # Progressive rendering: Show visualization as soon as it's ready
            if node_name == "graph_pipeline" and current_state.get("graph_output"):
                st.session_state.current_viz = current_state.get("graph_output")
                
                # Render visualization immediately
                try:
                    with viz_container.container():
                        st.markdown("**📊 Visualization:**")
                        render_visualization(st.session_state.current_viz)
                except Exception as e:
                    print(f"⚠️ Error rendering visualization in stream: {e}")
            
            # Store the latest output
            final_result = current_state
        
        # Clear status indicator
        status_placeholder.empty()
        
        # Final rendering: Show complete response with both components
        if final_result:
            # Clear progressive containers
            insight_container.empty()
            viz_container.empty()
            
            # Render insights
            if final_result.get("insight_text"):
                st.markdown(f"""
                <div class="ai-message">
                    <strong>💡 Insights:</strong><br>
                    {final_result.get("insight_text")}
                </div>
                """, unsafe_allow_html=True)
            
            # Render visualization
            if final_result.get("graph_output"):
                try:
                    st.markdown("**📊 Visualization:**")
                    render_visualization(final_result.get("graph_output"))
                except Exception as e:
                    st.error(f"Error rendering visualization: {e}")
            
            # Show final combined response if available
            if final_result.get("response"):
                st.markdown(f"""
                <div class="ai-message">
                    <strong>📝 Summary:</strong><br>
                    {final_result.get("response")}
                </div>
                """, unsafe_allow_html=True)
            
            # Add to history
            st.session_state.history.append({
                "query": query,
                "result": final_result
            })
        
        # Clear session state
        st.session_state.current_insight = None
        st.session_state.current_viz = None
        
        return final_result
        
    except Exception as e:
        st.error(f"❌ Error processing query: {str(e)}")
        with st.expander("Show error details"):
            st.code(traceback.format_exc())
        return None


# Header
st.markdown('<h1 class="main-header">📊 Graph Visualizer 2.0</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; font-size: 1.2rem; color: #666;">Multi-Agent Data Analysis & Visualization System</p>', unsafe_allow_html=True)

# Initialize workflow
if not init_workflow():
    st.stop()

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # Dataset upload
    st.subheader("📁 Upload Dataset")
    uploaded_file = st.file_uploader(
        "Choose a CSV file",
        type=['csv'],
        help="Upload your CSV dataset to analyze"
    )
    
    if uploaded_file is not None:
        try:
            # Read CSV
            df = pd.read_csv(uploaded_file)
            st.session_state.dataset = df
            
            st.markdown(f'<div class="success-box">✅ Loaded: {df.shape[0]} rows, {df.shape[1]} columns</div>', unsafe_allow_html=True)
            
            with st.expander("📋 Dataset Preview"):
                st.dataframe(df.head(10), width='stretch')
                
            with st.expander("📊 Column Info"):
                col_info = pd.DataFrame({
                    'Column': df.columns,
                    'Type': df.dtypes.astype(str),
                    'Non-Null': df.count().values,
                    'Null': df.isnull().sum().values
                })
                st.dataframe(col_info, width='stretch')
                
        except Exception as e:
            st.error(f"❌ Error loading file: {str(e)}")
    
    st.markdown("---")
    
    # Example queries
    st.subheader("💡 Example Queries")
    examples = [
        "Give me insights about the dataset",
        "Show me a bar chart of salary by department",
        "What's the average age?",
        "Find correlations in the data",
        "Detect anomalies",
        "Show trends and insights"
    ]
    
    for example in examples:
        if st.button(f"📝 {example}", key=f"ex_{example}", width='stretch'):
            st.session_state.current_query = example
    
    st.markdown("---")
    
    # Clear history
    if st.button("🗑️ Clear History", width='stretch'):
        st.session_state.history = []
        st.rerun()

# Main content area - Single column chat-like interface
st.header("💬 Conversation")

# Display conversation history
if st.session_state.history:
    for i, item in enumerate(st.session_state.history):
        # User query message - left aligned with gradient purple
        st.markdown(f"""
        <div class="user-message">
            <strong>� You:</strong><br>
            {item['query']}
        </div>
        """, unsafe_allow_html=True)
        
        # Build AI response content
        result = item['result']
        
        ai_content = '<div class="ai-message"><strong>🤖 AI Assistant:</strong><br>'
        
        # Display response text
        if result.get("response"):
            ai_content += result["response"]
        
        # Display individual components if no combined response
        if result.get("insight_text") and not result.get("response"):
            ai_content += result["insight_text"]
        
        ai_content += '</div>'
        st.markdown(ai_content, unsafe_allow_html=True)
        
        # Display visualization (centered, outside bubble)
        if result.get("graph_output"):
            try:
                viz_config = json.loads(result["graph_output"])
                if "chart_type" in viz_config:
                    # New format - render interactive Plotly chart
                    render_visualization(result["graph_output"])
                else:
                    # Fallback to old base64 image format
                    display_base64_image(result["graph_output"])
            except (json.JSONDecodeError, TypeError):
                # Old format - base64 image
                display_base64_image(result["graph_output"])
        
        # Display errors
        if result.get("error"):
            st.markdown(f'<div class="error-box">⚠️ {result["error"]}</div>', unsafe_allow_html=True)
        
        # Add separator between conversations
        st.markdown("---")

# Show pending query immediately (optimistic UI) with progressive rendering
if st.session_state.pending_query:
    # Show user message
    st.markdown(f"""
    <div class="user-message">
        <strong>👤 You:</strong><br>
        {st.session_state.pending_query}
    </div>
    """, unsafe_allow_html=True)
    
    # Create AI response container
    st.markdown('<div class="ai-message"><strong>🤖 AI Assistant:</strong><br>', unsafe_allow_html=True)
    
    # Process with progressive rendering
    query_to_process = st.session_state.pending_query
    st.session_state.pending_query = None
    
    # The process_query function will now show updates in real-time
    process_query(query_to_process)
    
    st.markdown('</div>', unsafe_allow_html=True)
    st.rerun()

elif not st.session_state.history:
    st.info("💡 Start a conversation by typing your question below!")

# Query input at the bottom - Simple native Streamlit approach
st.markdown("---")
st.subheader("💬 Send a Message")

# Use form for better Enter key handling
with st.form(key="query_form", clear_on_submit=True):
    query = st.text_area(
        "Your message:",
        placeholder="Type your message here... (max 1000 characters)",
        height=100,
        max_chars=1000,
        key="query_input",
        label_visibility="collapsed"
    )
    
    col1, col2, col3 = st.columns([3, 1, 3])
    with col2:
        submit_button = st.form_submit_button("Send 📤", type="primary", use_container_width=True)

# Process query
if submit_button:
    if query and query.strip():
        # Set pending query for immediate display
        st.session_state.pending_query = query.strip()
        st.rerun()
    else:
        st.warning("⚠️ Please enter a message!")

# Handle example queries
if st.session_state.get('current_query'):
    st.session_state.pending_query = st.session_state.current_query
    st.session_state.current_query = ''
    st.rerun()
