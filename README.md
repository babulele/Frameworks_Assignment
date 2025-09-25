# CORD-19 Data Explorer

A comprehensive data analysis and visualization project exploring COVID-19 research papers from the CORD-19 dataset.

## 📊 Project Overview

This project provides a complete data science workflow for analyzing the CORD-19 COVID-19 research papers dataset, including:

- **Data Loading & Exploration**: Understanding dataset structure and quality
- **Data Cleaning & Preparation**: Handling missing data and creating new features
- **Data Analysis & Visualization**: Generating insights and creating visualizations
- **Interactive Web Application**: Streamlit app for exploring the data

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- Required packages (see requirements.txt)

### Installation
```bash
pip install -r requirements.txt
```

### Data Setup
The project includes a sample dataset (`metadata_sample.csv`) for demonstration. For the full analysis:

1. **Download the full dataset** from [Kaggle CORD-19](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)
2. **Place `metadata.csv`** in the project directory
3. **Run the setup script**: `python setup_data.py`

**Note**: The full dataset (~1M rows) is too large for GitHub. Use the sample data for testing or download the full dataset locally.

### Running the Analysis
1. **Part 1: Data Exploration**
   ```bash
   python part1_data_exploration.py
   ```

2. **Part 2: Data Cleaning**
   ```bash
   python part2_data_cleaning.py
   ```

3. **Part 3: Analysis & Visualization**
   ```bash
   python part3_analysis_visualization.py
   ```

4. **Part 4: Streamlit App**
   ```bash
   streamlit run streamlit_app.py
   ```

## 📁 Project Structure

```
├── metadata.csv                 # Original dataset
├── metadata_cleaned.csv         # Cleaned dataset
├── metadata_sample.csv          # Sample dataset (10K rows)
├── part1_data_exploration.py   # Data exploration script
├── part2_data_cleaning.py       # Data cleaning script
├── part3_analysis_visualization.py  # Analysis & visualization
├── streamlit_app.py            # Streamlit web application
├── requirements.txt             # Python dependencies
├── README.md                   # This file
└── Generated Visualizations:
    ├── publications_over_time.png
    ├── top_journals.png
    ├── title_wordcloud.png
    └── source_distribution.png
```

## 🔍 Key Findings

- **Scale**: Over 1 million COVID-19 research papers analyzed
- **Sources**: WHO dominates with 42.6% of papers
- **Journals**: 54,993 unique journals publishing COVID-19 research
- **Content**: Titles emphasize "covid", "pandemic", "patients", "health"
- **Coverage**: 77.7% of papers have abstracts

## 🎛️ Streamlit App Features

- **Interactive Filters**: Year range, sources, journals, abstract availability
- **Dynamic Visualizations**: Publications over time, top journals, source distribution
- **Word Analysis**: Most frequent words in paper titles
- **Data Sampling**: Download filtered data samples
- **Real-time Updates**: All visualizations update based on filters

## 📈 Visualizations

1. **Publications Over Time**: Line chart showing research trends
2. **Top Journals**: Bar chart of most active journals
3. **Source Distribution**: Pie chart of paper sources
4. **Word Frequency**: Bar chart of most common words in titles
5. **Word Cloud**: Visual representation of title content

## 🛠️ Technical Details

- **Data Processing**: Pandas for data manipulation
- **Visualization**: Matplotlib, Seaborn, Plotly for interactive charts
- **Web App**: Streamlit for interactive dashboard
- **Text Analysis**: WordCloud for title analysis
- **Caching**: Streamlit caching for performance

## 📊 Dataset Information

- **Source**: CORD-19 COVID-19 Research Papers Metadata
- **Size**: 1,056,660 papers with 19+ columns
- **Time Range**: 1900-2024 (with recent focus)
- **Content**: Titles, abstracts, authors, journals, publication dates

## 🎯 Learning Objectives Achieved

- ✅ Practice loading and exploring real-world datasets
- ✅ Learn basic data cleaning techniques
- ✅ Create meaningful visualizations
- ✅ Build interactive web applications
- ✅ Present data insights effectively

## 📝 Notes

- The full dataset is large (~1M rows), so a sample dataset is also provided
- All visualizations are saved as high-resolution PNG files
- The Streamlit app includes interactive filtering and real-time updates
- Code is well-documented with clear comments and structure

## 🤝 Contributing

This is a learning project demonstrating data science workflow. Feel free to use as a reference or starting point for similar projects.

## 📄 License

This project is for educational purposes as part of the Python Frameworks Assignment.
