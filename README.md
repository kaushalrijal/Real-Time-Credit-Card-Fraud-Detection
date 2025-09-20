# Realtime Credit Card Fraud Detection

A real-time credit card fraud detection system that blocks suspicious transactions instantly. Built with an adaptive MLOps framework to handle class imbalance, concept drift, and evolving fraud patterns for scalable, reliable protection.

# Project Organization

```
realtime_credit_card_fraud_detection/
├── LICENSE     
├── README.md                  
├── Makefile                     # Makefile with commands like `make data` or `make train`                   
├── configs                      # Config files (models and training hyperparameters)
│   └── model1.yaml              
│
├── data                         
│   ├── external                 # Data from third party sources.
│   ├── interim                  # Intermediate data that has been transformed.
│   ├── processed                # The final, canonical data sets for modeling.
│   └── raw                      # The original, immutable data dump.
│
├── docs                         # Project documentation.
│
├── models                       # Trained and serialized models.
│
├── notebooks                    # Jupyter notebooks.
│
├── references                   # Data dictionaries, manuals, and all other explanatory materials.
│
├── reports                      # Generated analysis as HTML, PDF, LaTeX, etc.
│   └── figures                  # Generated graphics and figures to be used in reporting.
│
├── requirements.txt             # The requirements file for reproducing the analysis environment.
└── src                          # Source code for use in this project.
    ├── __init__.py              # Makes src a Python module.
    |
    ├── config                   # App configuration
    │   └──settings.py  
    │
    ├── data                     # Data engineering scripts.
    │   ├── build_features.py    
    │   ├── cleaning.py          
    │   ├── ingestion.py         
    │   ├── labeling.py          
    │   ├── splitting.py         
    │   └── validation.py        
    │
    ├── models                   # ML model engineering (a folder for each model).
    │   └── model1      
    │       ├── dataloader.py    
    │       ├── hyperparameters_tuning.py 
    │       ├── model.py         
    │       ├── predict.py       
    │       ├── preprocessing.py 
    │       └── train.py         
    │
    └── visualization        # Scripts to create exploratory and results oriented visualizations.
        ├── evaluation.py        
        └── exploration.py       
```

---

<p><small>Project based on the <a target="_blank" href="https://github.com/Chim-SO/cookiecutter-mlops/">cookiecutter MLOps project template</a>
that is originally based on <a target="_blank" href="https://drivendata.github.io/cookiecutter-data-science/">cookiecutter data science project template</a>. 
#cookiecuttermlops #cookiecutterdatascience</small></p>

---

## How to set up

#### Prerequisites
- [Python 3.x](https://www.python.org/downloads/) installed  
- [pip](https://pip.pypa.io/en/stable/) installed (comes with Python 3.4+)  

#### Clone the repository

```bash
git clone https://github.com/fuseai-fellowship/Real-Time-Credit-Card-Fraud-Detection.git
cd Real-Time-Credit-Card-Fraud-Detection
```

#### Create a Virtual Environment

```bash
python -m venv .venv
```

#### Activate the Virtual Environment

```bash
# Windows
.\venv\Scripts\Activate

# macOS
source venv/bin/activate
```

#### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configuration & Secrets

This project now centralises runtime configuration in `src/config/settings.py` using [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/).

1. Copy `.env.example` to `.env` and fill in the placeholders.
2. Set any secrets in environment variables for deployment
3. Access configuration anywhere in the codebase with:

```python
from src.config import settings

print(settings.app.environment)
print(settings.database.url)
```

Environment variable names map to nested fields using `__` as a separator. For example, `DATABASE__URL` populates `settings.database.url` and `APP__LOG_LEVEL` sets `settings.app.log_level`.
