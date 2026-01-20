"""
Fuzzy inference engine for medical diagnosis
"""
import numpy as np
from skfuzzy import control as ctrl
from fuzzy_logic.membership_functions import MembershipFunctions
from fuzzy_logic.fuzzy_rules import FuzzyRules

class MedicalInferenceEngine:
    """Main fuzzy inference engine for medical diagnosis"""
    
    def __init__(self):
        """Initialize the fuzzy system"""
        # Create antecedents (inputs)
        self.blood_sugar = MembershipFunctions.create_blood_sugar()
        self.bp_systolic, self.bp_diastolic = MembershipFunctions.create_blood_pressure()
        self.bmi = MembershipFunctions.create_bmi()
        
        # Create consequents (outputs)
        self.diabetes_risk, self.hypertension_risk = MembershipFunctions.create_output_sets()
        
        # Create rules
        diabetes_rules = FuzzyRules.create_diabetes_rules(
            self.blood_sugar, self.bmi, self.diabetes_risk
        )
        
        hypertension_rules = FuzzyRules.create_hypertension_rules(
            self.bp_systolic, self.bp_diastolic, self.bmi, self.hypertension_risk
        )
        
        # Create control systems
        self.diabetes_ctrl = ctrl.ControlSystem(diabetes_rules)
        self.hypertension_ctrl = ctrl.ControlSystem(hypertension_rules)
        
        # Create simulation instances
        self.diabetes_simulation = ctrl.ControlSystemSimulation(self.diabetes_ctrl)
        self.hypertension_simulation = ctrl.ControlSystemSimulation(self.hypertension_ctrl)
    
    def diagnose_diabetes(self, blood_sugar, bmi):
        """
        Diagnose diabetes risk
        
        Args:
            blood_sugar: fasting blood sugar in mg/dL
            bmi: Body Mass Index in kg/m²
            
        Returns:
            dict: Diagnosis results with risk percentage and level
        """
        # Input values
        self.diabetes_simulation.input['blood_sugar'] = blood_sugar
        self.diabetes_simulation.input['bmi'] = bmi
        
        # Compute
        try:
            self.diabetes_simulation.compute()
            risk_percentage = self.diabetes_simulation.output['diabetes_risk']
        except:
            risk_percentage = 0
        
        # Determine risk level
        if risk_percentage >= 80:
            risk_level = "Very High"
        elif risk_percentage >= 60:
            risk_level = "High"
        elif risk_percentage >= 40:
            risk_level = "Medium"
        else:
            risk_level = "Low"
        
        return {
            'disease': 'Diabetes',
            'risk_percentage': round(risk_percentage, 2),
            'risk_level': risk_level,
            'blood_sugar': blood_sugar,
            'bmi': bmi
        }
    
    def diagnose_hypertension(self, bp_systolic, bp_diastolic, bmi):
        """
        Diagnose hypertension risk
        
        Args:
            bp_systolic: Systolic blood pressure in mmHg
            bp_diastolic: Diastolic blood pressure in mmHg
            bmi: Body Mass Index in kg/m²
            
        Returns:
            dict: Diagnosis results with risk percentage and level
        """
        # Input values
        self.hypertension_simulation.input['bp_systolic'] = bp_systolic
        self.hypertension_simulation.input['bp_diastolic'] = bp_diastolic
        self.hypertension_simulation.input['bmi'] = bmi
        
        # Compute
        try:
            self.hypertension_simulation.compute()
            risk_percentage = self.hypertension_simulation.output['hypertension_risk']
        except:
            risk_percentage = 0
        
        # Determine risk level
        if risk_percentage >= 80:
            risk_level = "Very High"
        elif risk_percentage >= 60:
            risk_level = "High"
        elif risk_percentage >= 40:
            risk_level = "Medium"
        else:
            risk_level = "Low"
        
        return {
            'disease': 'Hypertension',
            'risk_percentage': round(risk_percentage, 2),
            'risk_level': risk_level,
            'bp_systolic': bp_systolic,
            'bp_diastolic': bp_diastolic,
            'bmi': bmi
        }
    
    def full_diagnosis(self, patient_data):
        """
        Perform full diagnosis for all diseases
        
        Args:
            patient_data: dict with patient symptoms
            
        Returns:
            list: All diagnoses
        """
        diagnoses = []
        
        # Check if we have data for diabetes diagnosis
        if 'blood_sugar' in patient_data and 'bmi' in patient_data:
            diabetes_result = self.diagnose_diabetes(
                patient_data['blood_sugar'],
                patient_data['bmi']
            )
            diagnoses.append(diabetes_result)
        
        # Check if we have data for hypertension diagnosis
        if all(key in patient_data for key in ['bp_systolic', 'bp_diastolic', 'bmi']):
            hypertension_result = self.diagnose_hypertension(
                patient_data['bp_systolic'],
                patient_data['bp_diastolic'],
                patient_data['bmi']
            )
            diagnoses.append(hypertension_result)
        
        return diagnoses