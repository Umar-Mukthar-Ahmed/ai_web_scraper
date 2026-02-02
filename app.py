"""Streamlit Frontend for AI Web Scraper & Summarizer with Logging"""

import streamlit as st
from main import run_scraper
from utils.errors import FetchError, ValidationError, SummarizationError
from utils.logger import get_logger
import uuid

# Initialize logger
logger = get_logger(__name__)

# Page configuration
st.set_page_config(
    page_title="AI Web Scraper & Summarizer",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

logger.info("Streamlit app started")
logger.debug("Page configuration set successfully")

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .success-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
    }
    .error-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
    }
    .info-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        color: #0c5460;
    }
</style>
""", unsafe_allow_html=True)

# Main header
st.markdown('<div class="main-header">🤖 AI Web Scraper & Summarizer</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Extract and summarize web content using Azure OpenAI</div>',
            unsafe_allow_html=True)

# Sidebar for settings
with st.sidebar:
    st.header("⚙️ Settings")

    st.markdown("### Summary Configuration")

    summary_length = st.selectbox(
        "Summary Length",
        options=["short", "medium", "long"],
        index=1,
        help="Choose how detailed you want the summary to be"
    )

    summary_style = st.selectbox(
        "Summary Style",
        options=["both", "bullet", "paragraph"],
        index=0,
        help="Choose the format of the summary"
    )

    logger.debug(f"User settings - Length: {summary_length}, Style: {summary_style}")

    st.markdown("---")
    st.markdown("### About")
    st.info("""
    **Features:**
    - 🌐 Web content extraction
    - 🧹 HTML cleaning & validation
    - 🤖 AI-powered summarization
    - 📊 Word count analysis
    - ⚡ Error handling
    - 📝 Comprehensive logging
    """)

    st.markdown("---")
    st.markdown("### Assignment Details")
    st.markdown("""
    **Technologies Used:**
    - Python 3.10+
    - Azure OpenAI
    - Streamlit
    - BeautifulSoup4
    - Pydantic
    - Logging & Monitoring
    """)

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 🔗 Enter Webpage URL")
    url_input = st.text_input(
        "URL",
        placeholder="https://example.com/article",
        label_visibility="collapsed",
        help="Enter the complete URL including https://"
    )

with col2:
    st.markdown("### ")
    st.markdown("### ")
    submit_button = st.button("📝 Summarize", type="primary", use_container_width=True)

# Example URLs
with st.expander("💡 Try these example URLs"):
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("Wikipedia - AI", use_container_width=True):
            logger.info("User selected example URL: Wikipedia AI")
            url_input = "https://en.wikipedia.org/wiki/Artificial_intelligence"
            st.rerun()
    with col2:
        if st.button("BBC News", use_container_width=True):
            logger.info("User selected example URL: BBC News")
            url_input = "https://www.bbc.com/news"
            st.rerun()
    with col3:
        if st.button("TechCrunch", use_container_width=True):
            logger.info("User selected example URL: TechCrunch")
            url_input = "https://techcrunch.com"
            st.rerun()

st.markdown("---")

# Process the request
if submit_button:
    # Generate unique session ID for this request
    session_id = str(uuid.uuid4())[:8]

    logger.info("="*70)
    logger.info(f"NEW UI REQUEST [Session: {session_id}]")
    logger.info("="*70)
    logger.info(f"[Session {session_id}] User submitted URL: {url_input}")
    logger.info(f"[Session {session_id}] Settings - Length: {summary_length}, Style: {summary_style}")

    if not url_input:
        logger.warning(f"[Session {session_id}] Empty URL submitted")
        st.error("⚠️ Please enter a valid URL")

    elif not url_input.startswith(('http://', 'https://')):
        logger.warning(f"[Session {session_id}] Invalid URL format: {url_input}")
        st.error("⚠️ URL must start with http:// or https://")

    else:
        logger.info(f"[Session {session_id}] Valid URL format - proceeding with request")

        # Create a container for results
        result_container = st.container()

        with result_container:
            # Progress indicator
            with st.spinner('🔄 Processing... Please wait'):
                logger.info(f"[Session {session_id}] Starting processing...")

                # Status messages
                status_placeholder = st.empty()

                status_placeholder.info("📥 Fetching webpage...")
                logger.debug(f"[Session {session_id}] Calling run_scraper function")

                # Run the scraper
                try:
                    result = run_scraper(url_input, length=summary_length, style=summary_style)
                    logger.info(f"[Session {session_id}] Scraper execution completed")
                except Exception as e:
                    logger.critical(f"[Session {session_id}] Unexpected error in scraper: {e}", exc_info=True)
                    result = None

                status_placeholder.empty()

            # Display results
            if result and result.status == "success":
                logger.info(f"[Session {session_id}] Request successful - displaying results")
                logger.debug(f"[Session {session_id}] Title: {result.title}, Word count: {result.word_count}")

                st.success("✅ Successfully processed!")

                # Title and metadata
                st.markdown(f"### 📄 {result.title}")

                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Word Count", f"{result.word_count:,}")
                with col2:
                    st.metric("Summary Length", result.summary_length.capitalize())
                with col3:
                    st.metric("Style", summary_style.capitalize())

                st.markdown("---")

                # Summary display
                st.markdown("### 📝 Summary")
                logger.debug(f"[Session {session_id}] Displaying summary in {summary_style} format")

                # Display based on style
                if summary_style == "both":
                    tab1, tab2 = st.tabs(["📋 Bullet Points", "📄 Paragraph"])

                    with tab1:
                        st.markdown(result.summary.split("**Paragraph:**")[0])
                        logger.debug(f"[Session {session_id}] Displayed bullet points tab")

                    with tab2:
                        if "**Paragraph:**" in result.summary:
                            st.markdown(result.summary.split("**Paragraph:**")[1])
                            logger.debug(f"[Session {session_id}] Displayed paragraph tab")
                else:
                    st.markdown(result.summary)
                    logger.debug(f"[Session {session_id}] Displayed {summary_style} format summary")

                # Download options
                st.markdown("---")
                st.markdown("### 💾 Export")

                col1, col2 = st.columns(2)

                with col1:
                    # JSON download
                    json_data = result.model_dump_json(indent=2)
                    st.download_button(
                        label="📥 Download as JSON",
                        data=json_data,
                        file_name=f"summary_{result.title[:30]}.json",
                        mime="application/json",
                        use_container_width=True
                    )
                    logger.debug(f"[Session {session_id}] JSON download button rendered")

                with col2:
                    # Text download
                    text_data = f"""
Title: {result.title}
URL: {result.url}
Word Count: {result.word_count}
Summary Length: {result.summary_length}

SUMMARY:
{result.summary}
                    """
                    st.download_button(
                        label="📥 Download as Text",
                        data=text_data,
                        file_name=f"summary_{result.title[:30]}.txt",
                        mime="text/plain",
                        use_container_width=True
                    )
                    logger.debug(f"[Session {session_id}] Text download button rendered")

                logger.info(f"[Session {session_id}] Results displayed successfully")
                logger.info(f"[Session {session_id}] UI SESSION COMPLETED SUCCESSFULLY")
                logger.info("="*70)

            elif result:
                # Error display
                logger.error(f"[Session {session_id}] Request failed: {result.error}")
                logger.debug(f"[Session {session_id}] Error type: {type(result.error).__name__}")

                st.error(f"❌ Error: {result.error}")

                # Detailed error guidance
                with st.expander("🔍 Troubleshooting Guide"):
                    if "timeout" in result.error.lower():
                        logger.debug(f"[Session {session_id}] Showing timeout troubleshooting")
                        st.markdown("""
                        **Timeout Error:**
                        - Check your internet connection
                        - The website might be slow to respond
                        - Try again in a few moments
                        """)
                    elif "connect" in result.error.lower():
                        logger.debug(f"[Session {session_id}] Showing connection troubleshooting")
                        st.markdown("""
                        **Connection Error:**
                        - Verify the URL is correct
                        - Check if the website is accessible
                        - Ensure you have internet connection
                        """)
                    elif "short" in result.error.lower() or "words" in result.error.lower():
                        logger.debug(f"[Session {session_id}] Showing validation troubleshooting")
                        st.markdown("""
                        **Content Validation Error:**
                        - The webpage might not have enough text content
                        - Try a different article or page
                        - Some pages may be protected or require login
                        """)
                    else:
                        logger.debug(f"[Session {session_id}] Showing general troubleshooting")
                        st.markdown("""
                        **General Error:**
                        - Double-check the URL format
                        - Ensure the page is publicly accessible
                        - Try a different webpage
                        - Contact support if the issue persists
                        """)

                logger.info(f"[Session {session_id}] Error information displayed to user")
                logger.info(f"[Session {session_id}] UI SESSION COMPLETED WITH ERRORS")
                logger.info("="*70)

            else:
                # Catastrophic failure
                logger.critical(f"[Session {session_id}] Result object is None - catastrophic failure")
                st.error("❌ An unexpected error occurred. Please check the logs and try again.")
                logger.info(f"[Session {session_id}] UI SESSION FAILED CATASTROPHICALLY")
                logger.info("="*70)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 1rem;'>
    <p>Built with ❤️ using Streamlit & Azure OpenAI</p>
    <p style='font-size: 0.8rem;'>Assignment 1: AI Web Scraper & Summarizer</p>
    <p style='font-size: 0.7rem; margin-top: 0.5rem;'>📝 Comprehensive logging enabled for monitoring and debugging</p>
</div>
""", unsafe_allow_html=True)

logger.debug("App render cycle completed")