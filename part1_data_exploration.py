#!/usr/bin/env python3
"""
Data Loading and Basic Exploration
CORD-19 Dataset Analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

def main():
    print("=" * 60)
    print("Data Loading and Basic Exploration")
    print("=" * 60)
    
    # Load the data
    print("\n1. LOADING DATA...")
    print("-" * 30)
    try:
        # Try to load the full dataset first
        print("Attempting to load full dataset...")
        df = pd.read_csv('metadata.csv', low_memory=False)
        print(f"✓ Successfully loaded metadata.csv")
    except Exception as e:
        print(f"✗ Error loading full dataset: {e}")
        print("Trying to load a sample of the data...")
        try:
            # Load first 100,000 rows as a sample
            df = pd.read_csv('metadata.csv', nrows=100000, low_memory=False)
            print(f"✓ Successfully loaded sample of metadata.csv ({len(df):,} rows)")
        except Exception as e2:
            print(f"✗ Error loading sample data: {e2}")
            return
    
    # Basic data structure
    print("\n2. DATA STRUCTURE AND DIMENSIONS")
    print("-" * 40)
    print(f"Dataset shape: {df.shape}")
    print(f"Number of rows: {df.shape[0]:,}")
    print(f"Number of columns: {df.shape[1]}")
    
    # Column information
    print("\n3. COLUMN INFORMATION")
    print("-" * 25)
    print("\nColumn names and data types:")
    print(df.dtypes)
    
    # First few rows
    print("\n4. FIRST FEW ROWS")
    print("-" * 20)
    print("\nFirst 5 rows:")
    print(df.head())
    
    # Missing values analysis
    print("\n5. MISSING VALUES ANALYSIS")
    print("-" * 30)
    missing_values = df.isnull().sum()
    missing_percentage = (missing_values / len(df)) * 100
    
    missing_df = pd.DataFrame({
        'Column': missing_values.index,
        'Missing_Count': missing_values.values,
        'Missing_Percentage': missing_percentage.values
    }).sort_values('Missing_Percentage', ascending=False)
    
    print("\nMissing values by column:")
    print(missing_df.to_string(index=False))
    
    # Identify columns with high missing values
    high_missing = missing_df[missing_df['Missing_Percentage'] > 50]
    if not high_missing.empty:
        print(f"\n  Columns with >50% missing values:")
        for _, row in high_missing.iterrows():
            print(f"   - {row['Column']}: {row['Missing_Percentage']:.1f}%")
    
    # Basic statistics for numerical columns
    print("\n6. BASIC STATISTICS")
    print("-" * 25)
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    if len(numerical_cols) > 0:
        print(f"\nNumerical columns: {list(numerical_cols)}")
        print("\nDescriptive statistics for numerical columns:")
        print(df[numerical_cols].describe())
    else:
        print("No numerical columns found.")
    
    # String columns analysis
    print("\n7. STRING COLUMNS ANALYSIS")
    print("-" * 30)
    string_cols = df.select_dtypes(include=['object']).columns
    print(f"String columns: {list(string_cols)}")
    
    for col in string_cols[:5]:  # Analyze first 5 string columns
        if col in df.columns:
            print(f"\n{col}:")
            print(f"  - Unique values: {df[col].nunique()}")
            print(f"  - Most common value: {df[col].mode().iloc[0] if not df[col].mode().empty else 'N/A'}")
            print(f"  - Sample values: {df[col].dropna().iloc[0] if not df[col].dropna().empty else 'N/A'}")
    
    # Date columns analysis
    print("\n8. DATE COLUMNS ANALYSIS")
    print("-" * 28)
    date_columns = []
    for col in df.columns:
        if 'date' in col.lower() or 'time' in col.lower():
            date_columns.append(col)
    
    if date_columns:
        print(f"Potential date columns: {date_columns}")
        for col in date_columns:
            if col in df.columns:
                print(f"\n{col}:")
                print(f"  - Non-null values: {df[col].notna().sum()}")
                print(f"  - Sample values: {df[col].dropna().head(3).tolist()}")
    else:
        print("No obvious date columns found.")
    
    # Key insights
    print("\n9. KEY INSIGHTS")
    print("-" * 15)
    print(f"• Total papers: {df.shape[0]:,}")
    print(f"• Total features: {df.shape[1]}")
    print(f"• Columns with missing data: {(missing_values > 0).sum()}")
    print(f"• Columns with >50% missing: {len(high_missing)}")
    
    if 'title' in df.columns:
        print(f"• Papers with titles: {df['title'].notna().sum():,}")
    if 'abstract' in df.columns:
        print(f"• Papers with abstracts: {df['abstract'].notna().sum():,}")
    
    print("\n" + "=" * 60)
    print("Data Loading and Basic Exploration COMPLETED SUCCESSFULLY!")
    print("=" * 60)

if __name__ == "__main__":
    main()