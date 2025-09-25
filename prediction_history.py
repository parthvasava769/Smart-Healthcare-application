"""
Prediction history module for storing user predictions
"""

import streamlit as st
import json
from datetime import datetime
from database import SessionLocal, PredictionHistory
from sqlalchemy import desc

def save_prediction_history(user_id, symptoms, predictions):
    """Save prediction to user history"""
    db = SessionLocal()
    try:
        history = PredictionHistory(
            user_id=user_id,
            symptoms=json.dumps(symptoms),
            predictions=json.dumps(predictions)
        )
        db.add(history)
        db.commit()
        return True
    except Exception as e:
        st.error(f"Error saving prediction history: {str(e)}")
        return False
    finally:
        db.close()

def show_prediction_history():
    """Display user's prediction history"""
    st.header("📋 Prediction History")
    
    db = SessionLocal()
    try:
        history = db.query(PredictionHistory)\
            .filter(PredictionHistory.user_id == st.session_state.user['id'])\
            .order_by(desc(PredictionHistory.created_at))\
            .limit(20)\
            .all()
        
        if not history:
            st.info("No prediction history available yet. Make your first prediction!")
            return
        
        for i, record in enumerate(history):
            with st.expander(f"📅 {record.created_at.strftime('%Y-%m-%d %H:%M')} - Prediction #{len(history)-i}"):
                symptoms = json.loads(record.symptoms)
                predictions = json.loads(record.predictions)
                
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    st.subheader("Selected Symptoms:")
                    for symptom in symptoms:
                        st.write(f"• {symptom}")
                
                with col2:
                    st.subheader("Top Predictions:")
                    for j, (disease, confidence) in enumerate(predictions[:3], 1):
                        confidence_pct = f"{confidence*100:.1f}%" if isinstance(confidence, float) else f"{confidence:.1f}%"
                        st.write(f"{j}. **{disease}** - {confidence_pct}")
        
    except Exception as e:
        st.error(f"Error loading prediction history: {str(e)}")
    finally:
        db.close()