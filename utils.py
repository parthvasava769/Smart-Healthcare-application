"""
Utility functions for the health prediction system.
"""

import streamlit as st
from disease_data import SYMPTOM_DISPLAY_NAMES, DISEASE_INFO
from translations import get_translation, get_symptom_translation

def format_symptom_name(symptom):
    """Convert internal symptom name to display name."""
    return SYMPTOM_DISPLAY_NAMES.get(symptom, symptom.replace('_', ' ').title())

def format_confidence_score(confidence):
    """Format confidence score as percentage."""
    return f"{confidence:.1%}"

def get_disease_info(disease_name):
    """Get detailed information about a disease."""
    return DISEASE_INFO.get(disease_name, {
        'description': 'Information not available',
        'common_symptoms': [],
        'severity': 'Unknown',
        'duration': 'Unknown',
        'treatment': 'Consult healthcare professional'
    })

def display_medical_disclaimer(language='en'):
    """Display important medical disclaimer."""
    st.error(get_translation('disclaimer_title', language) + "\n\n" + get_translation('disclaimer_text', language))

def display_prediction_results(predictions, selected_symptoms, language='en'):
    """Display prediction results in a formatted way."""
    st.subheader(get_translation('prediction_results', language))
    
    if not predictions:
        st.warning(get_translation('no_predictions', language))
        return
    
    # Display selected symptoms
    st.write(get_translation('selected_symptoms', language))
    symptom_display = [get_symptom_translation(symptom, language) for symptom in selected_symptoms]
    st.write(", ".join(symptom_display))
    
    st.write("---")
    
    # Display top predictions
    st.write(get_translation('top_conditions', language))
    
    for i, (disease, confidence) in enumerate(predictions[:5], 1):
        if confidence > 0.01:  # Only show predictions with >1% confidence
            with st.expander(f"{i}. {disease} - {format_confidence_score(confidence)}", expanded=(i <= 3)):
                disease_info = get_disease_info(disease)
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write(f"{get_translation('description', language)} {disease_info['description']}")
                    st.write(f"{get_translation('severity', language)} {disease_info['severity']}")
                    st.write(f"{get_translation('duration', language)} {disease_info['duration']}")
                
                with col2:
                    if disease_info['common_symptoms']:
                        st.write(get_translation('common_symptoms', language))
                        for symptom in disease_info['common_symptoms']:
                            st.write(f"• {symptom}")
                
                st.write(f"{get_translation('treatment', language)} {disease_info['treatment']}")
                
                # Confidence indicator
                st.progress(confidence)
                st.caption(f"{get_translation('confidence', language)} {format_confidence_score(confidence)}")

def validate_symptoms(symptoms, language='en'):
    """Validate selected symptoms."""
    if not symptoms:
        return False, get_translation('select_symptom', language)
    
    if len(symptoms) > 10:
        return False, get_translation('max_symptoms', language)
    
    return True, ""

def display_app_info(language='en'):
    """Display information about how the app works."""
    with st.expander(get_translation('how_it_works', language)):
        st.write(get_translation('how_it_works_text', language))

def get_severity_color(confidence):
    """Get color based on confidence level."""
    if confidence >= 0.7:
        return "red"
    elif confidence >= 0.4:
        return "orange" 
    else:
        return "green"

def display_quick_actions(language='en'):
    """Display quick action buttons."""
    st.subheader(get_translation('quick_actions', language))
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button(get_translation('clear_symptoms', language)):
            st.session_state.clear()
            st.rerun()
    
    with col2:
        if st.button(get_translation('get_help', language)):
            st.info(get_translation('help_text', language))
    
    with col3:
        if st.button(get_translation('common_symptoms', language)):
            st.info(get_translation('common_symptoms_text', language))
