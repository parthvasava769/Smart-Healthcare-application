"""
Machine learning model trainer for the health prediction system.
This module handles the training and saving of the prediction model.
"""

import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.multioutput import MultiOutputClassifier
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import pickle
import os
from disease_data import TRAINING_DATA, SYMPTOMS

class HealthPredictionModel:
    def __init__(self):
        self.vectorizer = TfidfVectorizer()
        self.model = MultinomialNB(alpha=1.0)
        self.label_binarizer = MultiLabelBinarizer()
        self.is_trained = False
        
    def prepare_data(self):
        """Prepare training data for the model."""
        # Convert training data to feature matrix
        X = []
        y = []
        
        for symptoms, disease in TRAINING_DATA:
            # Create binary feature vector for symptoms
            symptom_vector = [1 if symptom in symptoms else 0 for symptom in SYMPTOMS]
            X.append(symptom_vector)
            y.append(disease)
        
        return np.array(X), y
    
    def train(self):
        """Train the machine learning model."""
        print("Preparing training data...")
        X, y = self.prepare_data()
        
        print(f"Training data shape: {X.shape}")
        print(f"Number of unique diseases: {len(set(y))}")
        
        # Check if we have enough data for train-test split
        unique_diseases = len(set(y))
        total_samples = len(y)
        
        if total_samples < unique_diseases * 2:
            # Not enough data for proper split, train on all data
            print("Limited training data. Training on full dataset...")
            self.model.fit(X, y)
            print("Model training completed on full dataset!")
        else:
            # Split data for training and validation
            test_size = max(0.1, min(0.3, (total_samples - unique_diseases) / total_samples))
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=test_size, random_state=42, stratify=y
            )
            
            print("Training model...")
            self.model.fit(X_train, y_train)
            
            # Evaluate model
            y_pred = self.model.predict(X_test)
            accuracy = accuracy_score(y_test, y_pred)
            print(f"Model accuracy: {accuracy:.2f}")
            print("Model training completed!")
        
        self.is_trained = True
        
    def predict(self, symptoms):
        """
        Predict diseases based on input symptoms.
        
        Args:
            symptoms (list): List of symptom names
            
        Returns:
            list: List of tuples (disease_name, confidence_score)
        """
        if not self.is_trained:
            raise ValueError("Model must be trained before making predictions")
        
        # Create feature vector for input symptoms
        symptom_vector = np.array([1 if symptom in symptoms else 0 for symptom in SYMPTOMS]).reshape(1, -1)
        
        # Get prediction probabilities
        probabilities = self.model.predict_proba(symptom_vector)[0]
        classes = self.model.classes_
        
        # Create list of (disease, probability) tuples
        predictions = list(zip(classes, probabilities))
        
        # Sort by probability (descending)
        predictions.sort(key=lambda x: x[1], reverse=True)
        
        return predictions
    
    def save_model(self, filepath='health_model.pkl'):
        """Save the trained model to disk."""
        if not self.is_trained:
            raise ValueError("Model must be trained before saving")
        
        model_data = {
            'model': self.model,
            'symptoms': SYMPTOMS,
            'is_trained': self.is_trained
        }
        
        with open(filepath, 'wb') as f:
            pickle.dump(model_data, f)
        
        print(f"Model saved to {filepath}")
    
    def load_model(self, filepath='health_model.pkl'):
        """Load a trained model from disk."""
        if os.path.exists(filepath):
            with open(filepath, 'rb') as f:
                model_data = pickle.load(f)
            
            self.model = model_data['model']
            self.is_trained = model_data['is_trained']
            print(f"Model loaded from {filepath}")
            return True
        else:
            print(f"Model file {filepath} not found")
            return False

def train_and_save_model():
    """Train the model and save it for use in the application."""
    model = HealthPredictionModel()
    
    # Try to load existing model first
    if not model.load_model():
        print("No existing model found. Training new model...")
        model.train()
        model.save_model()
    else:
        print("Existing model loaded successfully!")
    
    return model

if __name__ == "__main__":
    # Train and save the model
    model = train_and_save_model()
    
    # Test the model with sample symptoms
    test_symptoms = ['fever', 'cough', 'fatigue']
    predictions = model.predict(test_symptoms)
    
    print(f"\nTest prediction for symptoms: {test_symptoms}")
    for disease, confidence in predictions[:3]:
        print(f"{disease}: {confidence:.2%}")
