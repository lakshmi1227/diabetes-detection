"""
Fuzzy membership functions for medical parameters
"""
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

class MembershipFunctions:
    """Create fuzzy membership functions for medical symptoms"""
    
    @staticmethod
    def create_blood_sugar():
        """Create blood sugar membership functions"""
        blood_sugar = ctrl.Antecedent(np.arange(70, 301, 1), 'blood_sugar')
        
        # Define fuzzy sets
        blood_sugar['low'] = fuzz.trimf(blood_sugar.universe, [70, 70, 100])
        blood_sugar['normal'] = fuzz.trimf(blood_sugar.universe, [90, 100, 126])
        blood_sugar['prediabetes'] = fuzz.trimf(blood_sugar.universe, [100, 126, 200])
        blood_sugar['high'] = fuzz.trimf(blood_sugar.universe, [126, 200, 300])
        blood_sugar['very_high'] = fuzz.trimf(blood_sugar.universe, [200, 300, 300])
        
        return blood_sugar
    
    @staticmethod
    def create_blood_pressure():
        """Create blood pressure membership functions"""
        bp_systolic = ctrl.Antecedent(np.arange(90, 201, 1), 'bp_systolic')
        bp_diastolic = ctrl.Antecedent(np.arange(60, 121, 1), 'bp_diastolic')
        
        # Systolic BP
        bp_systolic['low'] = fuzz.trimf(bp_systolic.universe, [90, 90, 110])
        bp_systolic['normal'] = fuzz.trimf(bp_systolic.universe, [100, 120, 129])
        bp_systolic['elevated'] = fuzz.trimf(bp_systolic.universe, [120, 130, 139])
        bp_systolic['high_stage1'] = fuzz.trimf(bp_systolic.universe, [130, 140, 159])
        bp_systolic['high_stage2'] = fuzz.trimf(bp_systolic.universe, [140, 160, 180])
        bp_systolic['crisis'] = fuzz.trimf(bp_systolic.universe, [160, 180, 200])
        
        # Diastolic BP
        bp_diastolic['low'] = fuzz.trimf(bp_diastolic.universe, [60, 60, 70])
        bp_diastolic['normal'] = fuzz.trimf(bp_diastolic.universe, [65, 80, 84])
        bp_diastolic['elevated'] = fuzz.trimf(bp_diastolic.universe, [80, 85, 89])
        bp_diastolic['high_stage1'] = fuzz.trimf(bp_diastolic.universe, [85, 90, 99])
        bp_diastolic['high_stage2'] = fuzz.trimf(bp_diastolic.universe, [90, 100, 110])
        bp_diastolic['crisis'] = fuzz.trimf(bp_diastolic.universe, [100, 110, 120])
        
        return bp_systolic, bp_diastolic
    
    @staticmethod
    def create_bmi():
        """Create BMI membership functions"""
        bmi = ctrl.Antecedent(np.arange(15, 41, 1), 'bmi')
        
        bmi['underweight'] = fuzz.trimf(bmi.universe, [15, 15, 18.5])
        bmi['normal'] = fuzz.trimf(bmi.universe, [18, 18.5, 25])
        bmi['overweight'] = fuzz.trimf(bmi.universe, [23, 25, 30])
        bmi['obese'] = fuzz.trimf(bmi.universe, [27, 30, 35])
        bmi['severely_obese'] = fuzz.trimf(bmi.universe, [30, 35, 40])
        
        return bmi
    
    @staticmethod
    def create_output_sets():
        """Create output membership functions for disease likelihood"""
        diabetes_risk = ctrl.Consequent(np.arange(0, 101, 1), 'diabetes_risk')
        hypertension_risk = ctrl.Consequent(np.arange(0, 101, 1), 'hypertension_risk')
        
        # Diabetes risk
        diabetes_risk['low'] = fuzz.trimf(diabetes_risk.universe, [0, 0, 30])
        diabetes_risk['medium'] = fuzz.trimf(diabetes_risk.universe, [20, 50, 70])
        diabetes_risk['high'] = fuzz.trimf(diabetes_risk.universe, [60, 80, 100])
        diabetes_risk['very_high'] = fuzz.trimf(diabetes_risk.universe, [80, 100, 100])
        
        # Hypertension risk
        hypertension_risk['low'] = fuzz.trimf(hypertension_risk.universe, [0, 0, 30])
        hypertension_risk['medium'] = fuzz.trimf(hypertension_risk.universe, [20, 50, 70])
        hypertension_risk['high'] = fuzz.trimf(hypertension_risk.universe, [60, 80, 100])
        hypertension_risk['very_high'] = fuzz.trimf(hypertension_risk.universe, [80, 100, 100])
        
        return diabetes_risk, hypertension_risk