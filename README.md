# Top Mentor Data Science Assignments & Projects

Complete, runnable code submissions organized by subject for **Python**, **Machine Learning**, **SQL**, and **Power BI**.

## Repository Structure

```text
Assignments/
├── 01_Python/
│   ├── Assignments/
│   │   ├── 01_Python_Fundamentals_Loops_Conditions.ipynb
│   │   ├── 02_Data_Structures_Strings_Functions.ipynb
│   │   ├── 03_OOP_File_Exception_Modules.ipynb
│   │   └── 04_NumPy_Pandas_Matplotlib.ipynb
│   └── Projects/
│       ├── 01_Send_Email_Python/
│       ├── 02_Business_Name_Generator/
│       ├── 03_Bluetooth_Device_Finder/
│       ├── 04_QR_Code_Generator_Scanner/
│       ├── 05_AI_Chatbot_Python/
│       └── 06_AI_Resume_Screening_System/      # Full 6-module Streamlit App + sample resumes
├── 02_Machine_Learning/
│   ├── Assignments/
│   │   ├── 01_Data_Preprocessing_Feature_Engineering.ipynb
│   │   ├── 02_Linear_and_Lasso_Regression.ipynb
│   │   ├── 03_KNN_SVM_Classification_Tuning.ipynb
│   │   └── 04_NLP_Text_Classification_Sentiment_Spam.ipynb
│   └── Projects/
│       └── Laptop_Price_Prediction_With_Chatbot/  # Old & New Laptop Linear Regression + Login + Chatbot
├── 03_SQL/
│   ├── 01_Database_Schema_and_CRUD.sql
│   ├── 02_Keys_Relationships_and_Functions.sql
│   ├── 03_Joins_Subqueries_and_Views.sql
│   └── 04_Window_Functions_CASE_Indexes_Triggers.sql
└── 04_Power_BI/
    ├── sales_dataset.csv
    ├── dax_measures.dax
    ├── powerbi_python_script.py
    └── Power_BI_Dashboard_Build_Guide.md
```

## Quick Start Commands

### 1. Run AI-Powered Resume Screening System
```bash
cd 01_Python/Projects/06_AI_Resume_Screening_System
pip install -r requirements.txt
streamlit run app.py
```
*(Test immediately using the 3 resumes inside `sample_resumes/`.)*

### 2. Run Laptop Price Prediction with Chatbot
```bash
cd 02_Machine_Learning/Projects/Laptop_Price_Prediction_With_Chatbot
pip install -r requirements.txt
python train_model.py
streamlit run app.py
```
*(Demo login: `demo` / `demo123`, or register a new user.)*

### 3. Push Everything to GitHub (`github.com/vinaydataanalystt/Assignments`)
```bash
cd Assignments
git init
git add .
git commit -m "Add complete Python, Machine Learning, SQL, and Power BI assignments and projects"
git branch -M main
git remote add origin https://github.com/vinaydataanalystt/Assignments.git
git push -u origin main
```
