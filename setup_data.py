#!/usr/bin/env python3
"""
Data Setup Script for CORD-19 Analysis
This script helps users set up the data for the CORD-19 analysis project.
"""

import os
import requests
import zipfile
import pandas as pd
from pathlib import Path

def download_cord19_data():
    """
    Download the CORD-19 metadata.csv file from Kaggle
    Note: This requires Kaggle API credentials
    """
    print("🔽 Setting up CORD-19 data...")
    
    # Check if data already exists
    if os.path.exists('metadata.csv'):
        print("✅ metadata.csv already exists")
        return True
    
    print("""
    To download the full CORD-19 dataset:
    
    1. Go to: https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge
    2. Download the metadata.csv file
    3. Place it in this directory
    
    OR use the sample data (metadata_sample.csv) that's already included.
    """)
    
    return False

def create_sample_data():
    """
    Create a sample dataset if the full dataset is not available
    """
    print("📊 Creating sample data...")
    
    if os.path.exists('metadata_sample.csv'):
        print("✅ Sample data already exists")
        return True
    
    # Create a small sample for demonstration
    sample_data = {
        'cord_uid': ['sample1', 'sample2', 'sample3'],
        'title': ['Sample COVID-19 Paper 1', 'Sample COVID-19 Paper 2', 'Sample COVID-19 Paper 3'],
        'abstract': ['This is a sample abstract about COVID-19 research.', 
                     'Another sample abstract about pandemic response.',
                     'Third sample abstract about vaccine development.'],
        'journal': ['Sample Journal 1', 'Sample Journal 2', 'Sample Journal 3'],
        'source_x': ['WHO', 'Medline', 'PMC'],
        'publish_time': ['2020-01-01', '2020-02-01', '2020-03-01'],
        'authors': ['Author A, Author B', 'Author C, Author D', 'Author E, Author F']
    }
    
    df = pd.DataFrame(sample_data)
    df.to_csv('metadata_sample.csv', index=False)
    print("✅ Created sample data (metadata_sample.csv)")
    return True

def setup_project():
    """
    Set up the project structure
    """
    print("🚀 Setting up CORD-19 Analysis Project...")
    
    # Create necessary directories
    os.makedirs('data', exist_ok=True)
    os.makedirs('visualizations', exist_ok=True)
    
    print("✅ Project structure created")
    
    # Check for required files
    required_files = [
        'part1_data_exploration.py',
        'part2_data_cleaning.py', 
        'part3_analysis_visualization.py',
        'streamlit_app.py',
        'requirements.txt',
        'README.md'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print(f"⚠️  Missing files: {missing_files}")
    else:
        print("✅ All required files present")
    
    return len(missing_files) == 0

def main():
    """
    Main setup function
    """
    print("=" * 60)
    print("CORD-19 Data Analysis Project Setup")
    print("=" * 60)
    
    # Setup project structure
    setup_project()
    
    # Try to download data
    if not download_cord19_data():
        print("\n📝 Note: Full dataset not available, using sample data")
        create_sample_data()
    
    print("\n" + "=" * 60)
    print("Setup Complete!")
    print("=" * 60)
    print("""
    Next steps:
    1. Install dependencies: pip install -r requirements.txt
    2. Run the analysis: python part1_data_exploration.py
    3. Start the Streamlit app: streamlit run streamlit_app.py
    
    For the full dataset:
    - Download from Kaggle: https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge
    - Place metadata.csv in this directory
    - Run the analysis scripts
    """)

if __name__ == "__main__":
    main()
