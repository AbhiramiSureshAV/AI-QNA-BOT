"""
AI PDF Question Answering Bot - Premium UI/UX Design
"""

import streamlit as st
import os
import sys
from dotenv import load_dotenv
import time

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'utils'))

from main import PDFQABot
from utils.helpers import save_uploaded_file, validate_pdf_file

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI PDF Analyzer Pro",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

def format_file_size(size_bytes: int) -> str:
    """Format file size in human readable format"""
    if size_bytes == 0:
        return "0 B"
    
    size_names = ["B", "KB", "MB", "GB"]
    i = 0
    
    while size_bytes >= 1024 and i < len(size_names) - 1:
        size_bytes /= 1024.0
        i += 1
    
    return f"{size_bytes:.1f} {size_names[i]}"

# Complete CSS styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    @import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css');
    
    :root {
        --primary: #667eea;
        --secondary: #764ba2;
        --accent: #f093fb;
        --success: #4facfe;
        --text-primary: #2d3748;
        --text-secondary: #718096;
        --text-muted: #a0aec0;
        --bg-light: #f8fafc;
        --bg-white: #ffffff;
        --shadow-lg: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
        --shadow-xl: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
    }
    
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    .main .block-container {
        padding: 0;
        max-width: 100%;
        background: linear-gradient(180deg, var(--bg-light) 0%, var(--bg-white) 100%);
    }
    
    /* Hero Section */
    .hero-container {
        background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 50%, var(--accent) 100%);
        background-size: 400% 400%;
        animation: gradientShift 8s ease infinite;
        padding: 4rem 2rem;
        text-align: center;
        position: relative;
        overflow: hidden;
    }
    
    @keyframes gradientShift {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }
    
    .hero-title {
        font-size: 4rem;
        font-weight: 800;
        color: white;
        margin-bottom: 1rem;
        text-shadow: 0 4px 20px rgba(0,0,0,0.3);
        animation: slideDown 1s ease-out;
    }
    
    .hero-subtitle {
        font-size: 1.5rem;
        color: rgba(255,255,255,0.9);
        font-weight: 400;
        max-width: 700px;
        margin: 0 auto 2rem;
        line-height: 1.6;
        animation: slideUp 1s ease-out 0.2s both;
    }
    
    .hero-features {
        display: flex;
        justify-content: center;
        gap: 2rem;
        margin-top: 2rem;
        animation: fadeIn 1s ease-out 0.4s both;
    }
    
    .feature-badge {
        background: rgba(255,255,255,0.2);
        backdrop-filter: blur(10px);
        padding: 0.75rem 1.5rem;
        border-radius: 50px;
        color: white;
        font-weight: 500;
        border: 1px solid rgba(255,255,255,0.3);
        transition: all 0.3s ease;
    }
    
    .feature-badge:hover {
        background: rgba(255,255,255,0.3);
        transform: translateY(-2px);
    }
    
    @keyframes slideDown {
        from { opacity: 0; transform: translateY(-50px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes slideUp {
        from { opacity: 0; transform: translateY(30px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    /* Glass Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.8);
        backdrop-filter: blur(20px);
        border-radius: 24px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        padding: 2.5rem;
        margin: 1rem 0;
        box-shadow: var(--shadow-xl);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .glass-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 32px 64px -12px rgba(0, 0, 0, 0.25);
        border-color: rgba(102, 126, 234, 0.3);
    }
    
    /* Status Dashboard */
    .status-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1.5rem;
        margin: 2rem 0;
    }
    
    .status-card {
        background: white;
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
        box-shadow: var(--shadow-lg);
        transition: all 0.3s ease;
        border: 1px solid #e2e8f0;
        position: relative;
        overflow: hidden;
    }
    
    .status-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(135deg, var(--primary), var(--secondary));
        transform: scaleX(0);
        transition: transform 0.5s ease;
    }
    
    .status-card.completed::before {
        transform: scaleX(1);
    }
    
    .status-card:hover {
        transform: translateY(-5px);
        box-shadow: var(--shadow-xl);
    }
    
    .status-icon {
        font-size: 2.5rem;
        margin-bottom: 1rem;
        color: #cbd5e0;
        transition: all 0.3s ease;
    }
    
    .status-card.completed .status-icon {
        background: linear-gradient(135deg, var(--success), #00f2fe);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .status-title {
        font-size: 1.1rem;
        font-weight: 600;
        color: var(--text-primary);
        margin-bottom: 0.5rem;
    }
    
    .status-value {
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, var(--primary), var(--secondary));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    /* Question Section */
    .question-section {
        background: white;
        border-radius: 24px;
        padding: 2.5rem;
        box-shadow: var(--shadow-lg);
        border: 1px solid #e2e8f0;
    }
    
    .section-header {
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .section-title {
        font-size: 2rem;
        font-weight: 700;
        color: var(--text-primary);
        margin-bottom: 0.5rem;
    }
    
    .section-subtitle {
        color: var(--text-secondary);
        font-size: 1.1rem;
    }
    
    /* Premium Buttons */
    .stButton > button {
        background: linear-gradient(135deg, var(--primary), var(--secondary));
        color: white;
        border: none;
        border-radius: 16px;
        padding: 1rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        box-shadow: 0 10px 25px rgba(102, 126, 234, 0.3);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        text-transform: none;
        letter-spacing: 0.5px;
        position: relative;
        overflow: hidden;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 20px 40px rgba(102, 126, 234, 0.4);
    }
    
    /* Answer Display */
    .answer-card {
        background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
        border-radius: 20px;
        padding: 2rem;
        margin: 2rem 0;
        border-left: 5px solid var(--primary);
        box-shadow: var(--shadow-lg);
        animation: slideInUp 0.5s ease-out;
    }
    
    @keyframes slideInUp {
        from { opacity: 0; transform: translateY(30px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .answer-header {
        display: flex;
        align-items: center;
        margin-bottom: 1rem;
    }
    
    .answer-icon {
        font-size: 1.5rem;
        margin-right: 0.75rem;
        background: linear-gradient(135deg, var(--success), #00f2fe);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .answer-title {
        font-size: 1.3rem;
        font-weight: 600;
        color: var(--text-primary);
    }
    
    .answer-content {
        font-size: 1.1rem;
        line-height: 1.7;
        color: var(--text-primary);
    }
    
    /* Input Styling */
    .stTextInput > div > div > input {
        border-radius: 16px;
        border: 2px solid #e2e8f0;
        padding: 1rem 1.5rem;
        font-size: 1.1rem;
        transition: all 0.3s ease;
        background: white;
        color: var(--text-primary) !important;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: var(--primary);
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        color: var(--text-primary) !important;
    }
    
    .stTextInput > div > div > input::placeholder {
        color: var(--text-secondary) !important;
    }
    
    /* Loading Animation */
    .loading-container {
        text-align: center;
        padding: 3rem;
    }
    
    .loading-spinner {
        width: 60px;
        height: 60px;
        border: 4px solid #e2e8f0;
        border-top: 4px solid var(--primary);
        border-radius: 50%;
        animation: spin 1s linear infinite;
        margin: 0 auto 1rem;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    .loading-text {
        font-size: 1.2rem;
        color: var(--text-secondary);
        font-weight: 500;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 3rem 2rem;
        background: linear-gradient(135deg, var(--primary), var(--secondary));
        color: white;
        margin-top: 4rem;
    }
    
    .footer-content {
        font-size: 1.1rem;
        font-weight: 500;
    }
    
    /* Expander Content Styling */
    .streamlit-expanderContent {
        background-color: white !important;
        color: #000000 !important;
    }
    
    .streamlit-expanderContent p {
        color: #000000 !important;
    }
    
    .streamlit-expanderContent div {
        color: #000000 !important;
    }
    
    .streamlit-expanderContent .markdown-text-container {
        color: #000000 !important;
    }
    
    .streamlit-expanderContent .stMarkdown {
        color: #000000 !important;
    }
    
    .streamlit-expanderContent .stText {
        color: #000000 !important;
    }
    
    /* Force all text in expander to be black */
    .streamlit-expanderContent * {
        color: #000000 !important;
    }
    
    /* Additional expander styling */
    [data-testid="stExpander"] {
        color: #000000 !important;
    }
    
    [data-testid="stExpander"] * {
        color: #000000 !important;
    }
    
    [data-testid="stExpander"] p {
        color: #000000 !important;
    }
    
    [data-testid="stExpander"] div {
        color: #000000 !important;
    }
    
    /* Hide Streamlit Elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display: none;}
    
    /* Responsive */
    @media (max-width: 768px) {
        .hero-title { font-size: 2.5rem; }
        .hero-subtitle { font-size: 1.2rem; }
        .hero-features { flex-direction: column; align-items: center; }
        .status-grid { grid-template-columns: 1fr; }
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'bot' not in st.session_state:
    st.session_state.bot = None
if 'pdf_processed' not in st.session_state:
    st.session_state.pdf_processed = False
if 'processing_stats' not in st.session_state:
    st.session_state.processing_stats = {}
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

def initialize_bot():
    """Initialize the PDF QA Bot"""
    try:
        groq_api_key = os.getenv("GROQ_API_KEY")
        if not groq_api_key:
            st.error("🔑 Please configure your GROQ_API_KEY")
            st.stop()
        
        if st.session_state.bot is None:
            st.session_state.bot = PDFQABot(groq_api_key=groq_api_key)
        
        return True
    except Exception as e:
        st.error(f"❌ Initialization failed: {str(e)}")
        return False

def main():
    """Main application"""
    
    # Hero Section
    st.markdown("""
    <div class="hero-container">
        <div class="hero-title">
            <i class="fas fa-brain"></i> AI PDF Analyzer Pro
        </div>
        <div class="hero-subtitle">
            Transform any PDF into an intelligent knowledge base. Upload, analyze, and get instant answers powered by advanced AI technology.
        </div>
        <div class="hero-features">
            <div class="feature-badge">
                <i class="fas fa-lightning-bolt"></i> Lightning Fast
            </div>
            <div class="feature-badge">
                <i class="fas fa-brain"></i> AI Powered
            </div>
            <div class="feature-badge">
                <i class="fas fa-shield-alt"></i> Secure
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize bot
    if not initialize_bot():
        return
    
    # Main Content Container
    st.markdown('<div style="padding: 2rem;">', unsafe_allow_html=True)
    
    # Always show upload section (for changing PDFs)
    col_upload1, col_upload2, col_upload3 = st.columns([1, 2, 1])
    with col_upload2:
        uploaded_file = st.file_uploader(
            "Choose PDF file",
            type=['pdf'],
            help="Select a PDF document for analysis",
            key="pdf_uploader"
        )
        
        if uploaded_file is not None:
            file_size = len(uploaded_file.getbuffer())
            
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, var(--success) 0%, #00f2fe 100%); 
                        color: white; padding: 1rem; border-radius: 16px; margin: 1rem 0;
                        box-shadow: 0 10px 25px rgba(79, 172, 254, 0.3);">
                <div style="display: flex; align-items: center;">
                    <i class="fas fa-file-pdf" style="font-size: 1.5rem; margin-right: 1rem;"></i>
                    <div>
                        <div style="font-weight: 600;">{uploaded_file.name}</div>
                        <div style="opacity: 0.9; font-size: 0.9rem;">Size: {format_file_size(file_size)}</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("🚀 ANALYZE DOCUMENT", type="primary", use_container_width=True, key="analyze_btn"):
                try:
                    # Save and validate file
                    file_path = save_uploaded_file(uploaded_file)
                    
                    if not validate_pdf_file(file_path):
                        st.error("❌ Invalid PDF file format")
                        return
                    
                    # Processing with animation
                    progress_container = st.container()
                    
                    with progress_container:
                        st.markdown("""
                        <div class="loading-container">
                            <div class="loading-spinner"></div>
                            <div class="loading-text">Processing your document...</div>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        progress_bar = st.progress(0)
                        
                        # Simulate processing stages
                        stages = [
                            ("Extracting text...", 25),
                            ("Creating chunks...", 50),
                            ("Generating embeddings...", 75),
                            ("Building index...", 100)
                        ]
                        
                        for stage_text, progress in stages:
                            progress_bar.progress(progress)
                            time.sleep(0.5)
                        
                        # Actual processing
                        results = st.session_state.bot.process_pdf(file_path)
                        
                        progress_container.empty()
                        
                        if results['success']:
                            st.session_state.pdf_processed = True
                            st.session_state.processing_stats = results
                            st.session_state.current_pdf = uploaded_file.name
                            
                            st.success("✅ Document processed successfully!")
                            
                            # Status Dashboard
                            st.markdown(f"""
                            <div class="status-grid">
                                <div class="status-card completed">
                                    <div class="status-icon"><i class="fas fa-file-text"></i></div>
                                    <div class="status-title">Text Extracted</div>
                                    <div class="status-value">{results['text_length']:,}</div>
                                </div>
                                <div class="status-card completed">
                                    <div class="status-icon"><i class="fas fa-puzzle-piece"></i></div>
                                    <div class="status-title">Chunks Created</div>
                                    <div class="status-value">{results['num_chunks']}</div>
                                </div>
                                <div class="status-card completed">
                                    <div class="status-icon"><i class="fas fa-brain"></i></div>
                                    <div class="status-title">AI Features</div>
                                    <div class="status-value">{results['embedding_dim']}</div>
                                </div>
                                <div class="status-card completed">
                                    <div class="status-icon"><i class="fas fa-database"></i></div>
                                    <div class="status-title">Index Ready</div>
                                    <div class="status-value">{results['index_size']}</div>
                                </div>
                            </div>
                            """, unsafe_allow_html=True)
                            
                            time.sleep(1)
                            st.rerun()
                        else:
                            st.error(f"❌ Processing failed: {results['error']}")
                
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
    
    # Show current PDF status
    if st.session_state.pdf_processed:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); 
                    color: white; padding: 1rem; border-radius: 16px; margin: 1rem 0;
                    text-align: center; font-weight: 600;">
            📄 Currently analyzing: {st.session_state.get('current_pdf', 'Document')}
        </div>
        """, unsafe_allow_html=True)
    
    # Question Section (after processing)
    if st.session_state.pdf_processed:
        # Center the question section
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            st.markdown("""
            <div class="question-section">
                <div class="section-header">
                    <h2 class="section-title">
                        <i class="fas fa-comments"></i> Ask Anything
                    </h2>
                    <p class="section-subtitle">
                        Get instant, intelligent answers from your document
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
            # Question Input
            default_question = st.session_state.get('selected_question', '')
            question = st.text_input(
                "Your question",
                value=default_question,
                placeholder="What insights can you extract from this document?",
                help="Ask any question about the PDF content"
            )
            
            # Clear selected question after setting
            if 'selected_question' in st.session_state:
                del st.session_state.selected_question
            
            if st.button("🚀 GET ANSWER", type="primary", use_container_width=True) and question:
                try:
                    with st.spinner("🧠 AI is thinking..."):
                        result = st.session_state.bot.answer_question(question, top_k=5)
                        
                        if result['success']:
                            st.markdown(f"""
                            <div class="answer-card">
                                <div class="answer-header">
                                    <div class="answer-icon"><i class="fas fa-lightbulb"></i></div>
                                    <div class="answer-title">AI Response</div>
                                </div>
                                <div class="answer-content">{result['answer']}</div>
                            </div>
                            """, unsafe_allow_html=True)
                            
                            # Add to history
                            st.session_state.chat_history.append({
                                'question': question,
                                'answer': result['answer'],
                                'chunks_used': result['num_chunks_used']
                            })
                            
                            # Source References
                            with st.expander("📚 View Source References", expanded=False):
                                for i, chunk in enumerate(result['retrieved_chunks'], 1):
                                    st.write(f"**Reference [{i}]:**")
                                    st.text(chunk['text'][:300] + "...")
                                    if i < len(result['retrieved_chunks']):
                                        st.divider()
                        else:
                            st.error(f"❌ {result['error']}")
                
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
            
            # Example Questions
            st.markdown("""
            <div style="margin-top: 3rem;">
                <h4 style="color: var(--text-secondary); text-align: center; margin-bottom: 1.5rem; font-weight: 600;">
                    💡 Try These Questions
                </h4>
            </div>
            """, unsafe_allow_html=True)
            
            examples = [
                "📝 Summarize the main points",
                "🔍 What are the key findings?",
                "💼 Who are the authors?",
                "📊 What conclusions are drawn?"
            ]
            
            cols = st.columns(2)
            for idx, example in enumerate(examples):
                with cols[idx % 2]:
                    if st.button(example, key=f"ex_{idx}", use_container_width=True):
                        # Set the question in session state and rerun to show it in input
                        clean_question = example.split(' ', 1)[1]  # Remove emoji
                        st.session_state.selected_question = clean_question
                        st.session_state.auto_process = True
                        st.rerun()
            
            # Auto-process if question was selected from examples
            if st.session_state.get('auto_process', False) and question:
                st.session_state.auto_process = False
                try:
                    with st.spinner("🧠 AI is thinking..."):
                        result = st.session_state.bot.answer_question(question, top_k=5)
                        
                        if result['success']:
                            st.markdown(f"""
                            <div class="answer-card">
                                <div class="answer-header">
                                    <div class="answer-icon"><i class="fas fa-lightbulb"></i></div>
                                    <div class="answer-title">AI Response</div>
                                </div>
                                <div class="answer-content">{result['answer']}</div>
                            </div>
                            """, unsafe_allow_html=True)
                            
                            # Add to history
                            st.session_state.chat_history.append({
                                'question': question,
                                'answer': result['answer'],
                                'chunks_used': result['num_chunks_used']
                            })
                            
                            # Source References
                            with st.expander("📚 View Source References", expanded=False):
                                for i, chunk in enumerate(result['retrieved_chunks'], 1):
                                    st.write(f"**Reference [{i}]:**")
                                    st.text(chunk['text'][:300] + "...")
                                    if i < len(result['retrieved_chunks']):
                                        st.divider()
                        else:
                            st.error(f"❌ {result['error']}")
                
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
            
            st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Footer
    st.markdown("""
    <div class="footer">
        <div style="margin-top: 1rem; color: rgba(255,255,255,0.8); font-size: 0.9rem;">
            <i class="fas fa-shield-alt"></i> Secure • <i class="fas fa-bolt"></i> Fast • <i class="fas fa-infinity"></i> Unlimited
        </div>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()