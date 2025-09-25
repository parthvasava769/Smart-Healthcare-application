"""
Language translations for the health prediction system.
Supports English and Hindi languages.
"""

TRANSLATIONS = {
    'en': {
        # Main UI
        'page_title': 'Smart Health Prediction System',
        'app_title': '🏥 Smart Health Prediction System',
        'app_subtitle': '*AI-powered disease prediction based on symptoms*',
        'language_selector': 'Language / भाषा',
        'symptom_selection': '🔍 Symptom Selection',
        'symptom_instruction': 'Select the symptoms you are currently experiencing:',
        'choose_symptoms': 'Choose symptoms:',
        'symptom_help': 'You can select multiple symptoms. Type to search for specific symptoms.',
        'predict_button': '🔮 Predict Diseases',
        'selected_count': 'Selected {} symptom(s)',
        'analyzing': 'Analyzing symptoms...',
        
        # Medical disclaimer
        'disclaimer_title': '⚠️ **IMPORTANT MEDICAL DISCLAIMER**',
        'disclaimer_text': '''
This tool is for informational purposes only and is NOT a substitute for professional medical advice, diagnosis, or treatment.

**Please note:**
- This system cannot replace a qualified healthcare professional
- Always consult with a doctor for accurate diagnosis and treatment
- Seek immediate medical attention for serious or emergency symptoms
- Do not ignore or delay seeking medical advice based on this tool's predictions

If you are experiencing a medical emergency, call emergency services immediately.
        ''',
        
        # Results
        'prediction_results': '🔍 Prediction Results',
        'no_predictions': 'No predictions could be made with the selected symptoms. Please consult a healthcare professional.',
        'selected_symptoms': '**Selected Symptoms:**',
        'top_conditions': '**Top Possible Conditions:**',
        'description': '**Description:**',
        'severity': '**Severity:**',
        'duration': '**Typical Duration:**',
        'common_symptoms': '**Common Symptoms:**',
        'treatment': '**General Treatment:**',
        'confidence': 'Prediction confidence:',
        
        # Recommendations
        'recommendations': '💡 Recommendations',
        'high_confidence': '''
**High Confidence Prediction Detected**

The system has high confidence in its top prediction. While this can be informative:
- This is still not a medical diagnosis
- Consider consulting a healthcare professional
- Monitor your symptoms closely
        ''',
        'moderate_confidence': '''
**Moderate Confidence Predictions**

Several conditions are possible based on your symptoms:
- Keep track of symptom changes
- Consider seeing a healthcare provider if symptoms persist
- Practice general wellness measures
        ''',
        'low_confidence': '''
**Low Confidence Predictions**

Your symptoms might be mild or non-specific:
- Monitor symptoms for changes
- Rest and stay hydrated
- Consult a doctor if symptoms worsen or persist
        ''',
        'emergency_warning': '''
⚠️ **POTENTIAL EMERGENCY SYMPTOMS DETECTED**

You have selected symptoms that could indicate a serious condition:
- Seek immediate medical attention
- Consider calling emergency services
- Do not delay medical care
        ''',
        
        # Sidebar
        'about_system': '📋 About This System',
        'about_text': '''
This system uses machine learning to analyze symptoms and predict potential diseases.

**Features:**
- AI-powered symptom analysis
- Top disease predictions with confidence scores
- Detailed disease information
- Safety warnings and medical guidance
        ''',
        'how_it_works': 'ℹ️ How does this system work?',
        'how_it_works_text': '''
This health prediction system uses machine learning to analyze your symptoms and suggest possible conditions.

**How it works:**
1. You select symptoms you're experiencing
2. Our AI model analyzes the combination of symptoms
3. The system provides predictions with confidence scores
4. Results are ranked by likelihood

**Important Notes:**
- The system is trained on common diseases and symptoms
- Predictions are based on statistical patterns, not medical diagnosis
- Accuracy may vary depending on symptom combination
- Always verify with healthcare professionals

**When to seek immediate medical attention:**
- Severe chest pain or difficulty breathing
- Signs of stroke (sudden numbness, confusion, severe headache)
- High fever with severe symptoms
- Any symptoms that seem serious or life-threatening
        ''',
        'remember': '**Remember:** This tool supplements but never replaces professional medical care.',
        
        # Quick Actions
        'quick_actions': '🚀 Quick Actions',
        'clear_symptoms': '🔄 Clear All Symptoms',
        'get_help': '❓ Get Help',
        'common_symptoms': '📋 Common Symptoms',
        'help_text': '''
**Need Help?**

1. Select symptoms you're currently experiencing
2. Click 'Predict Diseases' to get analysis
3. Review results carefully
4. Always consult healthcare professionals for serious concerns

For emergencies, call your local emergency number immediately.
        ''',
        'common_symptoms_text': '''
**Most Common Symptoms by Category:**

**Respiratory:** Cough, shortness of breath, sore throat
**General:** Fever, fatigue, body aches, headache
**Digestive:** Nausea, stomach pain, loss of appetite
**Neurological:** Dizziness, blurred vision, severe headache
        ''',
        
        # Footer
        'emergency_numbers': '**Emergency Numbers:**',
        'emergency_text': '🚨 Emergency: Call local emergency services',
        'poison_control': '🏥 Poison Control: Contact local poison control',
        'when_seek_help': '**When to Seek Help:**',
        'seek_help_points': ['• Severe or worsening symptoms', '• Symptoms lasting > 1 week', '• Any concerning changes'],
        'system_stats': '**System Stats:**',
        'symptoms_analyzed': '{} symptoms analyzed',
        'diseases_covered': '{} diseases covered',
        'ai_powered': '• AI-powered predictions',
        'privacy_notice': '''
🔒 **Privacy & Safety:** This application does not store any personal health information. 
All analysis is performed locally and no data is transmitted or saved.
        ''',
        
        # Validation
        'select_symptom': 'Please select at least one symptom.',
        'max_symptoms': 'Please select no more than 10 symptoms for better accuracy.',
        'error_occurred': 'An error occurred during prediction: {}',
        'try_again': 'Please try again or contact support if the problem persists.'
    },
    
    'hi': {
        # Main UI
        'page_title': 'स्मार्ट स्वास्थ्य भविष्यवाणी प्रणाली',
        'app_title': '🏥 स्मार्ट स्वास्थ्य भविष्यवाणी प्रणाली',
        'app_subtitle': '*लक्षणों के आधार पर AI-संचालित रोग भविष्यवाणी*',
        'language_selector': 'भाषा / Language',
        'symptom_selection': '🔍 लक्षण चयन',
        'symptom_instruction': 'वे लक्षण चुनें जो आप वर्तमान में अनुभव कर रहे हैं:',
        'choose_symptoms': 'लक्षण चुनें:',
        'symptom_help': 'आप कई लक्षण चुन सकते हैं। विशिष्ट लक्षणों की खोज के लिए टाइप करें।',
        'predict_button': '🔮 रोगों की भविष्यवाणी करें',
        'selected_count': '{} लक्षण चयनित',
        'analyzing': 'लक्षणों का विश्लेषण कर रहे हैं...',
        
        # Medical disclaimer
        'disclaimer_title': '⚠️ **महत्वपूर्ण चिकित्सा अस्वीकरण**',
        'disclaimer_text': '''
यह उपकरण केवल सूचनात्मक उद्देश्यों के लिए है और पेशेवर चिकित्सा सलाह, निदान या उपचार का विकल्प नहीं है।

**कृपया ध्यान दें:**
- यह प्रणाली एक योग्य स्वास्थ्य सेवा पेशेवर की जगह नहीं ले सकती
- सटीक निदान और उपचार के लिए हमेशा डॉक्टर से सलाह लें
- गंभीर या आपातकालीन लक्षणों के लिए तुरंत चिकित्सा सहायता लें
- इस उपकरण की भविष्यवाणियों के आधार पर चिकित्सा सलाह को नजरअंदाज या देरी न करें

यदि आप चिकित्सा आपातकाल का सामना कर रहे हैं, तो तुरंत आपातकालीन सेवाओं को कॉल करें।
        ''',
        
        # Results
        'prediction_results': '🔍 भविष्यवाणी परिणाम',
        'no_predictions': 'चयनित लक्षणों के साथ कोई भविष्यवाणी नहीं की जा सकी। कृपया स्वास्थ्य सेवा पेशेवर से सलाह लें।',
        'selected_symptoms': '**चयनित लक्षण:**',
        'top_conditions': '**शीर्ष संभावित स्थितियां:**',
        'description': '**विवरण:**',
        'severity': '**गंभीरता:**',
        'duration': '**सामान्य अवधि:**',
        'common_symptoms': '**सामान्य लक्षण:**',
        'treatment': '**सामान्य उपचार:**',
        'confidence': 'भविष्यवाणी विश्वास:',
        
        # Recommendations
        'recommendations': '💡 सिफारिशें',
        'high_confidence': '''
**उच्च विश्वास भविष्यवाणी का पता चला**

सिस्टम की अपनी शीर्ष भविष्यवाणी में उच्च विश्वास है। जबकि यह जानकारीपूर्ण हो सकता है:
- यह अभी भी चिकित्सा निदान नहीं है
- स्वास्थ्य सेवा पेशेवर से सलाह लेने पर विचार करें
- अपने लक्षणों की बारीकी से निगरानी करें
        ''',
        'moderate_confidence': '''
**मध्यम विश्वास भविष्यवाणियां**

आपके लक्षणों के आधार पर कई स्थितियां संभव हैं:
- लक्षण परिवर्तनों का ट्रैक रखें
- यदि लक्षण बने रहते हैं तो स्वास्थ्य सेवा प्रदाता से मिलने पर विचार करें
- सामान्य कल्याण उपायों का अभ्यास करें
        ''',
        'low_confidence': '''
**कम विश्वास भविष्यवाणियां**

आपके लक्षण हल्के या गैर-विशिष्ट हो सकते हैं:
- परिवर्तनों के लिए लक्षणों की निगरानी करें
- आराम करें और हाइड्रेटेड रहें
- यदि लक्षण बिगड़ते या बने रहते हैं तो डॉक्टर से सलाह लें
        ''',
        'emergency_warning': '''
⚠️ **संभावित आपातकालीन लक्षण का पता चला**

आपने ऐसे लक्षण चुने हैं जो गंभीर स्थिति का संकेत दे सकते हैं:
- तुरंत चिकित्सा सहायता लें
- आपातकालीन सेवाओं को कॉल करने पर विचार करें
- चिकित्सा देखभाल में देरी न करें
        ''',
        
        # Sidebar
        'about_system': '📋 इस प्रणाली के बारे में',
        'about_text': '''
यह प्रणाली लक्षणों का विश्लेषण करने और संभावित बीमारियों की भविष्यवाणी करने के लिए मशीन लर्निंग का उपयोग करती है।

**विशेषताएं:**
- AI-संचालित लक्षण विश्लेषण
- विश्वास स्कोर के साथ शीर्ष रोग भविष्यवाणियां
- विस्तृत रोग जानकारी
- सुरक्षा चेतावनी और चिकित्सा मार्गदर्शन
        ''',
        'how_it_works': 'ℹ️ यह प्रणाली कैसे काम करती है?',
        'how_it_works_text': '''
यह स्वास्थ्य भविष्यवाणी प्रणाली आपके लक्षणों का विश्लेषण करने और संभावित स्थितियों का सुझाव देने के लिए मशीन लर्निंग का उपयोग करती है।

**यह कैसे काम करता है:**
1. आप अपने अनुभव किए जा रहे लक्षण चुनते हैं
2. हमारा AI मॉडल लक्षणों के संयोजन का विश्लेषण करता है
3. प्रणाली विश्वास स्कोर के साथ भविष्यवाणियां प्रदान करती है
4. परिणाम संभावना के आधार पर रैंक किए जाते हैं

**महत्वपूर्ण नोट्स:**
- प्रणाली सामान्य बीमारियों और लक्षणों पर प्रशिक्षित है
- भविष्यवाणियां सांख्यिकीय पैटर्न पर आधारित हैं, चिकित्सा निदान नहीं
- लक्षण संयोजन के आधार पर सटीकता भिन्न हो सकती है
- हमेशा स्वास्थ्य सेवा पेशेवरों के साथ सत्यापित करें

**तत्काल चिकित्सा सहायता कब लें:**
- गंभीर छाती दर्द या सांस लेने में कठिनाई
- स्ट्रोक के संकेत (अचानक सुन्नता, भ्रम, गंभीर सिरदर्द)
- गंभीर लक्षणों के साथ तेज बुखार
- कोई भी लक्षण जो गंभीर या जीवन-घातक लगे
        ''',
        'remember': '**याद रखें:** यह उपकरण पेशेवर चिकित्सा देखभाल का पूरक है लेकिन कभी भी इसकी जगह नहीं लेता।',
        
        # Quick Actions
        'quick_actions': '🚀 त्वरित क्रियाएं',
        'clear_symptoms': '🔄 सभी लक्षण साफ़ करें',
        'get_help': '❓ सहायता प्राप्त करें',
        'common_symptoms': '📋 सामान्य लक्षण',
        'help_text': '''
**सहायता चाहिए?**

1. वे लक्षण चुनें जो आप वर्तमान में अनुभव कर रहे हैं
2. विश्लेषण प्राप्त करने के लिए 'रोगों की भविष्यवाणी करें' पर क्लिक करें
3. परिणामों की सावधानीपूर्वक समीक्षा करें
4. गंभीर चिंताओं के लिए हमेशा स्वास्थ्य सेवा पेशेवरों से सलाह लें

आपातकाल के लिए, तुरंत अपने स्थानीय आपातकालीन नंबर पर कॉल करें।
        ''',
        'common_symptoms_text': '''
**श्रेणी के अनुसार सबसे सामान्य लक्षण:**

**श्वसन:** खांसी, सांस की तकलीफ, गले में खराश
**सामान्य:** बुखार, थकान, शरीर में दर्द, सिरदर्द
**पाचन:** मतली, पेट दर्द, भूख न लगना
**न्यूरोलॉजिकल:** चक्कर आना, धुंधली दृष्टि, गंभीर सिरदर्द
        ''',
        
        # Footer
        'emergency_numbers': '**आपातकालीन नंबर:**',
        'emergency_text': '🚨 आपातकाल: स्थानीय आपातकालीन सेवाओं को कॉल करें',
        'poison_control': '🏥 पॉइज़न कंट्रोल: स्थानीय पॉइज़न कंट्रोल से संपर्क करें',
        'when_seek_help': '**सहायता कब लें:**',
        'seek_help_points': ['• गंभीर या बिगड़ते लक्षण', '• 1 सप्ताह से अधिक समय तक रहने वाले लक्षण', '• कोई भी चिंताजनक परिवर्तन'],
        'system_stats': '**सिस्टम आंकड़े:**',
        'symptoms_analyzed': '{} लक्षणों का विश्लेषण',
        'diseases_covered': '{} बीमारियां कवर',
        'ai_powered': '• AI-संचालित भविष्यवाणियां',
        'privacy_notice': '''
🔒 **गोपनीयता और सुरक्षा:** यह एप्लिकेशन कोई व्यक्तिगत स्वास्थ्य जानकारी संग्रहीत नहीं करती। 
सभी विश्लेषण स्थानीय रूप से किया जाता है और कोई डेटा प्रेषित या सहेजा नहीं जाता।
        ''',
        
        # Validation
        'select_symptom': 'कृपया कम से कम एक लक्षण चुनें।',
        'max_symptoms': 'बेहतर सटीकता के लिए कृपया 10 से अधिक लक्षण न चुनें।',
        'error_occurred': 'भविष्यवाणी के दौरान एक त्रुटि हुई: {}',
        'try_again': 'कृपया फिर से प्रयास करें या यदि समस्या बनी रहती है तो सहायता से संपर्क करें।'
    }
}

# Hindi translations for symptom display names
SYMPTOM_TRANSLATIONS = {
    'en': {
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
    },
    'hi': {
        'runny_nose': 'नाक बहना',
        'sneezing': 'छींक आना',
        'sore_throat': 'गले में खराश',
        'cough': 'खांसी',
        'fatigue': 'थकान',
        'fever': 'बुखार',
        'body_aches': 'शरीर में दर्द',
        'headache': 'सिरदर्द',
        'high_fever': 'तेज बुखार',
        'chills': 'ठंड लगना',
        'muscle_pain': 'मांसपेशियों में दर्द',
        'dry_cough': 'सूखी खांसी',
        'loss_of_taste': 'स्वाद का चले जाना',
        'shortness_of_breath': 'सांस लेने में तकलीफ',
        'loss_of_smell': 'गंध का चले जाना',
        'severe_headache': 'तेज सिरदर्द',
        'nausea': 'मतली',
        'light_sensitivity': 'प्रकाश संवेदनशीलता',
        'vomiting': 'उल्टी',
        'sound_sensitivity': 'आवाज संवेदनशीलता',
        'visual_disturbances': 'दृष्टि संबंधी समस्याएं',
        'dizziness': 'चक्कर आना',
        'blurred_vision': 'धुंधली दृष्टि',
        'chest_pain': 'छाती में दर्द',
        'excessive_thirst': 'अत्यधिक प्यास',
        'frequent_urination': 'बार-बार पेशाब आना',
        'increased_hunger': 'बढ़ी हुई भूख',
        'weight_loss': 'वजन घटना',
        'slow_healing': 'धीमी घाव भरना',
        'cough_with_phlegm': 'कफ के साथ खांसी',
        'productive_cough': 'कफ वाली खांसी',
        'difficulty_breathing': 'सांस लेने में कठिनाई',
        'persistent_cough': 'लगातार खांसी',
        'mucus_production': 'कफ बनना',
        'chest_discomfort': 'छाती में परेशानी',
        'wheezing': 'सांस में घरघराहट',
        'chronic_cough': 'पुरानी खांसी',
        'stomach_pain': 'पेट दर्द',
        'bloating': 'पेट फूलना',
        'upper_abdominal_pain': 'ऊपरी पेट में दर्द',
        'loss_of_appetite': 'भूख न लगना',
        'heartburn': 'सीने में जलन',
        'rapid_heartbeat': 'तेज दिल की धड़कन',
        'sweating': 'पसीना आना',
        'restlessness': 'बेचैनी',
        'panic_attacks': 'पैनिक अटैक',
        'difficulty_concentrating': 'ध्यान केंद्रित करने में कठिनाई',
        'weakness': 'कमजोरी',
        'pale_skin': 'पीली त्वचा',
        'cold_hands': 'ठंडे हाथ और पैर',
        'itchy_eyes': 'आंखों में खुजली',
        'nasal_congestion': 'नाक बंद होना',
        'watery_eyes': 'आंखों से पानी आना',
        'itchy_throat': 'गले में खुजली',
        'mild_fever': 'हल्का बुखार'
    }
}

def get_translation(key, language='en'):
    """Get translation for a given key and language."""
    return TRANSLATIONS.get(language, TRANSLATIONS['en']).get(key, TRANSLATIONS['en'].get(key, key))

def get_symptom_translation(symptom, language='en'):
    """Get symptom translation for a given language."""
    return SYMPTOM_TRANSLATIONS.get(language, SYMPTOM_TRANSLATIONS['en']).get(symptom, symptom)