# AI Code Reviewer

<p align="center">
  <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg" width="90">
  <img src="https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/pytorch.svg" width="90">
  <img src="https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/streamlit.svg" width="90">
</p>

<p align="center">
  <b>AI-Powered Python Code Analysis Platform</b>
</p>

---

## Overview

AI Code Reviewer is a Streamlit-based web application that analyzes Python code using static analysis and AI models. The platform performs syntax validation, complexity analysis, security scanning, bug detection, optimization suggestions, and generates AI-powered code explanations using HuggingFace transformers.

---

## Features

- AI-powered code explanation
- Python syntax validation
- Complexity analysis
- Security scanning using Bandit
- Bug detection system
- Optimization suggestions
- Interactive dashboard
- File upload and live code analysis

---

## Technologies Used

- Python
- Streamlit
- HuggingFace Transformers
- PyTorch
- AST Parsing
- Radon
- Bandit
- Plotly
- Pandas

---

## Project Structure

```bash
AI_Code_Reviewer/
│
├── app.py
├── requirements.txt
├── README.md
│
├── utils/
│   ├── parser.py
│   ├── complexity.py
│   ├── security.py
│   ├── bug_detector.py
│   └── optimizer.py
│
├── models/
│   └── codebert_model.py
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/ahsansabeeh910/AI_Code_Reviewer.git
```

### Move into Project Folder

```bash
cd AI_Code_Reviewer
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
streamlit run app.py --server.fileWatcherType none
```

---

## How It Works

1. User uploads or pastes Python code  
2. AST parser validates syntax  
3. Radon analyzes code complexity  
4. Bandit scans security vulnerabilities  
5. Bug detector identifies possible issues  
6. AI model generates code explanation  
7. Dashboard displays analysis results  

---

## Future Improvements

- Multi-language support  
- GitHub repository analysis  
- AI refactoring suggestions  
- Automatic test case generation  
- VS Code extension  

---

## Author

### Sabeeh Ahsan  
Jaypee Institute of Information Technology
