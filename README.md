# Medical Assistant (MedBot)

An AI-powered medical assistant that provides information about heart disease, diabetes, and cancer using local databases and web search capabilities.

## Features

- **Database Queries**: Query local SQLite databases for heart disease, diabetes, and cancer data
- **Web Search**: Search for medical information online for symptoms, definitions, and cures
- **AI Agent**: Powered by OpenAI agents for intelligent responses
- **Logging**: Integrated with Logfire for monitoring and tracing

## Project Structure

```
MedicalAssit/
├── src/
│   └── main.py              # Main application file
├── data/
│   ├── csv_xlsx/            # Original CSV data files
│   │   ├── cancer.csv
│   │   ├── diabetes.csv
│   │   └── heart.csv
│   └── sql/                 # SQLite database files
│       ├── cancer.db
│       ├── diabetes.db
│       └── heart_disease.db
├── .env                     # Environment variables
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Database Schema

### Heart Disease Database
- **Table**: `heart_disease`
- **Columns**: age, sex (1=male, 0=female), cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal, target

### Cancer Database
- **Table**: `cancer`
- **Columns**: Age, Gender (1=male, 0=female), BMI, Smoking, GeneticRisk, PhysicalActivity, AlcoholIntake, CancerHistory, Diagnosis

### Diabetes Database
- **Table**: `diabetes`
- **Columns**: Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age, Outcome

## Setup

### Prerequisites
- Python 3.8+
- Virtual environment (recommended)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd MedicalAssit
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv env
   # On Windows
   env\Scripts\activate
   # On macOS/Linux
   source env/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Create a `.env` file in the root directory with:
   ```env
   MODEL_NAME=your_model_name
   API_KEY=your_api_key
   OPENAI_API_KEY=your_openai_api_key
   BASE_URL=your_base_url
   GOOGLE_KEY=your_google_search_api_key
   ```

## Usage

### Running the Application

```bash
cd src
python main.py
```

### Example Interactions

1. **Database Queries**:
   - "Show me heart disease data for patients over 50"
   - "What's the diabetes rate in the database?"
   - "Find cancer patients with high BMI"

2. **Web Search Queries**:
   - "What are the symptoms of diabetes?"
   - "Define heart disease"
   - "What is the cure for cancer?"

### Sample Commands

```python
# Heart disease query
"SELECT * FROM heart_disease WHERE age > 50 LIMIT 10"

# Diabetes analysis
"SELECT AVG(Glucose) FROM diabetes WHERE Outcome = 1"

# Cancer risk factors
"SELECT * FROM cancer WHERE GeneticRisk > 0.5"
```

## Sample Analysis Questions

### Combined Questions (Cross-Dataset Analysis)
- How does the average age of diagnosed patients compare between diabetes, heart disease, and cancer datasets?
- Which condition shows a stronger correlation with BMI among diagnosed patients?
- How does gender influence diagnosis rates across diabetes, heart disease, and cancer datasets?
- What percentage of patients diagnosed with each disease have high-risk lifestyle factors (e.g., smoking in cancer, high cholesterol in heart disease, high glucose in diabetes)?
- Are there common indicators (e.g., BMI, age) that appear elevated in all three diagnosed groups?

### Diabetes Dataset Specific Questions
- What is the average glucose level for diabetic vs non-diabetic patients?
- How many pregnancies do diabetic patients typically have compared to non-diabetics?
- What is the relationship between insulin levels and diabetes diagnosis?
- Does age have a significant impact on the diabetes outcome?

### Heart Disease Dataset Specific Questions
- What is the distribution of chest pain types among patients with heart disease?
- How does resting blood pressure differ between patients with and without heart disease?
- Is exercise-induced angina more common in patients diagnosed with heart disease?
- How does the maximum heart rate achieved (thalach) vary between males and females?

### Cancer Risk Dataset Specific Questions
- How many patients diagnosed with cancer have a history of smoking?
- Does physical activity reduce the likelihood of cancer diagnosis in this dataset?
- What is the average BMI for patients with a positive cancer diagnosis?
- How does genetic risk influence cancer diagnosis rates?



## Key Dependencies

- **openai-agents**: AI agent framework
- **openai**: OpenAI API client
- **pydantic**: Data validation
- **sqlite3**: Database operations
- **requests**: HTTP requests
- **beautifulsoup4**: Web scraping
- **python-dotenv**: Environment variable management
- **logfire**: Logging and monitoring
- **google-search-results**: Web search API

## Features in Detail

### AI Agent Capabilities
- Analyzes user questions to determine appropriate data source
- Generates SQL queries for database searches
- Performs web searches for medical definitions, symptoms, and cures
- Provides human-readable responses based on data analysis

### Database Tools
- **HeartDiseaseDBTool**: Query heart disease database
- **CancerDBTool**: Query cancer database  
- **DiabetesDBTool**: Query diabetes database

### Web Search Tool
- Automatically triggered for medical keywords: "definition", "symptoms", "cure"
- Uses Google Search API via SerpAPI
- Extracts and processes web content

## Configuration

### Environment Variables
- `MODEL_NAME`: AI model to use
- `API_KEY`: API key for the AI service
- `OPENAI_API_KEY`: OpenAI API key
- `BASE_URL`: Base URL for AI service
- `GOOGLE_KEY`: Google Search API key

### Logging
The application uses Logfire for comprehensive logging and tracing of AI agent interactions.

## Development

### Adding New Databases
1. Add CSV data to `data/csv_xlsx/`
2. Create SQLite database in `data/sql/`
3. Add new database tool function in `main.py`
4. Register the tool with the agent

### Extending Search Capabilities
Modify the `search()` function to add new search triggers or enhance web scraping capabilities.

## Troubleshooting

### Common Issues
1. **Database not found**: Ensure database files exist in `data/sql/`
2. **API key errors**: Verify all environment variables are set correctly
3. **Import errors**: Ensure all dependencies are installed via `pip install -r requirements.txt`

### Debug Mode
The application includes comprehensive logging. Check console output for detailed execution traces.

## License

This project is for educational and research purposes.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support

For issues and questions, please create an issue in the repository or contact the development team.