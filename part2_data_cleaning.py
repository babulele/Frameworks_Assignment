#!/usr/bin/env python3
"""
Data Cleaning and Preparation
CORD-19 Dataset Analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import re

def main():
    print("=" * 60)
    print("Data Cleaning and Preparation")
    print("=" * 60)
    
    # Load the data
    print("\n1. LOADING DATA...")
    print("-" * 30)
    try:
        df = pd.read_csv('metadata.csv', low_memory=False)
        print(f"✓ Successfully loaded metadata.csv")
        print(f"Original shape: {df.shape}")
    except Exception as e:
        print(f"✗ Error loading data: {e}")
        return
    
    # Create a copy for cleaning
    df_cleaned = df.copy()
    
    # Handle missing data
    print("\n2. HANDLING MISSING DATA")
    print("-" * 30)
    
    # Analyze missing data patterns
    missing_analysis = df_cleaned.isnull().sum()
    missing_percentage = (missing_analysis / len(df_cleaned)) * 100
    
    print("Missing data analysis:")
    missing_df = pd.DataFrame({
        'Column': missing_analysis.index,
        'Missing_Count': missing_analysis.values,
        'Missing_Percentage': missing_percentage.values
    }).sort_values('Missing_Percentage', ascending=False)
    
    print(missing_df.to_string(index=False))
    
    # Strategy for handling missing data
    print("\n📋 MISSING DATA STRATEGY:")
    print("-" * 30)
    
    # 1. Drop columns with >90% missing data (not useful for analysis)
    high_missing_cols = missing_df[missing_df['Missing_Percentage'] > 90]['Column'].tolist()
    print(f"• Dropping columns with >90% missing: {high_missing_cols}")
    df_cleaned = df_cleaned.drop(columns=high_missing_cols)
    
    # 2. Handle columns with moderate missing data
    moderate_missing = missing_df[(missing_df['Missing_Percentage'] > 50) & 
                                 (missing_df['Missing_Percentage'] <= 90)]['Column'].tolist()
    print(f"• Columns with 50-90% missing: {moderate_missing}")
    
    # For these columns, we'll keep them but note the limitations
    for col in moderate_missing:
        if col in df_cleaned.columns:
            print(f"  - {col}: {missing_df[missing_df['Column'] == col]['Missing_Percentage'].iloc[0]:.1f}% missing")
    
    # 3. Handle important columns with some missing data
    important_cols = ['abstract', 'journal', 'authors']
    for col in important_cols:
        if col in df_cleaned.columns:
            missing_pct = (df_cleaned[col].isnull().sum() / len(df_cleaned)) * 100
            print(f"• {col}: {missing_pct:.1f}% missing")
    
    # Convert dates to datetime format
    print("\n3. CONVERTING DATES TO DATETIME")
    print("-" * 35)
    
    if 'publish_time' in df_cleaned.columns:
        print("Converting publish_time to datetime...")
        
        # Check current format
        sample_dates = df_cleaned['publish_time'].dropna().head(5)
        print(f"Sample dates before conversion: {sample_dates.tolist()}")
        
        # Convert to datetime, handling various formats
        df_cleaned['publish_time'] = pd.to_datetime(df_cleaned['publish_time'], errors='coerce')
        
        # Check conversion results
        valid_dates = df_cleaned['publish_time'].notna().sum()
        print(f"✓ Successfully converted {valid_dates:,} dates")
        print(f"✗ Failed to convert {df_cleaned['publish_time'].isna().sum():,} dates")
        
        # Show date range
        if valid_dates > 0:
            min_date = df_cleaned['publish_time'].min()
            max_date = df_cleaned['publish_time'].max()
            print(f"Date range: {min_date} to {max_date}")
    else:
        print("No publish_time column found")
    
    # Extract year for time-based analysis
    print("\n4. EXTRACTING YEAR FOR TIME-BASED ANALYSIS")
    print("-" * 45)
    
    if 'publish_time' in df_cleaned.columns:
        df_cleaned['publication_year'] = df_cleaned['publish_time'].dt.year
        
        # Analyze year distribution
        year_counts = df_cleaned['publication_year'].value_counts().sort_index()
        print("Publication year distribution:")
        print(year_counts.head(10))
        
        # Check for reasonable years (1900-2024)
        valid_years = df_cleaned[(df_cleaned['publication_year'] >= 1900) & 
                                (df_cleaned['publication_year'] <= 2024)]['publication_year']
        print(f"\nPapers with valid years (1900-2024): {len(valid_years):,}")
        
        # Show year range
        if len(valid_years) > 0:
            print(f"Year range: {valid_years.min()} to {valid_years.max()}")
    else:
        print("No publish_time column available for year extraction")
    
    # Create new columns
    print("\n5. CREATING NEW COLUMNS")
    print("-" * 25)
    
    # Abstract word count
    if 'abstract' in df_cleaned.columns:
        print("Creating abstract word count...")
        df_cleaned['abstract_word_count'] = df_cleaned['abstract'].apply(
            lambda x: len(str(x).split()) if pd.notna(x) and str(x).strip() != '' else 0
        )
        
        # Analyze word count distribution
        word_count_stats = df_cleaned['abstract_word_count'].describe()
        print("Abstract word count statistics:")
        print(word_count_stats)
        
        # Papers with abstracts
        papers_with_abstracts = (df_cleaned['abstract_word_count'] > 0).sum()
        print(f"Papers with abstracts: {papers_with_abstracts:,}")
    
    # Title word count
    if 'title' in df_cleaned.columns:
        print("\nCreating title word count...")
        df_cleaned['title_word_count'] = df_cleaned['title'].apply(
            lambda x: len(str(x).split()) if pd.notna(x) and str(x).strip() != '' else 0
        )
        
        title_word_stats = df_cleaned['title_word_count'].describe()
        print("Title word count statistics:")
        print(title_word_stats)
    
    # Author count
    if 'authors' in df_cleaned.columns:
        print("\nCreating author count...")
        df_cleaned['author_count'] = df_cleaned['authors'].apply(
            lambda x: len(str(x).split(';')) if pd.notna(x) and str(x).strip() != '' else 0
        )
        
        author_count_stats = df_cleaned['author_count'].describe()
        print("Author count statistics:")
        print(author_count_stats)
    
    # Create a binary indicator for papers with abstracts
    if 'abstract' in df_cleaned.columns:
        df_cleaned['has_abstract'] = df_cleaned['abstract'].notna() & (df_cleaned['abstract'].str.strip() != '')
        has_abstract_count = df_cleaned['has_abstract'].sum()
        print(f"\nPapers with abstracts: {has_abstract_count:,} ({has_abstract_count/len(df_cleaned)*100:.1f}%)")
    
    # Data quality summary
    print("\n6. DATA QUALITY SUMMARY")
    print("-" * 25)
    print(f"Original dataset shape: {df.shape}")
    print(f"Cleaned dataset shape: {df_cleaned.shape}")
    print(f"Columns removed: {df.shape[1] - df_cleaned.shape[1]}")
    
    # Check for duplicates
    duplicates = df_cleaned.duplicated().sum()
    print(f"Duplicate rows: {duplicates}")
    
    # Final missing data check
    final_missing = df_cleaned.isnull().sum()
    print(f"\nFinal missing data summary:")
    for col in final_missing[final_missing > 0].index:
        pct = (final_missing[col] / len(df_cleaned)) * 100
        print(f"  - {col}: {final_missing[col]:,} ({pct:.1f}%)")
    
    # Save cleaned dataset
    print("\n7. SAVING CLEANED DATASET")
    print("-" * 30)
    try:
        df_cleaned.to_csv('metadata_cleaned.csv', index=False)
        print("✓ Saved cleaned dataset as 'metadata_cleaned.csv'")
        
        # Also save a sample for quick testing
        sample_size = min(10000, len(df_cleaned))
        df_sample = df_cleaned.sample(n=sample_size, random_state=42)
        df_sample.to_csv('metadata_sample.csv', index=False)
        print(f"✓ Saved sample dataset ({sample_size:,} rows) as 'metadata_sample.csv'")
        
    except Exception as e:
        print(f"✗ Error saving dataset: {e}")
    
    print("\n" + "=" * 60)
    print("Data Cleaning and Preparation COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    
    return df_cleaned

if __name__ == "__main__":
    cleaned_df = main()
