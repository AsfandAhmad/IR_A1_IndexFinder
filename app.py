import streamlit as st
import sys
sys.path.insert(0, 'src')
from preprocessing import *
from indexing import *
from query_processing import *

# Custom CSS for Historic Brown/Red/Black Old-Book Design
st.markdown("""
<style>
    /* Main app background - parchment + leather book gradient */
    .stApp {
        background: radial-gradient(circle at 30% 20%, rgba(255, 236, 200, 0.3), transparent 40%),
                    radial-gradient(circle at 80% 80%, rgba(173, 118, 66, 0.22), transparent 45%),
                    linear-gradient(145deg, #291d11 0%, #372718 20%, #22160d 70%, #1a120a 100%);
        background-attachment: fixed;
        color: #ffffff;
        font-family: 'Garamond', 'Georgia', serif;
        min-height: 100vh;
    }

    .stApp::before {
        content: '';
        position: fixed;
        inset: 0;
        z-index: -1;
        opacity: 0.32;
        pointer-events: none;
        background-image: url('https://i.imgur.com/xyjXnPd.png');
        background-size: cover;
        filter: brightness(0.87) saturate(1.2);
    }

    /* Top Deploy Bar / Header appearance */
    header, .css-1v0mbdj, .css-1kyxreq, .css-1rs6os, .css-y9qd1f {
        background: linear-gradient(145deg, #2c1d11 0%, #3d2a17 50%, #281c0f 100%) !important;
        color: #ffffff !important;
        border-bottom: 1px solid rgba(192, 119, 60, 0.7) !important;
        box-shadow: 0 3px 18px rgba(0, 0, 0, 0.4) !important;
    }

    /* Sidebar / Left navbar appearance */
    [data-testid="stSidebar"] {
        background: linear-gradient(160deg, rgba(55, 38, 23, 0.95), rgba(35, 24, 16, 0.95)) !important;
        border-right: 1px solid rgba(184, 134, 63, 0.8) !important;
        color: #f5e6cc !important;
        box-shadow: 4px 0 20px rgba(0, 0, 0, 0.45) !important;
        backdrop-filter: blur(4px);
    }
    [data-testid="stSidebar"] * {
        color: #f2d6b1 !important;
    }
    [data-testid="stSidebar"] .css-1d391kg, [data-testid="stSidebar"] .css-1d391kg * {
        background: transparent !important;
        color: #fce8c4 !important;
    }
    [data-testid="stSidebar"] .stMarkdown h1, [data-testid="stSidebar"] .stMarkdown h2, [data-testid="stSidebar"] .stMarkdown h3 {
        color: #f5d1a2 !important;
    }

    /* Hero Section */
    .hero-section {
        position: relative;
        border: 1px solid rgba(184, 112, 68, 0.8);
        border-radius: 16px;
        padding: 2rem;
        margin: 2rem auto;
        max-width: 1000px;
        background: linear-gradient(160deg, rgba(240, 215, 163, 0.28), rgba(76, 47, 24, 0.55));
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
    }

    .hero-section::before {
        content: '';
        position: absolute;
        right: 10px;
        bottom: -10px;
        width: 230px;
        height: 230px;
        background: url('https://i.imgur.com/8y9dU2r.png') center/contain no-repeat;
        opacity: 0.18;
        transform: rotate(-15deg);
        pointer-events: none;
    }

    .hero-title {
        margin: 0;
        font-size: 3.4rem;
        font-weight: 800;
        color: #ffe8c3;
        background: linear-gradient(135deg, #f4c77b, #f2a34f);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 0 5px 14px rgba(0, 0, 0, 0.55);
    }

    .hero-subtitle {
        max-width: 780px;
        margin: 0.9rem auto 0;
        color: #f1d8b0;
        line-height: 1.64;
        font-size: 1.25rem;
        letter-spacing: 0.5px;
    }

    .search-container {
        background: rgba(20, 12, 7, 0.65);
        border: 1px solid rgba(167, 99, 44, 0.7);
        border-radius: 16px;
        padding: 2rem;
        margin: 2rem auto;
        max-width: 1000px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
    }

    .search-title {
        color: #fae5c2;
        font-size: 2rem;
        text-align: center;
        margin-bottom: 1.3rem;
    }

    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.91) !important;
        color: #000000 !important;
        border: 1px solid #b6803f !important;
        border-radius: 12px !important;
        padding: 0.95rem 1.2rem !important;
        font-size: 1.05rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.02em !important;
        box-shadow: inset 0 2px 8px rgba(36, 20, 9, 0.28) !important;
    }

    .stTextInput > div > div > input::placeholder {
        color: #8c744f !important;
        font-style: italic;
    }

    .stButton > button {
        background: linear-gradient(135deg, #b2611a, #f29f34) !important;
        color: #20150e !important;
        font-weight: 700 !important;
        border-radius: 12px !important;
        padding: 0.95rem 1.5rem !important;
        border: 1px solid rgba(205, 125, 65, 0.95) !important;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.4) !important;
        transition: transform 0.2s ease, box-shadow 0.2s ease !important;
    }

    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 9px 26px rgba(0, 0, 0, 0.5) !important;
        background: linear-gradient(135deg, #f2a64a, #e06e22) !important;
    }

    .results-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(325px, 1fr));
        gap: 1.2rem;
        margin: 1.8rem 0;
    }

    .result-card {
        background: rgba(254, 243, 215, 0.88);
        border: 1px solid rgba(193, 118, 62, 0.8);
        border-radius: 14px;
        padding: 1.1rem 1.2rem;
        box-shadow: 0 5px 16px rgba(0, 0, 0, 0.3);
        transition: 0.22s ease;
        color: #2b1a10;
    }

    .result-card:hover {
        transform: translateY(-3px);
        border-color: #c67e41;
        box-shadow: 0 9px 22px rgba(0, 0, 0, 0.45);
    }

    .card-title {
        font-size: 1.1rem;
        font-weight: 700;
        color: #3e2412;
        margin-bottom: 0.7rem;
    }

    .card-content {
        color: #4a2b17;
        line-height: 1.6;
        font-size: 0.96rem;
    }

    .highlight {
        background: rgba(230, 138, 58, 0.28);
        border-radius: 4px;
        color: #6e3214;
        font-weight: 700;
        padding: 0 3px;
    }

    .results-title {
        font-size: 2.3rem;
        color: #f5d7a8;
        text-align: center;
        margin-bottom: 0.3rem;
    }

    .results-subtitle {
        color: #d7b588;
        text-align: center;
        margin-bottom: 1.2rem;
    }

    .no-results {
        color: #f4e2bf;
        text-align: center;
        padding: 2rem;
        background: rgba(87, 53, 31, 0.28);
        border: 1px solid rgba(176, 117, 67, 0.7);
        border-radius: 12px;
    }

    .stAlert {
        background: rgba(125, 67, 31, 0.45) !important;
        border: 1px solid rgba(229, 158, 83, 0.8) !important;
        color: #ffe2c8 !important;
    }

    #MainMenu, footer { visibility: hidden; }

    ::-webkit-scrollbar { width: 9px; }
    ::-webkit-scrollbar-track { background: rgba(43, 27, 16, 0.54); }
    ::-webkit-scrollbar-thumb { background: linear-gradient(180deg, #a67440, #804f2a); border-radius: 8px; }

    @media (max-width: 768px) {
        .hero-title { font-size: 2rem; }
        .hero-subtitle { font-size: 1rem; }
        .search-container { margin: 1rem; padding: 1.2rem; }
        .results-grid { grid-template-columns: 1fr; }
    }
</style>
""", unsafe_allow_html=True)

# Hero Section
st.markdown("""
<div class="hero-section">
    <h1 class="hero-title">🔍 Boolean IR System</h1>
    <p class="hero-subtitle">
        Discover insights from historical archives using advanced Boolean and proximity search capabilities.
        Explore speeches, documents, and historical texts with precision and power.
    </p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("""
    <div class="sidebar-header">
        <div class="sidebar-title">⚙️ Search Options</div>
        <div class="sidebar-description">
            Configure your search parameters and query types for optimal results.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    query_type = st.radio(
        "Query Type",
        ["Boolean Search", "Proximity Search", "Phrase Search"],
        help="Select the type of search you want to perform"
    )
    
    st.markdown("---")
    
    st.markdown("""
    <div style="color: #b8c5d6; font-size: 0.9rem; line-height: 1.5;">
        <strong>Boolean Operators:</strong><br>
        • AND, OR, NOT<br>
        • Use parentheses: (term1 AND term2)<br><br>
        <strong>Proximity:</strong><br>
        • term1 /k term2 (within k words)<br><br>
        <strong>Phrases:</strong><br>
        • "exact phrase" (with quotes)
    </div>
    """, unsafe_allow_html=True)

@st.cache_data
def load_data_and_build_indices():
    stopwords = load_stopwords("data/stopword-list.txt")
    docs = load_documents("data/speeches")
    inv_index = build_inverted_index(docs, stopwords)
    pos_index = build_positional_index(docs, stopwords)
    all_docs = list(docs.keys())
    return stopwords, inv_index, pos_index, all_docs

stopwords, inv_index, pos_index, all_docs = load_data_and_build_indices()

# Search Section
st.markdown("""
<div class="search-container">
    <div class="search-title">🔎 Start Your Search</div>
""", unsafe_allow_html=True)

query = st.text_input(
    "Search Query",
    placeholder="Enter your query (e.g., 'hillary clinton', 'biggest AND (near OR box)', 'after years /1')",
    label_visibility="collapsed"
)

if st.button("🚀 Search Archives"):
    if query.strip():
        result = execute_query(query, inv_index, pos_index, all_docs, stopwords)
        
        # Results Header
        st.markdown("""
        <div class="results-header">
            <div class="results-title">📊 Search Results</div>
            <div class="results-subtitle">Found {} documents matching your query</div>
        </div>
        """.format(len(result) if result else 0), unsafe_allow_html=True)
        
        if result:
            # Create grid container
            st.markdown('<div class="results-grid">', unsafe_allow_html=True)
            
            for doc_id in result:
                doc_name = f"speech_{doc_id}.txt"
                
                # Load document content for preview
                doc_path = f"data/speeches/{doc_name}"
                try:
                    with open(doc_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    # Create preview (first 200 characters)
                    preview = content[:200] + "..." if len(content) > 200 else content
                    
                    # Highlight query terms in preview (simple implementation)
                    query_terms = query.lower().split()
                    highlighted_preview = preview
                    for term in query_terms:
                        term = term.strip('()/"')
                        if term and term not in ['and', 'or', 'not', '/1', '/2', '/3']:
                            highlighted_preview = highlighted_preview.replace(
                                term, f'<span class="highlight">{term}</span>'
                            )
                            highlighted_preview = highlighted_preview.replace(
                                term.capitalize(), f'<span class="highlight">{term.capitalize()}</span>'
                            )
                    
                    st.markdown(f"""
                    <div class="result-card">
                        <div class="card-title">📄 {doc_name}</div>
                        <div class="card-content">{highlighted_preview}</div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                except Exception as e:
                    st.markdown(f"""
                    <div class="result-card">
                        <div class="card-title">📄 {doc_name}</div>
                        <div class="card-content">Document preview not available</div>
                    </div>
                    """, unsafe_allow_html=True)
            
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="no-results">
                <div style="font-size: 3rem; margin-bottom: 1rem;">🔍</div>
                No documents found matching your query. Try adjusting your search terms or operators.
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.warning("⚠️ Please enter a search query to begin your exploration.")

st.markdown("</div>", unsafe_allow_html=True)