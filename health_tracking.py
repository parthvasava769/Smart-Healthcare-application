"""
Health measurement tracking module
"""

import streamlit as st
import pandas as pd
from datetime import datetime, date
from database import SessionLocal, HealthMeasurement
from sqlalchemy import desc
import json

def show_health_measurements():
    """Display health measurements tracking interface"""
    st.header("📊 Personal Health Measurements")
    
    # Create tabs for different sections
    tab1, tab2, tab3 = st.tabs(["📝 Add New Measurement", "📈 View History", "📋 Health Summary"])
    
    with tab1:
        show_add_measurement_form()
    
    with tab2:
        show_measurement_history()
    
    with tab3:
        show_health_summary()

def show_add_measurement_form():
    """Show form to add new health measurements"""
    st.subheader("Add New Health Measurement")
    
    with st.form("health_measurement_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Basic Measurements**")
            weight = st.number_input("Weight (kg)", min_value=0.0, max_value=500.0, step=0.1, format="%.1f")
            height = st.number_input("Height (cm)", min_value=0.0, max_value=300.0, step=0.1, format="%.1f")
            
            st.markdown("**Blood Pressure**")
            systolic = st.number_input("Systolic (mmHg)", min_value=0, max_value=300, step=1)
            diastolic = st.number_input("Diastolic (mmHg)", min_value=0, max_value=200, step=1)
        
        with col2:
            st.markdown("**Blood Sugar**")
            blood_sugar = st.number_input("Blood Sugar (mg/dL)", min_value=0.0, max_value=800.0, step=1.0, format="%.0f")
            
            st.markdown("**Blood Group**")
            blood_group_options = ["", "A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
            blood_group = st.selectbox("Blood Group", options=blood_group_options, index=0)
            
            st.markdown("**Additional Information**")
            measurement_date = st.date_input("Measurement Date", value=date.today())
            complications = st.text_area("Complications / Additional Notes", 
                                       placeholder="Any medical conditions, medications, or other health concerns...")
        
        submit_button = st.form_submit_button("Save Measurement")
        
        if submit_button:
            # Validate at least one measurement is provided
            if not any([weight > 0, height > 0, systolic > 0, diastolic > 0, blood_sugar > 0]):
                st.error("Please provide at least one measurement")
                return
            
            # Save to database
            db = SessionLocal()
            try:
                measurement = HealthMeasurement(
                    user_id=st.session_state.user['id'],
                    weight_kg=weight if weight > 0 else None,
                    height_cm=height if height > 0 else None,
                    blood_pressure_systolic=systolic if systolic > 0 else None,
                    blood_pressure_diastolic=diastolic if diastolic > 0 else None,
                    blood_sugar_mg_dl=blood_sugar if blood_sugar > 0 else None,
                    blood_group=blood_group if blood_group else None,
                    complications=complications.strip() if complications.strip() else None,
                    measurement_date=datetime.combine(measurement_date, datetime.min.time())
                )
                
                db.add(measurement)
                db.commit()
                db.refresh(measurement)
                
                st.success("Health measurement saved successfully!")
                st.rerun()
                
            except Exception as e:
                st.error(f"Error saving measurement: {str(e)}")
            finally:
                db.close()

def show_measurement_history():
    """Show historical health measurements"""
    st.subheader("Measurement History")
    
    db = SessionLocal()
    try:
        measurements = db.query(HealthMeasurement)\
            .filter(HealthMeasurement.user_id == st.session_state.user['id'])\
            .order_by(desc(HealthMeasurement.measurement_date))\
            .limit(50)\
            .all()
        
        if not measurements:
            st.info("No measurements recorded yet. Add your first measurement above!")
            return
        
        # Create DataFrame for display
        data = []
        for m in measurements:
            bmi = None
            weight = m.weight_kg
            height = m.height_cm
            if weight is not None and height is not None and weight > 0 and height > 0:
                height_m = height / 100
                bmi = weight / (height_m ** 2)
            
            bp_reading = ""
            systolic = m.blood_pressure_systolic
            diastolic = m.blood_pressure_diastolic
            if systolic is not None and diastolic is not None and systolic > 0 and diastolic > 0:
                bp_reading = f"{systolic}/{diastolic}"
            
            complications_text = m.complications or ''
            complications_display = complications_text[:50] + '...' if complications_text and len(complications_text) > 50 else (complications_text or '-')
            
            data.append({
                'Date': m.measurement_date.strftime('%Y-%m-%d'),
                'Weight (kg)': weight if weight else '-',
                'Height (cm)': height if height else '-',
                'BMI': f"{bmi:.1f}" if bmi else '-',
                'Blood Pressure': bp_reading or '-',
                'Blood Sugar (mg/dL)': m.blood_sugar_mg_dl if m.blood_sugar_mg_dl else '-',
                'Blood Group': m.blood_group if m.blood_group else '-',
                'Complications': complications_display
            })
        
        df = pd.DataFrame(data)
        st.dataframe(df, use_container_width=True)
        
        # Show detailed view for selected measurement
        if st.button("View Detailed Records"):
            st.subheader("Detailed Records")
            for i, m in enumerate(measurements[:10]):  # Show last 10 detailed
                with st.expander(f"📅 {m.measurement_date.strftime('%Y-%m-%d %H:%M')}"):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        weight = m.weight_kg
                        height = m.height_cm
                        if weight is not None and weight > 0:
                            st.metric("Weight", f"{weight} kg")
                        if height is not None and height > 0:
                            st.metric("Height", f"{height} cm")
                        if weight is not None and height is not None and weight > 0 and height > 0:
                            height_m = height / 100
                            bmi = weight / (height_m ** 2)
                            st.metric("BMI", f"{bmi:.1f}")
                    
                    with col2:
                        systolic = m.blood_pressure_systolic
                        diastolic = m.blood_pressure_diastolic
                        if systolic is not None and diastolic is not None and systolic > 0 and diastolic > 0:
                            st.metric("Blood Pressure", f"{systolic}/{diastolic} mmHg")
                        blood_sugar = m.blood_sugar_mg_dl
                        if blood_sugar is not None and blood_sugar > 0:
                            st.metric("Blood Sugar", f"{blood_sugar} mg/dL")
                        blood_group = m.blood_group
                        if blood_group is not None and blood_group.strip():
                            st.metric("Blood Group", blood_group)
                    
                    complications = m.complications
                    if complications is not None and complications.strip():
                        st.text_area("Complications/Notes", value=complications, disabled=True, key=f"comp_{i}")
        
    except Exception as e:
        st.error(f"Error loading measurement history: {str(e)}")
    finally:
        db.close()

def show_health_summary():
    """Show health summary and trends"""
    st.subheader("Health Summary")
    
    db = SessionLocal()
    try:
        measurements = db.query(HealthMeasurement)\
            .filter(HealthMeasurement.user_id == st.session_state.user['id'])\
            .order_by(desc(HealthMeasurement.measurement_date))\
            .all()
        
        if not measurements:
            st.info("No measurements available for summary")
            return
        
        # Latest measurements
        latest = measurements[0]
        st.subheader("📊 Latest Measurements")
        
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            weight = latest.weight_kg
            height = latest.height_cm
            if weight is not None and weight > 0:
                st.metric("Weight", f"{weight} kg")
            if height is not None and height > 0:
                st.metric("Height", f"{height} cm")
        
        with col2:
            weight = latest.weight_kg
            height = latest.height_cm
            if weight is not None and height is not None and weight > 0 and height > 0:
                height_m = height / 100
                bmi = weight / (height_m ** 2)
                st.metric("BMI", f"{bmi:.1f}")
                
                # BMI category
                if bmi < 18.5:
                    bmi_category = "Underweight"
                    color = "blue"
                elif bmi < 25:
                    bmi_category = "Normal"
                    color = "green"
                elif bmi < 30:
                    bmi_category = "Overweight"
                    color = "orange"
                else:
                    bmi_category = "Obese"
                    color = "red"
                
                st.markdown(f"<p style='color: {color}'>Category: {bmi_category}</p>", unsafe_allow_html=True)
        
        with col3:
            systolic = latest.blood_pressure_systolic
            diastolic = latest.blood_pressure_diastolic
            if systolic is not None and diastolic is not None and systolic > 0 and diastolic > 0:
                st.metric("Blood Pressure", f"{systolic}/{diastolic}")
                
                # BP category
                
                if systolic < 120 and diastolic < 80:
                    bp_category = "Normal"
                    bp_color = "green"
                elif systolic < 130 and diastolic < 80:
                    bp_category = "Elevated"
                    bp_color = "orange"
                elif systolic < 140 or diastolic < 90:
                    bp_category = "High (Stage 1)"
                    bp_color = "red"
                else:
                    bp_category = "High (Stage 2)"
                    bp_color = "red"
                
                st.markdown(f"<p style='color: {bp_color}'>Status: {bp_category}</p>", unsafe_allow_html=True)
        
        with col4:
            sugar = latest.blood_sugar_mg_dl
            if sugar is not None and sugar > 0:
                st.metric("Blood Sugar", f"{sugar} mg/dL")
                
                # Blood sugar category (fasting)
                if sugar < 100:
                    sugar_category = "Normal"
                    sugar_color = "green"
                elif sugar < 126:
                    sugar_category = "Pre-diabetic"
                    sugar_color = "orange"
                else:
                    sugar_category = "Diabetic range"
                    sugar_color = "red"
                
                st.markdown(f"<p style='color: {sugar_color}'>Status: {sugar_category}</p>", unsafe_allow_html=True)
        
        with col5:
            blood_group = latest.blood_group
            if blood_group is not None and blood_group.strip():
                st.metric("Blood Group", blood_group)
                rh_type = "Rh Positive" if "+" in blood_group else "Rh Negative"
                st.markdown(f"<p style='color: blue'>Type: {rh_type}</p>", unsafe_allow_html=True)
        
        # Show trends if we have multiple measurements
        if len(measurements) > 1:
            st.subheader("📈 Health Trends")
            
            # Create trend data
            dates = [m.measurement_date for m in reversed(measurements[-10:])]  # Last 10 measurements
            weights = [m.weight_kg for m in reversed(measurements[-10:]) if m.weight_kg is not None and m.weight_kg > 0]
            bp_systolic = [m.blood_pressure_systolic for m in reversed(measurements[-10:]) if m.blood_pressure_systolic is not None and m.blood_pressure_systolic > 0]
            blood_sugars = [m.blood_sugar_mg_dl for m in reversed(measurements[-10:]) if m.blood_sugar_mg_dl is not None and m.blood_sugar_mg_dl > 0]
            
            if len(weights) > 1:
                weight_change = weights[-1] - weights[0]
                st.metric("Weight Trend", 
                         f"{weights[-1]} kg", 
                         f"{weight_change:+.1f} kg")
            
            if len(bp_systolic) > 1:
                bp_change = bp_systolic[-1] - bp_systolic[0]
                st.metric("Systolic BP Trend", 
                         f"{bp_systolic[-1]} mmHg", 
                         f"{bp_change:+d} mmHg")
        
        # Recent complications
        recent_complications = [m for m in measurements[:5] if m.complications is not None and m.complications.strip()]
        if recent_complications:
            st.subheader("📝 Recent Complications/Notes")
            for m in recent_complications:
                st.text_area(
                    f"{m.measurement_date.strftime('%Y-%m-%d')}", 
                    value=m.complications, 
                    disabled=True,
                    key=f"recent_comp_{m.id}"
                )
        
    except Exception as e:
        st.error(f"Error loading health summary: {str(e)}")
    finally:
        db.close()

def get_latest_health_data(user_id):
    """Get latest health measurements for a user"""
    db = SessionLocal()
    try:
        latest = db.query(HealthMeasurement)\
            .filter(HealthMeasurement.user_id == user_id)\
            .order_by(desc(HealthMeasurement.measurement_date))\
            .first()
        return latest
    finally:
        db.close()