"""
Fuzzy rules for medical diagnosis
"""
from skfuzzy import control as ctrl

class FuzzyRules:
    """Define fuzzy rules for disease diagnosis"""
    
    @staticmethod
    def create_diabetes_rules(blood_sugar, bmi, diabetes_risk):
        """Create rules for diabetes diagnosis"""
        rules = []
        
        # Rule 1: High blood sugar + Obese = Very High diabetes risk
        rules.append(ctrl.Rule(
            blood_sugar['high'] & bmi['obese'], 
            diabetes_risk['very_high']
        ))
        
        # Rule 2: High blood sugar + Overweight = High diabetes risk
        rules.append(ctrl.Rule(
            blood_sugar['high'] & bmi['overweight'], 
            diabetes_risk['high']
        ))
        
        # Rule 3: Prediabetes + Overweight = Medium diabetes risk
        rules.append(ctrl.Rule(
            blood_sugar['prediabetes'] & bmi['overweight'], 
            diabetes_risk['medium']
        ))
        
        # Rule 4: Normal blood sugar + Normal BMI = Low diabetes risk
        rules.append(ctrl.Rule(
            blood_sugar['normal'] & bmi['normal'], 
            diabetes_risk['low']
        ))
        
        # Rule 5: Very high blood sugar + Any BMI = Very High risk
        rules.append(ctrl.Rule(
            blood_sugar['very_high'], 
            diabetes_risk['very_high']
        ))
        
        # Rule 6: Prediabetes + Normal BMI = Low risk
        rules.append(ctrl.Rule(
            blood_sugar['prediabetes'] & bmi['normal'], 
            diabetes_risk['low']
        ))
        
        return rules
    
    @staticmethod
    def create_hypertension_rules(bp_systolic, bp_diastolic, bmi, hypertension_risk):
        """Create rules for hypertension diagnosis"""
        rules = []
        
        # Rule 1: High BP (both) + Overweight = Very High hypertension risk
        rules.append(ctrl.Rule(
            (bp_systolic['high_stage2'] | bp_systolic['crisis']) &
            (bp_diastolic['high_stage2'] | bp_diastolic['crisis']) &
            (bmi['overweight'] | bmi['obese'] | bmi['severely_obese']),
            hypertension_risk['very_high']
        ))
        
        # Rule 2: High BP (systolic) + Overweight = High risk
        rules.append(ctrl.Rule(
            bp_systolic['high_stage1'] & bmi['overweight'],
            hypertension_risk['high']
        ))
        
        # Rule 3: Elevated BP + Normal BMI = Medium risk
        rules.append(ctrl.Rule(
            bp_systolic['elevated'] & bmi['normal'],
            hypertension_risk['medium']
        ))
        
        # Rule 4: Normal BP + Normal BMI = Low risk
        rules.append(ctrl.Rule(
            bp_systolic['normal'] & bp_diastolic['normal'] & bmi['normal'],
            hypertension_risk['low']
        ))
        
        # Rule 5: Crisis BP = Very High risk regardless of BMI
        rules.append(ctrl.Rule(
            bp_systolic['crisis'] | bp_diastolic['crisis'],
            hypertension_risk['very_high']
        ))
        
        # Rule 6: High stage 2 BP = High risk
        rules.append(ctrl.Rule(
            bp_systolic['high_stage2'] | bp_diastolic['high_stage2'],
            hypertension_risk['high']
        ))
        
        return rules