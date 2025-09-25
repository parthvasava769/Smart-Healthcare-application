# Complete File Contents for GitHub Repository

Copy each section below into the corresponding file in your GitHub repository.

## Core Application Files

### app.py
```python
"""
Streamlit Health Prediction System
A web application that predicts potential diseases based on user-selected symptoms.
"""

import streamlit as st
import pandas as pd
import numpy as np
from model_trainer import HealthPredictionModel, train_and_save_model
from disease_data import SYMPTOMS, SYMPTOM_DISPLAY_NAMES
from translations import get_translation, get_symptom_translation
from utils import (
    format_symptom_name, display_medical_disclaimer, display_prediction_results,
    validate_symptoms, display_app_info, display_quick_actions
)

# Initialize session state for language
if 'language' not in st.session_state:
    st.session_state.language = 'en'

# Page configuration
st.set_page_config(
    page_title=get_translation('page_title', st.session_state.language),
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_resource
def load_model():
    """Load the trained machine learning model."""
    model = train_and_save_model()
    return model

def main():
    """Main application function."""
    
    # Language selector at the top
    col1, col2, col3 = st.columns([1, 1, 3])
    with col1:
        language = st.selectbox(
            get_translation('language_selector', st.session_state.language),
            options=['en', 'hi'],
            format_func=lambda x: 'English' if x == 'en' else 'हिंदी',
            index=0 if st.session_state.language == 'en' else 1,
            key='language_selector'
        )
        
        # Update session state if language changed
        if language != st.session_state.language:
            st.session_state.language = language
            st.rerun()
    
    # Header
    st.title(get_translation('app_title', st.session_state.language))
    st.markdown(get_translation('app_subtitle', st.session_state.language))
    
    # Medical disclaimer (prominent placement)
    display_medical_disclaimer(st.session_state.language)
    
    # Sidebar for information
    with st.sidebar:
        st.header(get_translation('about_system', st.session_state.language))
        st.write(get_translation('about_text', st.session_state.language))
        
        display_app_info(st.session_state.language)
        
        st.markdown("---")
        st.write(get_translation('remember', st.session_state.language))
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header(get_translation('symptom_selection', st.session_state.language))
        st.write(get_translation('symptom_instruction', st.session_state.language))
        
        # Create symptom options with translated display names
        symptom_options = {get_symptom_translation(symptom, st.session_state.language): symptom for symptom in SYMPTOMS}
        
        # Multi-select for symptoms
        selected_display_symptoms = st.multiselect(
            get_translation('choose_symptoms', st.session_state.language),
            options=list(symptom_options.keys()),
            help=get_translation('symptom_help', st.session_state.language)
        )
        
        # Convert display names back to internal names
        selected_symptoms = [symptom_options[display_name] for display_name in selected_display_symptoms]
        
        # Validation
        is_valid, error_message = validate_symptoms(selected_symptoms, st.session_state.language)
        
        if error_message:
            st.warning(error_message)
        
        # Prediction button
        predict_button = st.button(
            get_translation('predict_button', st.session_state.language),
            disabled=not is_valid,
            type="primary"
        )
        
        # Show selected symptoms count
        if selected_symptoms:
            st.info(get_translation('selected_count', st.session_state.language).format(len(selected_symptoms)))
    
    with col2:
        display_quick_actions(st.session_state.language)
    
    # Prediction results
    if predict_button and is_valid:
        with st.spinner(get_translation('analyzing', st.session_state.language)):
            try:
                # Load model
                model = load_model()
                
                # Make predictions
                predictions = model.predict(selected_symptoms)
                
                # Display results
                display_prediction_results(predictions, selected_symptoms, st.session_state.language)
                
                # Additional recommendations
                st.subheader(get_translation('recommendations', st.session_state.language))
                
                # Get top prediction confidence
                top_confidence = predictions[0][1] if predictions else 0
                
                if top_confidence > 0.7:
                    st.warning(get_translation('high_confidence', st.session_state.language))
                elif top_confidence > 0.4:
                    st.info(get_translation('moderate_confidence', st.session_state.language))
                else:
                    st.success(get_translation('low_confidence', st.session_state.language))
                
                # Emergency symptoms warning
                emergency_symptoms = [
                    'severe_headache', 'chest_pain', 'difficulty_breathing', 
                    'shortness_of_breath', 'high_fever'
                ]
                
                if any(symptom in selected_symptoms for symptom in emergency_symptoms):
                    st.error(get_translation('emergency_warning', st.session_state.language))
                
            except Exception as e:
                st.error(get_translation('error_occurred', st.session_state.language).format(str(e)))
                st.write(get_translation('try_again', st.session_state.language))
    
    # Footer
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.write(get_translation('emergency_numbers', st.session_state.language))
        st.write(get_translation('emergency_text', st.session_state.language))
        st.write(get_translation('poison_control', st.session_state.language))
    
    with col2:
        st.write(get_translation('when_seek_help', st.session_state.language))
        for point in get_translation('seek_help_points', st.session_state.language):
            st.write(point)
    
    with col3:
        st.write(get_translation('system_stats', st.session_state.language))
        model = load_model()
        st.write(get_translation('symptoms_analyzed', st.session_state.language).format(len(SYMPTOMS)))
        st.write(get_translation('diseases_covered', st.session_state.language).format(len(set([disease for _, disease in __import__('disease_data').TRAINING_DATA]))))
        st.write(get_translation('ai_powered', st.session_state.language))
    
    # Additional safety reminder
    st.info(get_translation('privacy_notice', st.session_state.language))

if __name__ == "__main__":
    main()
```

## Quick Setup Instructions

1. **Create GitHub Repository**:
   - Name: `smart-health-prediction-system`
   - Initialize with README, .gitignore (Python), MIT License

2. **Upload Files**:
   - Copy each code section above into corresponding files
   - Use GitHub's web interface or git commands

3. **Share Repository**:
   - Repository URL: `https://github.com/YOUR_USERNAME/smart-health-prediction-system`
   - Users can clone: `git clone [URL]`
   - Or download ZIP from green "Code" button

The repository will contain all files needed for the complete health prediction system with Hindi language support!

**Note**: Due to length, I'm showing the main app.py file here. The other files (model_trainer.py, disease_data.py, utils.py, translations.py) are available in your current workspace and can be copied directly from there using the file viewer.
```