"""
Disease and symptom data for the health prediction system.
This module contains the training data and disease information.
"""

# Training data: symptom-disease relationships
TRAINING_DATA = [
    # Common Cold
    (['runny_nose', 'sneezing', 'sore_throat', 'cough'], 'Common Cold'),
    (['runny_nose', 'sneezing', 'fatigue'], 'Common Cold'),
    (['sore_throat', 'cough', 'runny_nose'], 'Common Cold'),
    (['sneezing', 'runny_nose', 'mild_fever'], 'Common Cold'),
    
    # Flu
    (['fever', 'body_aches', 'fatigue', 'headache'], 'Influenza'),
    (['high_fever', 'chills', 'muscle_pain', 'fatigue'], 'Influenza'),
    (['fever', 'cough', 'body_aches', 'headache'], 'Influenza'),
    (['chills', 'fatigue', 'sore_throat', 'fever'], 'Influenza'),
    
    # COVID-19
    (['dry_cough', 'fever', 'loss_of_taste', 'fatigue'], 'COVID-19'),
    (['fever', 'shortness_of_breath', 'dry_cough'], 'COVID-19'),
    (['loss_of_smell', 'fever', 'fatigue', 'body_aches'], 'COVID-19'),
    (['dry_cough', 'fever', 'sore_throat', 'fatigue'], 'COVID-19'),
    
    # Migraine
    (['severe_headache', 'nausea', 'light_sensitivity'], 'Migraine'),
    (['headache', 'vomiting', 'light_sensitivity', 'sound_sensitivity'], 'Migraine'),
    (['severe_headache', 'nausea', 'visual_disturbances'], 'Migraine'),
    
    # Hypertension
    (['headache', 'dizziness', 'blurred_vision'], 'Hypertension'),
    (['headache', 'shortness_of_breath', 'chest_pain'], 'Hypertension'),
    (['dizziness', 'fatigue', 'headache'], 'Hypertension'),
    
    # Diabetes
    (['excessive_thirst', 'frequent_urination', 'fatigue'], 'Diabetes'),
    (['increased_hunger', 'weight_loss', 'fatigue'], 'Diabetes'),
    (['blurred_vision', 'slow_healing', 'frequent_urination'], 'Diabetes'),
    
    # Pneumonia
    (['chest_pain', 'cough_with_phlegm', 'fever', 'shortness_of_breath'], 'Pneumonia'),
    (['high_fever', 'chills', 'chest_pain', 'productive_cough'], 'Pneumonia'),
    (['difficulty_breathing', 'chest_pain', 'fever', 'fatigue'], 'Pneumonia'),
    
    # Bronchitis
    (['persistent_cough', 'mucus_production', 'fatigue'], 'Bronchitis'),
    (['cough_with_phlegm', 'chest_discomfort', 'shortness_of_breath'], 'Bronchitis'),
    (['chronic_cough', 'wheezing', 'fatigue'], 'Bronchitis'),
    
    # Gastritis
    (['stomach_pain', 'nausea', 'bloating'], 'Gastritis'),
    (['upper_abdominal_pain', 'loss_of_appetite', 'nausea'], 'Gastritis'),
    (['stomach_pain', 'heartburn', 'vomiting'], 'Gastritis'),
    
    # Anxiety Disorder
    (['rapid_heartbeat', 'sweating', 'restlessness'], 'Anxiety Disorder'),
    (['panic_attacks', 'shortness_of_breath', 'sweating'], 'Anxiety Disorder'),
    (['restlessness', 'fatigue', 'difficulty_concentrating'], 'Anxiety Disorder'),
    
    # Anemia
    (['fatigue', 'weakness', 'pale_skin'], 'Anemia'),
    (['shortness_of_breath', 'dizziness', 'cold_hands'], 'Anemia'),
    (['weakness', 'rapid_heartbeat', 'fatigue'], 'Anemia'),
    
    # Allergic Rhinitis
    (['sneezing', 'runny_nose', 'itchy_eyes'], 'Allergic Rhinitis'),
    (['nasal_congestion', 'sneezing', 'watery_eyes'], 'Allergic Rhinitis'),
    (['runny_nose', 'itchy_throat', 'sneezing'], 'Allergic Rhinitis'),
]

# All available symptoms
SYMPTOMS = [
    'runny_nose', 'sneezing', 'sore_throat', 'cough', 'fatigue', 'fever', 'body_aches',
    'headache', 'high_fever', 'chills', 'muscle_pain', 'dry_cough', 'loss_of_taste',
    'shortness_of_breath', 'loss_of_smell', 'severe_headache', 'nausea', 'light_sensitivity',
    'vomiting', 'sound_sensitivity', 'visual_disturbances', 'dizziness', 'blurred_vision',
    'chest_pain', 'excessive_thirst', 'frequent_urination', 'increased_hunger', 'weight_loss',
    'slow_healing', 'cough_with_phlegm', 'productive_cough', 'difficulty_breathing',
    'persistent_cough', 'mucus_production', 'chest_discomfort', 'wheezing', 'chronic_cough',
    'stomach_pain', 'bloating', 'upper_abdominal_pain', 'loss_of_appetite', 'heartburn',
    'rapid_heartbeat', 'sweating', 'restlessness', 'panic_attacks', 'difficulty_concentrating',
    'weakness', 'pale_skin', 'cold_hands', 'itchy_eyes', 'nasal_congestion', 'watery_eyes',
    'itchy_throat', 'mild_fever'
]

# Disease information
DISEASE_INFO = {
    'Common Cold': {
        'description': 'A viral infection of the upper respiratory tract, usually mild and self-limiting.',
        'common_symptoms': ['Runny nose', 'Sneezing', 'Sore throat', 'Mild cough'],
        'severity': 'Mild',
        'duration': '7-10 days',
        'treatment': 'Rest, fluids, over-the-counter medications for symptom relief'
    },
    'Influenza': {
        'description': 'A viral infection that attacks the respiratory system, more severe than common cold.',
        'common_symptoms': ['High fever', 'Body aches', 'Fatigue', 'Headache'],
        'severity': 'Moderate to Severe',
        'duration': '1-2 weeks',
        'treatment': 'Rest, fluids, antiviral medications if prescribed early'
    },
    'COVID-19': {
        'description': 'A respiratory illness caused by the SARS-CoV-2 virus.',
        'common_symptoms': ['Dry cough', 'Fever', 'Loss of taste/smell', 'Fatigue'],
        'severity': 'Mild to Severe',
        'duration': '2-6 weeks',
        'treatment': 'Isolation, supportive care, medical supervision if severe'
    },
    'Migraine': {
        'description': 'A neurological condition characterized by intense headaches.',
        'common_symptoms': ['Severe headache', 'Nausea', 'Light sensitivity'],
        'severity': 'Moderate to Severe',
        'duration': '4-72 hours per episode',
        'treatment': 'Pain medications, preventive medications, lifestyle changes'
    },
    'Hypertension': {
        'description': 'High blood pressure, often called the "silent killer".',
        'common_symptoms': ['Headache', 'Dizziness', 'Blurred vision'],
        'severity': 'Variable',
        'duration': 'Chronic condition',
        'treatment': 'Lifestyle changes, blood pressure medications'
    },
    'Diabetes': {
        'description': 'A metabolic disorder characterized by high blood sugar levels.',
        'common_symptoms': ['Excessive thirst', 'Frequent urination', 'Fatigue'],
        'severity': 'Chronic',
        'duration': 'Lifelong condition',
        'treatment': 'Diet control, exercise, medications, insulin if needed'
    },
    'Pneumonia': {
        'description': 'An infection that inflames air sacs in one or both lungs.',
        'common_symptoms': ['Chest pain', 'Cough with phlegm', 'Fever', 'Shortness of breath'],
        'severity': 'Moderate to Severe',
        'duration': '1-3 weeks',
        'treatment': 'Antibiotics, rest, supportive care'
    },
    'Bronchitis': {
        'description': 'Inflammation of the bronchial tubes that carry air to the lungs.',
        'common_symptoms': ['Persistent cough', 'Mucus production', 'Fatigue'],
        'severity': 'Mild to Moderate',
        'duration': '2-3 weeks',
        'treatment': 'Rest, fluids, cough suppressants, bronchodilators if needed'
    },
    'Gastritis': {
        'description': 'Inflammation of the stomach lining.',
        'common_symptoms': ['Stomach pain', 'Nausea', 'Bloating'],
        'severity': 'Mild to Moderate',
        'duration': 'Variable',
        'treatment': 'Dietary changes, antacids, avoiding irritants'
    },
    'Anxiety Disorder': {
        'description': 'A mental health condition characterized by excessive worry and fear.',
        'common_symptoms': ['Rapid heartbeat', 'Sweating', 'Restlessness'],
        'severity': 'Variable',
        'duration': 'Chronic condition',
        'treatment': 'Therapy, medications, lifestyle changes, stress management'
    },
    'Anemia': {
        'description': 'A condition where blood lacks enough healthy red blood cells.',
        'common_symptoms': ['Fatigue', 'Weakness', 'Pale skin'],
        'severity': 'Mild to Severe',
        'duration': 'Variable',
        'treatment': 'Iron supplements, dietary changes, treating underlying causes'
    },
    'Allergic Rhinitis': {
        'description': 'An allergic reaction causing cold-like symptoms.',
        'common_symptoms': ['Sneezing', 'Runny nose', 'Itchy eyes'],
        'severity': 'Mild to Moderate',
        'duration': 'Seasonal or year-round',
        'treatment': 'Antihistamines, nasal sprays, avoiding allergens'
    }
}

# Symptom display names for better user experience
SYMPTOM_DISPLAY_NAMES = {
    'runny_nose': 'Runny nose',
    'sneezing': 'Sneezing',
    'sore_throat': 'Sore throat',
    'cough': 'Cough',
    'fatigue': 'Fatigue',
    'fever': 'Fever',
    'body_aches': 'Body aches',
    'headache': 'Headache',
    'high_fever': 'High fever',
    'chills': 'Chills',
    'muscle_pain': 'Muscle pain',
    'dry_cough': 'Dry cough',
    'loss_of_taste': 'Loss of taste',
    'shortness_of_breath': 'Shortness of breath',
    'loss_of_smell': 'Loss of smell',
    'severe_headache': 'Severe headache',
    'nausea': 'Nausea',
    'light_sensitivity': 'Light sensitivity',
    'vomiting': 'Vomiting',
    'sound_sensitivity': 'Sound sensitivity',
    'visual_disturbances': 'Visual disturbances',
    'dizziness': 'Dizziness',
    'blurred_vision': 'Blurred vision',
    'chest_pain': 'Chest pain',
    'excessive_thirst': 'Excessive thirst',
    'frequent_urination': 'Frequent urination',
    'increased_hunger': 'Increased hunger',
    'weight_loss': 'Weight loss',
    'slow_healing': 'Slow healing wounds',
    'cough_with_phlegm': 'Cough with phlegm',
    'productive_cough': 'Productive cough',
    'difficulty_breathing': 'Difficulty breathing',
    'persistent_cough': 'Persistent cough',
    'mucus_production': 'Mucus production',
    'chest_discomfort': 'Chest discomfort',
    'wheezing': 'Wheezing',
    'chronic_cough': 'Chronic cough',
    'stomach_pain': 'Stomach pain',
    'bloating': 'Bloating',
    'upper_abdominal_pain': 'Upper abdominal pain',
    'loss_of_appetite': 'Loss of appetite',
    'heartburn': 'Heartburn',
    'rapid_heartbeat': 'Rapid heartbeat',
    'sweating': 'Sweating',
    'restlessness': 'Restlessness',
    'panic_attacks': 'Panic attacks',
    'difficulty_concentrating': 'Difficulty concentrating',
    'weakness': 'Weakness',
    'pale_skin': 'Pale skin',
    'cold_hands': 'Cold hands and feet',
    'itchy_eyes': 'Itchy eyes',
    'nasal_congestion': 'Nasal congestion',
    'watery_eyes': 'Watery eyes',
    'itchy_throat': 'Itchy throat',
    'mild_fever': 'Mild fever'
}

# Related symptoms that commonly occur together
SYMPTOM_RELATIONSHIPS = {
    'fever': ['headache', 'body_aches', 'fatigue', 'chills'],
    'headache': ['fever', 'nausea', 'dizziness', 'light_sensitivity'],
    'cough': ['sore_throat', 'chest_pain', 'shortness_of_breath', 'fatigue'],
    'sore_throat': ['cough', 'fever', 'runny_nose', 'sneezing'],
    'runny_nose': ['sneezing', 'sore_throat', 'nasal_congestion', 'itchy_eyes'],
    'sneezing': ['runny_nose', 'itchy_eyes', 'nasal_congestion', 'itchy_throat'],
    'nausea': ['vomiting', 'headache', 'dizziness', 'stomach_pain'],
    'vomiting': ['nausea', 'stomach_pain', 'dehydration', 'weakness'],
    'chest_pain': ['shortness_of_breath', 'difficulty_breathing', 'rapid_heartbeat', 'sweating'],
    'shortness_of_breath': ['chest_pain', 'difficulty_breathing', 'rapid_heartbeat', 'fatigue'],
    'dizziness': ['headache', 'nausea', 'weakness', 'blurred_vision'],
    'fatigue': ['weakness', 'body_aches', 'headache', 'difficulty_concentrating'],
    'body_aches': ['fever', 'muscle_pain', 'fatigue', 'weakness'],
    'stomach_pain': ['nausea', 'bloating', 'heartburn', 'loss_of_appetite'],
    'dry_cough': ['sore_throat', 'chest_discomfort', 'fatigue', 'fever'],
    'loss_of_taste': ['loss_of_smell', 'sore_throat', 'nasal_congestion', 'fever'],
    'loss_of_smell': ['loss_of_taste', 'nasal_congestion', 'runny_nose', 'sneezing'],
    'rapid_heartbeat': ['chest_pain', 'sweating', 'shortness_of_breath', 'anxiety'],
    'sweating': ['fever', 'rapid_heartbeat', 'nausea', 'weakness'],
    'blurred_vision': ['headache', 'dizziness', 'nausea', 'weakness']
}

# Medicine recommendations for common symptoms
MEDICINE_PRESCRIPTIONS = {
    'fever': {
        'otc_medicines': ['Paracetamol (500mg every 6 hours)', 'Ibuprofen (400mg every 8 hours)'],
        'home_remedies': ['Rest and hydration', 'Cool compress on forehead', 'Light clothing'],
        'prescription_required': False,
        'warning': 'Consult doctor if fever exceeds 102°F (38.9°C) or persists for more than 3 days'
    },
    'headache': {
        'otc_medicines': ['Paracetamol (500mg)', 'Ibuprofen (400mg)', 'Aspirin (300mg)'],
        'home_remedies': ['Rest in dark room', 'Apply cold/warm compress', 'Stay hydrated'],
        'prescription_required': False,
        'warning': 'See doctor for severe, sudden, or persistent headaches'
    },
    'cough': {
        'otc_medicines': ['Dextromethorphan cough syrup', 'Honey-based cough drops', 'Guaifenesin'],
        'home_remedies': ['Honey with warm water', 'Steam inhalation', 'Throat lozenges'],
        'prescription_required': False,
        'warning': 'Consult doctor if cough persists for more than 2 weeks or produces blood'
    },
    'sore_throat': {
        'otc_medicines': ['Throat spray with benzocaine', 'Ibuprofen', 'Throat lozenges'],
        'home_remedies': ['Warm salt water gargle', 'Honey', 'Warm tea'],
        'prescription_required': False,
        'warning': 'See doctor if accompanied by high fever, difficulty swallowing, or white patches'
    },
    'runny_nose': {
        'otc_medicines': ['Antihistamines (Cetirizine)', 'Nasal decongestant spray', 'Saline nasal spray'],
        'home_remedies': ['Steam inhalation', 'Warm fluids', 'Nasal irrigation'],
        'prescription_required': False,
        'warning': 'Avoid decongestant sprays for more than 3 days'
    },
    'nausea': {
        'otc_medicines': ['Dimenhydrinate (Dramamine)', 'Ginger capsules', 'Oral rehydration salts'],
        'home_remedies': ['Ginger tea', 'Small frequent meals', 'BRAT diet (Banana, Rice, Applesauce, Toast)'],
        'prescription_required': False,
        'warning': 'Seek medical help if severe vomiting prevents keeping fluids down'
    },
    'stomach_pain': {
        'otc_medicines': ['Antacids (Tums, Rolaids)', 'Simethicone for gas', 'Oral rehydration salts'],
        'home_remedies': ['Warm compress on abdomen', 'BRAT diet', 'Peppermint tea'],
        'prescription_required': False,
        'warning': 'Emergency care needed for severe abdominal pain, especially with fever or vomiting'
    },
    'dizziness': {
        'otc_medicines': ['Meclizine (for motion-related dizziness)', 'Oral rehydration salts'],
        'home_remedies': ['Sit or lie down slowly', 'Stay hydrated', 'Avoid sudden movements'],
        'prescription_required': False,
        'warning': 'Consult doctor if dizziness is frequent, severe, or accompanied by hearing loss'
    },
    'fatigue': {
        'otc_medicines': ['B-complex vitamins', 'Iron supplements (if deficient)', 'Multivitamins'],
        'home_remedies': ['Adequate sleep (7-9 hours)', 'Regular exercise', 'Balanced diet'],
        'prescription_required': False,
        'warning': 'See doctor if fatigue is persistent and affects daily activities'
    },
    'chest_pain': {
        'otc_medicines': [],
        'home_remedies': [],
        'prescription_required': True,
        'warning': '🚨 EMERGENCY: Chest pain requires immediate medical attention - call emergency services'
    },
    'shortness_of_breath': {
        'otc_medicines': [],
        'home_remedies': ['Sit upright', 'Breathing exercises', 'Stay calm'],
        'prescription_required': True,
        'warning': '🚨 Severe shortness of breath needs immediate medical care'
    },
    'severe_headache': {
        'otc_medicines': [],
        'home_remedies': ['Rest in dark, quiet room', 'Cold compress'],
        'prescription_required': True,
        'warning': '⚠️ Severe headaches may require prescription medication - consult doctor'
    },
    'high_fever': {
        'otc_medicines': ['Paracetamol (with caution)', 'Cooling measures'],
        'home_remedies': ['Cool sponge bath', 'Light clothing', 'Plenty of fluids'],
        'prescription_required': True,
        'warning': '🚨 High fever (over 102°F/39°C) requires immediate medical attention'
    },
    'difficulty_breathing': {
        'otc_medicines': [],
        'home_remedies': ['Sit upright', 'Loosen tight clothing'],
        'prescription_required': True,
        'warning': '🚨 EMERGENCY: Difficulty breathing requires immediate medical attention'
    },
    'rapid_heartbeat': {
        'otc_medicines': [],
        'home_remedies': ['Deep breathing', 'Sit and rest', 'Avoid caffeine'],
        'prescription_required': True,
        'warning': '⚠️ Persistent rapid heartbeat needs medical evaluation'
    },
    'blurred_vision': {
        'otc_medicines': [],
        'home_remedies': ['Rest eyes', 'Remove contact lenses'],
        'prescription_required': True,
        'warning': '⚠️ Sudden vision changes require immediate medical attention'
    }
}
