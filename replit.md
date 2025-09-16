# Creative Data Analysis Dashboard

## Overview

This is a Streamlit-based creative data analysis dashboard that provides AI-powered insights and interactive visualizations for project data. The application combines automated data processing, intelligent chatbot functionality, and comprehensive visualization capabilities to help users understand and analyze their creative project datasets.

The system processes various data types (numeric, categorical, datetime) and provides multiple analysis perspectives including statistical insights, trend analysis, and AI-generated recommendations through OpenAI integration.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: Streamlit for web interface
- **Visualization**: Plotly for interactive charts and graphs
- **Layout**: Wide layout with expandable sidebar for navigation
- **Session Management**: Streamlit session state for maintaining user progress and quiz functionality

### Backend Architecture
- **Data Processing**: Pandas-based ETL pipeline with automatic data type detection and preprocessing
- **AI Integration**: OpenAI API client for generating insights and chatbot responses
- **Modular Design**: Separated concerns across specialized classes:
  - `DataProcessor`: Handles data cleaning, preprocessing, and type conversion
  - `AIChatbot`: Manages AI-powered conversations about data
  - `InsightsGenerator`: Creates automated analysis and recommendations
  - `VisualizationGenerator`: Produces interactive charts and dashboards

### Data Processing Pipeline
- **Automatic Type Detection**: Identifies date, numeric, and categorical columns
- **Data Cleaning**: Handles missing values, type conversions, and text normalization
- **Statistical Analysis**: Generates descriptive statistics and pattern recognition
- **Temporal Analysis**: Processes time-series data when date columns are detected

### AI and Analytics Engine
- **Context-Aware Chatbot**: Provides data-specific responses using dataset summaries
- **Automated Insights**: Generates key findings, trends, and recommendations
- **Multi-Modal Analysis**: Combines statistical analysis with AI-generated insights

### Visualization System
- **Chart Types**: Time series, categorical distributions, correlation heatmaps, scatter plots, box plots
- **Interactive Features**: Plotly-based charts with zoom, filter, and hover capabilities
- **Responsive Design**: Charts adapt to different data types and structures

## External Dependencies

### Core Libraries
- **Streamlit**: Web application framework and UI components
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing operations
- **Plotly**: Interactive visualization library

### AI Services
- **OpenAI API**: GPT models for chatbot functionality and insight generation
- **Environment Variables**: `OPENAI_API_KEY` required for AI features

### Data Processing
- **DateTime Handling**: Built-in pandas datetime processing
- **Statistical Analysis**: Pandas describe() and statistical functions
- **Data Type Detection**: Automatic inference of column types

### Visualization Dependencies
- **Plotly Express**: High-level plotting interface
- **Plotly Graph Objects**: Low-level chart customization
- **Subplots**: Multi-panel visualization support

### Development Environment
- **Python 3.x**: Runtime environment
- **JSON**: Configuration and data serialization
- **OS Module**: Environment variable access