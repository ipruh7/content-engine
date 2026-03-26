import streamlit as st
from repurposer import repurpose_content, repurpose_all

# --- Page Config ---
st.set_page_config(
    page_title="ContentEngine",
    page_icon="🚀",
    layout="wide"
)

# --- Custom CSS ---
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        text-align: center;
        margin-bottom: 0;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .output-box {
        background-color: #1a1a2e;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: 600;
        padding: 0.75rem;
        border: none;
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

# --- Header ---
st.markdown('<p class="main-header">🚀 ContentEngine</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Turn 1 piece of content into a week of posts in seconds</p>', unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    st.header("⚙️ Settings")
    
    tone = st.selectbox(
        "Select Tone",
        ["Professional", "Casual", "Hype/Energetic", "Educational", "Witty"]
    )
    
    mode = st.radio(
        "Generation Mode",
        ["Single Platform", "All Platforms"]
    )
    
    if mode == "Single Platform":
        platform = st.selectbox(
            "Select Platform",
            [
                "Twitter Posts",
                "LinkedIn Post",
                "Instagram Caption",
                "Email Newsletter",
                "YouTube Short Script",
                "Twitter Thread"
            ]
        )
    
    st.divider()
    
    st.markdown("### 📊 Usage")
    st.progress(0.3)
    st.caption("9/30 repurposes used this month")
    
    st.divider()
    
    st.markdown("### 💡 Tips")
    st.info("Paste blog posts, YouTube transcripts, podcast notes, or any long-form content for best results.")

# --- Main Content Area ---
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("📝 Input Content")
    
    content = st.text_area(
        "Paste your content here",
        height=400,
        placeholder="Paste your blog post, transcript, or long-form content here...\n\nThe more context you provide, the better the output!"
    )
    
    char_count = len(content)
    st.caption(f"Characters: {char_count}")
    
    generate_btn = st.button("🚀 Repurpose Content", type="primary")

with col2:
    st.subheader("✨ Generated Content")
    
    if generate_btn:
        if not content or len(content) < 100:
            st.error("Please paste at least 100 characters of content.")
        else:
            if mode == "Single Platform":
                with st.spinner(f"Generating {platform} content..."):
                    result = repurpose_content(content, platform, tone)
                    
                st.success(f"✅ {platform} Generated!")
                st.markdown("---")
                st.markdown(result)
                
                st.download_button(
                    label="📋 Download",
                    data=result,
                    file_name=f"{platform.lower().replace(' ', '_')}.txt",
                    mime="text/plain"
                )
                
            else:  # All Platforms
                with st.spinner("Generating content for all platforms..."):
                    results = repurpose_all(content, tone)
                
                st.success("✅ All Platforms Generated!")
                
                tabs = st.tabs(list(results.keys()))
                
                for tab, (platform_name, result) in zip(tabs, results.items()):
                    with tab:
                        st.markdown(result)
                        st.download_button(
                            label=f"📋 Download {platform_name}",
                            data=result,
                            file_name=f"{platform_name.lower().replace(' ', '_')}.txt",
                            mime="text/plain",
                            key=f"download_{platform_name}"
                        )
    else:
        st.info("👈 Paste your content and click 'Repurpose Content' to get started!")
        
        # Preview boxes
        st.markdown("**You'll get:**")
        preview_cols = st.columns(3)
        
        with preview_cols[0]:
            st.markdown("🐦 Twitter Posts")
            st.markdown("🧵 Twitter Thread")
        
        with preview_cols[1]:
            st.markdown("💼 LinkedIn Post")
            st.markdown("📧 Email Snippet")
        
        with preview_cols[2]:
            st.markdown("📸 Instagram Caption")
            st.markdown("🎬 YT Short Script")

# --- Footer ---
st.divider()
st.markdown(
    "<p style='text-align: center; color: #666;'>Built with ❤️ for creators who scale</p>",
    unsafe_allow_html=True
)
