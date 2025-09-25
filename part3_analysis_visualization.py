#!/usr/bin/env python3
"""
Part 3: Data Analysis and Visualization
CORD-19 Dataset Analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import re
from wordcloud import WordCloud
import warnings
warnings.filterwarnings('ignore')

# Set style for better-looking plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

def main():
    print("=" * 60)
    print("PART 3: DATA ANALYSIS AND VISUALIZATION")
    print("=" * 60)
    
    # Load the cleaned data
    print("\n1. LOADING CLEANED DATA...")
    print("-" * 35)
    try:
        df = pd.read_csv('metadata_cleaned.csv', low_memory=False)
        print(f"✓ Successfully loaded cleaned dataset")
        print(f"Dataset shape: {df.shape}")
    except Exception as e:
        print(f"✗ Error loading data: {e}")
        return
    
    # Analysis 1: Count papers by publication year
    print("\n2. COUNTING PAPERS BY PUBLICATION YEAR")
    print("-" * 45)
    
    if 'publication_year' in df.columns:
        # Filter for reasonable years (1900-2024)
        valid_years = df[(df['publication_year'] >= 1900) & (df['publication_year'] <= 2024)]
        year_counts = valid_years['publication_year'].value_counts().sort_index()
        
        print("Top 10 years by publication count:")
        print(year_counts.head(10))
        
        print(f"\nTotal papers with valid years: {len(valid_years):,}")
        print(f"Year range: {valid_years['publication_year'].min()} to {valid_years['publication_year'].max()}")
        
        # Create publications over time plot
        print("\n3. CREATING PUBLICATIONS OVER TIME PLOT")
        print("-" * 45)
        
        plt.figure(figsize=(15, 8))
        
        # Plot all years
        plt.subplot(1, 2, 1)
        year_counts.plot(kind='line', marker='o', linewidth=2, markersize=4)
        plt.title('Publications Over Time (All Years)', fontsize=14, fontweight='bold')
        plt.xlabel('Year', fontsize=12)
        plt.ylabel('Number of Publications', fontsize=12)
        plt.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        
        # Plot recent years (2010-2024) for better visibility
        recent_years = year_counts[year_counts.index >= 2010]
        plt.subplot(1, 2, 2)
        recent_years.plot(kind='line', marker='o', linewidth=2, markersize=4, color='red')
        plt.title('Publications Over Time (2010-2024)', fontsize=14, fontweight='bold')
        plt.xlabel('Year', fontsize=12)
        plt.ylabel('Number of Publications', fontsize=12)
        plt.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        
        plt.tight_layout()
        plt.savefig('publications_over_time.png', dpi=300, bbox_inches='tight')
        print("✓ Saved publications over time plot as 'publications_over_time.png'")
        plt.close()
        
    else:
        print("No publication_year column found")
    
    # Analysis 2: Identify top journals
    print("\n4. IDENTIFYING TOP JOURNALS")
    print("-" * 35)
    
    if 'journal' in df.columns:
        # Clean journal names and count
        journal_counts = df['journal'].value_counts().head(20)
        
        print("Top 20 journals by publication count:")
        print(journal_counts)
        
        # Create bar chart of top journals
        print("\n5. CREATING TOP JOURNALS BAR CHART")
        print("-" * 40)
        
        plt.figure(figsize=(15, 10))
        top_15_journals = journal_counts.head(15)
        
        bars = plt.barh(range(len(top_15_journals)), top_15_journals.values, color='skyblue', alpha=0.8)
        plt.yticks(range(len(top_15_journals)), top_15_journals.index)
        plt.xlabel('Number of Publications', fontsize=12)
        plt.ylabel('Journal', fontsize=12)
        plt.title('Top 15 Journals by Publication Count', fontsize=14, fontweight='bold')
        plt.grid(True, alpha=0.3, axis='x')
        
        # Add value labels on bars
        for i, bar in enumerate(bars):
            width = bar.get_width()
            plt.text(width + 50, bar.get_y() + bar.get_height()/2, 
                    f'{int(width):,}', ha='left', va='center', fontsize=10)
        
        plt.tight_layout()
        plt.savefig('top_journals.png', dpi=300, bbox_inches='tight')
        print("✓ Saved top journals chart as 'top_journals.png'")
        plt.close()
        
    else:
        print("No journal column found")
    
    # Analysis 3: Find most frequent words in titles
    print("\n6. FINDING MOST FREQUENT WORDS IN TITLES")
    print("-" * 45)
    
    if 'title' in df.columns:
        # Combine all titles and clean text
        all_titles = ' '.join(df['title'].dropna().astype(str))
        
        # Clean and tokenize
        words = re.findall(r'\b[a-zA-Z]{3,}\b', all_titles.lower())
        
        # Remove common stop words
        stop_words = {'the', 'and', 'for', 'are', 'with', 'from', 'this', 'that', 'was', 'were', 
                     'been', 'have', 'has', 'had', 'will', 'would', 'could', 'should', 'may',
                     'can', 'must', 'shall', 'not', 'but', 'or', 'nor', 'yet', 'so', 'if',
                     'then', 'else', 'when', 'where', 'why', 'how', 'what', 'who', 'which',
                     'study', 'studies', 'analysis', 'results', 'conclusion', 'abstract',
                     'paper', 'article', 'research', 'investigation', 'evaluation', 'assessment'}
        
        filtered_words = [word for word in words if word not in stop_words]
        
        # Count word frequencies
        word_counts = Counter(filtered_words)
        top_words = word_counts.most_common(20)
        
        print("Top 20 most frequent words in titles:")
        for word, count in top_words:
            print(f"  {word}: {count:,}")
        
        # Create word cloud
        print("\n7. GENERATING WORD CLOUD")
        print("-" * 30)
        
        # Prepare text for word cloud
        word_freq_dict = dict(word_counts.most_common(100))
        
        plt.figure(figsize=(15, 10))
        wordcloud = WordCloud(width=1200, height=600, 
                             background_color='white',
                             colormap='viridis',
                             max_words=100,
                             relative_scaling=0.5,
                             random_state=42).generate_from_frequencies(word_freq_dict)
        
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.axis('off')
        plt.title('Word Cloud of Paper Titles', fontsize=16, fontweight='bold', pad=20)
        plt.tight_layout()
        plt.savefig('title_wordcloud.png', dpi=300, bbox_inches='tight')
        print("✓ Saved word cloud as 'title_wordcloud.png'")
        plt.close()
        
    else:
        print("No title column found")
    
    # Analysis 4: Distribution by source
    print("\n8. ANALYZING DISTRIBUTION BY SOURCE")
    print("-" * 40)
    
    if 'source_x' in df.columns:
        source_counts = df['source_x'].value_counts()
        
        print("Paper distribution by source:")
        print(source_counts)
        
        # Create source distribution plot
        print("\n9. CREATING SOURCE DISTRIBUTION PLOT")
        print("-" * 40)
        
        plt.figure(figsize=(15, 8))
        
        # Bar chart for top sources
        top_sources = source_counts.head(15)
        bars = plt.bar(range(len(top_sources)), top_sources.values, color='lightcoral', alpha=0.8)
        plt.xticks(range(len(top_sources)), top_sources.index, rotation=45, ha='right')
        plt.xlabel('Source', fontsize=12)
        plt.ylabel('Number of Papers', fontsize=12)
        plt.title('Distribution of Papers by Source (Top 15)', fontsize=14, fontweight='bold')
        plt.grid(True, alpha=0.3, axis='y')
        
        # Add value labels on bars
        for i, bar in enumerate(bars):
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2, height + 1000,
                    f'{int(height):,}', ha='center', va='bottom', fontsize=9, rotation=90)
        
        plt.tight_layout()
        plt.savefig('source_distribution.png', dpi=300, bbox_inches='tight')
        print("✓ Saved source distribution plot as 'source_distribution.png'")
        plt.close()
        
    else:
        print("No source_x column found")
    
    # Summary statistics
    print("\n10. SUMMARY STATISTICS")
    print("-" * 25)
    
    print(f"Total papers analyzed: {len(df):,}")
    
    if 'publication_year' in df.columns:
        valid_papers = df[(df['publication_year'] >= 1900) & (df['publication_year'] <= 2024)]
        print(f"Papers with valid publication years: {len(valid_papers):,}")
    
    if 'journal' in df.columns:
        unique_journals = df['journal'].nunique()
        print(f"Unique journals: {unique_journals:,}")
    
    if 'source_x' in df.columns:
        unique_sources = df['source_x'].nunique()
        print(f"Unique sources: {unique_sources:,}")
    
    if 'abstract' in df.columns:
        papers_with_abstracts = df['abstract'].notna().sum()
        print(f"Papers with abstracts: {papers_with_abstracts:,} ({papers_with_abstracts/len(df)*100:.1f}%)")
    
    print("\n" + "=" * 60)
    print("PART 3 COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    print("Generated visualizations:")
    print("  - publications_over_time.png")
    print("  - top_journals.png") 
    print("  - title_wordcloud.png")
    print("  - source_distribution.png")

if __name__ == "__main__":
    main()

