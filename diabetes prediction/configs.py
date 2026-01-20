"""
Configuration file for the medical fuzzy system
"""

# Input ranges for symptoms
SYMPTOM_RANGES = {
    'blood_sugar': {'min': 70, 'max': 300},  # mg/dL
    'blood_pressure_systolic': {'min': 90, 'max': 200},  # mmHg
    'blood_pressure_diastolic': {'min': 60, 'max': 120},  # mmHg
    'bmi': {'min': 15, 'max': 40},  # kg/m²
    'age': {'min': 0, 'max': 100},  # years
}

# Disease thresholds
DISEASE_THRESHOLDS = {
    'diabetes': 0.7,
    'hypertension': 0.6,
}

# Output directory for plots
OUTPUT_DIR = "output/"