#!/usr/bin/env python3
"""
CORD-19 Data Explorer - Streamlit Application
Interactive web application for exploring COVID-19 research papers
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import re
from wordcloud import WordCloud
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="CORD-19 Data Explorer",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .sidebar .sidebar-content {
        background-color: #f8f9fa;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and cache the cleaned dataset"""
    try:
        df = pd.read_csv('metadata_cleaned.csv', low_memory=False)
        return df
    except FileNotFoundError:
        st.error("❌ Cleaned dataset not found. Please run the data cleaning script first.")
        return None

@st.cache_data
def get_summary_stats(df):
    """Calculate summary statistics"""
    stats = {
        'total_papers': len(df),
        'papers_with_abstracts': df['abstract'].notna().sum(),
        'unique_journals': df['journal'].nunique(),
        'unique_sources': df['source_x'].nunique(),
        'papers_with_years': df['publication_year'].notna().sum()
    }
    return stats

def create_publications_over_time_plot(df, year_range):
    """Create publications over time plot"""
    filtered_df = df[(df['publication_year'] >= year_range[0]) & 
                     (df['publication_year'] <= year_range[1])]
    
    year_counts = filtered_df['publication_year'].value_counts().sort_index()
    
    fig = px.line(
        x=year_counts.index, 
        y=year_counts.values,
        title=f'Publications Over Time ({year_range[0]}-{year_range[1]})',
        labels={'x': 'Year', 'y': 'Number of Publications'},
        markers=True
    )
    
    fig.update_layout(
        xaxis_title="Year",
        yaxis_title="Number of Publications",
        hovermode='x unified'
    )
    
    return fig

def create_top_journals_chart(df, top_n=15):
    """Create top journals bar chart"""
    journal_counts = df['journal'].value_counts().head(top_n)
    
    fig = px.bar(
        x=journal_counts.values,
        y=journal_counts.index,
        orientation='h',
        title=f'Top {top_n} Journals by Publication Count',
        labels={'x': 'Number of Publications', 'y': 'Journal'}
    )
    
    fig.update_layout(
        yaxis={'categoryorder': 'total ascending'},
        height=600
    )
    
    return fig

def create_source_distribution_chart(df, top_n=15):
    """Create source distribution chart"""
    source_counts = df['source_x'].value_counts().head(top_n)
    
    fig = px.pie(
        values=source_counts.values,
        names=source_counts.index,
        title=f'Distribution of Papers by Source (Top {top_n})'
    )
    
    return fig

def create_word_frequency_chart(df, top_n=20):
    """Create word frequency chart from titles"""
    # Combine all titles and clean text
    all_titles = ' '.join(df['title'].dropna().astype(str))
    words = re.findall(r'\b[a-zA-Z]{3,}\b', all_titles.lower())
    
    # Remove common stop words
    stop_words = {'the', 'and', 'for', 'are', 'with', 'from', 'this', 'that', 'was', 'were', 
                 'been', 'have', 'has', 'had', 'will', 'would', 'could', 'should', 'may',
                 'can', 'must', 'shall', 'not', 'but', 'or', 'nor', 'yet', 'so', 'if',
                 'then', 'else', 'when', 'where', 'why', 'how', 'what', 'who', 'which',
                 'study', 'studies', 'analysis', 'results', 'conclusion', 'abstract',
                 'paper', 'article', 'research', 'investigation', 'evaluation', 'assessment'}
    
    filtered_words = [word for word in words if word not in stop_words]
    word_counts = Counter(filtered_words)
    top_words = word_counts.most_common(top_n)
    
    words_df = pd.DataFrame(top_words, columns=['Word', 'Count'])
    
    fig = px.bar(
        words_df,
        x='Count',
        y='Word',
        orientation='h',
        title=f'Top {top_n} Most Frequent Words in Titles',
        labels={'Count': 'Frequency', 'Word': 'Word'}
    )
    
    fig.update_layout(
        yaxis={'categoryorder': 'total ascending'},
        height=600
    )
    
    return fig

def main():
    # Main header
    st.markdown('<h1 class="main-header">🔬 CORD-19 Data Explorer</h1>', unsafe_allow_html=True)
    st.markdown("### Interactive exploration of COVID-19 research papers")
    st.markdown("---")
    
    # Load data
    df = load_data()
    if df is None:
        st.stop()
    
    # Sidebar
    st.sidebar.title("🎛️ Controls")
    st.sidebar.markdown("### Filter Options")
    
    # Year range slider
    year_range = st.sidebar.slider(
        "Select Year Range",
        min_value=int(df['publication_year'].min()) if df['publication_year'].notna().any() else 2020,
        max_value=int(df['publication_year'].max()) if df['publication_year'].notna().any() else 2024,
        value=(2020, 2024),
        step=1
    )
    
    # Source filter
    available_sources = df['source_x'].value_counts().head(10).index.tolist()
    selected_sources = st.sidebar.multiselect(
        "Select Sources",
        options=available_sources,
        default=available_sources[:5]
    )
    
    # Journal filter
    top_journals = df['journal'].value_counts().head(20).index.tolist()
    selected_journals = st.sidebar.multiselect(
        "Select Journals",
        options=top_journals,
        default=top_journals[:5]
    )
    
    # Abstract filter
    has_abstract = st.sidebar.selectbox(
        "Papers with Abstracts",
        options=["All", "With Abstracts Only", "Without Abstracts Only"],
        index=0
    )
    
    # Apply filters
    filtered_df = df.copy()
    
    # Year filter
    if df['publication_year'].notna().any():
        filtered_df = filtered_df[
            (filtered_df['publication_year'] >= year_range[0]) & 
            (filtered_df['publication_year'] <= year_range[1])
        ]
    
    # Source filter
    if selected_sources:
        filtered_df = filtered_df[filtered_df['source_x'].isin(selected_sources)]
    
    # Journal filter
    if selected_journals:
        filtered_df = filtered_df[filtered_df['journal'].isin(selected_journals)]
    
    # Abstract filter
    if has_abstract == "With Abstracts Only":
        filtered_df = filtered_df[filtered_df['abstract'].notna()]
    elif has_abstract == "Without Abstracts Only":
        filtered_df = filtered_df[filtered_df['abstract'].isna()]
    
    # Main content
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Papers", f"{len(filtered_df):,}")
    
    with col2:
        st.metric("With Abstracts", f"{filtered_df['abstract'].notna().sum():,}")
    
    with col3:
        st.metric("Unique Journals", f"{filtered_df['journal'].nunique():,}")
    
    with col4:
        st.metric("Unique Sources", f"{filtered_df['source_x'].nunique():,}")
    
    st.markdown("---")
    
    # Tabs for different visualizations
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📈 Publications Over Time", 
        "📚 Top Journals", 
        "📊 Source Distribution", 
        "📝 Word Frequency", 
        "📋 Data Sample"
    ])
    
    with tab1:
        st.header("Publications Over Time")
        if not filtered_df.empty and df['publication_year'].notna().any():
            fig = create_publications_over_time_plot(filtered_df, year_range)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("No data available for the selected filters.")
    
    with tab2:
        st.header("Top Journals")
        if not filtered_df.empty:
            top_n_journals = st.slider("Number of top journals to show", 5, 30, 15)
            fig = create_top_journals_chart(filtered_df, top_n_journals)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("No data available for the selected filters.")
    
    with tab3:
        st.header("Source Distribution")
        if not filtered_df.empty:
            top_n_sources = st.slider("Number of top sources to show", 5, 20, 10)
            fig = create_source_distribution_chart(filtered_df, top_n_sources)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("No data available for the selected filters.")
    
    with tab4:
        st.header("Word Frequency in Titles")
        if not filtered_df.empty:
            top_n_words = st.slider("Number of top words to show", 10, 50, 20)
            fig = create_word_frequency_chart(filtered_df, top_n_words)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("No data available for the selected filters.")
    
    with tab5:
        st.header("Data Sample")
        if not filtered_df.empty:
            sample_size = st.slider("Sample size", 10, 1000, 100)
            sample_df = filtered_df.sample(n=min(sample_size, len(filtered_df)), random_state=42)
            
            # Display key columns
            display_columns = ['title', 'journal', 'source_x', 'publication_year', 'authors']
            available_columns = [col for col in display_columns if col in sample_df.columns]
            
            st.dataframe(
                sample_df[available_columns],
                use_container_width=True,
                height=400
            )
            
            # Download button
            csv = sample_df.to_csv(index=False)
            st.download_button(
                label="📥 Download Sample Data as CSV",
                data=csv,
                file_name=f'cord19_sample_{len(sample_df)}_rows.csv',
                mime='text/csv'
            )
        else:
            st.warning("No data available for the selected filters.")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>🔬 CORD-19 Data Explorer | Built with Streamlit</p>
        <p>Dataset: CORD-19 COVID-19 Research Papers Metadata</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
