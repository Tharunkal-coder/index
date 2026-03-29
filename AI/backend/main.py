import fastapi
import fastapi.middleware.cors
from pydantic import BaseModel
import random
import json

app = fastapi.FastAPI()

app.add_middleware(
    fastapi.middleware.cors.CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Comprehensive disease database with symptoms, descriptions, and precautions
DISEASE_DATABASE = {
    "Common Cold": {
        "symptoms": ["runny nose", "sneezing", "sore throat", "cough", "congestion", "mild fever", "fatigue", "headache"],
        "description": "A viral infection of your nose and throat (upper respiratory tract). It's usually harmless, although it might not feel that way.",
        "precautions": [
            "Rest and get plenty of sleep",
            "Stay hydrated with water, juice, and warm liquids",
            "Use a humidifier to add moisture to the air",
            "Gargle with salt water for sore throat",
            "Take over-the-counter cold medications for symptom relief"
        ],
        "severity": "mild"
    },
    "Influenza (Flu)": {
        "symptoms": ["high fever", "body aches", "fatigue", "cough", "headache", "chills", "sore throat", "runny nose", "muscle pain"],
        "description": "A contagious respiratory illness caused by influenza viruses. It can cause mild to severe illness, and at times can lead to death.",
        "precautions": [
            "Get plenty of rest",
            "Drink clear fluids like water, broth, or sports drinks",
            "Take antiviral medications if prescribed within 48 hours",
            "Stay home to prevent spreading the virus",
            "Consider annual flu vaccination for prevention"
        ],
        "severity": "moderate"
    },
    "COVID-19": {
        "symptoms": ["fever", "dry cough", "fatigue", "loss of taste", "loss of smell", "shortness of breath", "body aches", "headache", "sore throat", "congestion"],
        "description": "An infectious disease caused by the SARS-CoV-2 virus. Most people infected will experience mild to moderate respiratory illness.",
        "precautions": [
            "Isolate yourself from others",
            "Monitor your symptoms closely",
            "Seek medical attention if symptoms worsen",
            "Stay hydrated and rest",
            "Consider getting tested and follow local health guidelines"
        ],
        "severity": "moderate"
    },
    "Allergic Rhinitis": {
        "symptoms": ["sneezing", "runny nose", "itchy eyes", "watery eyes", "congestion", "itchy nose", "postnasal drip"],
        "description": "An allergic response causing sneezing, itchy eyes, and other similar symptoms. Often triggered by pollen, dust mites, or pet dander.",
        "precautions": [
            "Avoid known allergens",
            "Keep windows closed during high pollen seasons",
            "Use air purifiers with HEPA filters",
            "Take antihistamines as recommended",
            "Consider immunotherapy for long-term relief"
        ],
        "severity": "mild"
    },
    "Migraine": {
        "symptoms": ["severe headache", "nausea", "sensitivity to light", "sensitivity to sound", "visual disturbances", "vomiting", "throbbing pain"],
        "description": "A neurological condition characterized by intense, debilitating headaches. Often accompanied by nausea and sensitivity to light and sound.",
        "precautions": [
            "Rest in a quiet, dark room",
            "Apply cold or warm compresses to your head",
            "Stay hydrated",
            "Identify and avoid triggers",
            "Take prescribed migraine medications at onset"
        ],
        "severity": "moderate"
    },
    "Gastroenteritis": {
        "symptoms": ["diarrhea", "nausea", "vomiting", "stomach cramps", "abdominal pain", "fever", "headache", "muscle aches"],
        "description": "An intestinal infection marked by diarrhea, cramps, nausea, vomiting, and fever. Often called the stomach flu.",
        "precautions": [
            "Stay hydrated with oral rehydration solutions",
            "Rest your stomach by eating bland foods",
            "Avoid dairy, caffeine, and fatty foods",
            "Practice good hand hygiene",
            "Gradually return to normal diet as symptoms improve"
        ],
        "severity": "moderate"
    },
    "Hypertension": {
        "symptoms": ["headache", "shortness of breath", "nosebleeds", "dizziness", "chest pain", "fatigue", "vision problems"],
        "description": "A condition in which the force of the blood against the artery walls is too high. Often called the silent killer as it may have no symptoms.",
        "precautions": [
            "Reduce sodium intake",
            "Exercise regularly for at least 30 minutes daily",
            "Maintain a healthy weight",
            "Limit alcohol consumption",
            "Take prescribed blood pressure medications consistently"
        ],
        "severity": "serious"
    },
    "Type 2 Diabetes": {
        "symptoms": ["increased thirst", "frequent urination", "increased hunger", "fatigue", "blurred vision", "slow healing wounds", "tingling in hands or feet"],
        "description": "A chronic condition that affects the way your body metabolizes sugar (glucose). It can develop at any age but is more common in adults.",
        "precautions": [
            "Monitor blood sugar levels regularly",
            "Follow a balanced, low-sugar diet",
            "Exercise regularly",
            "Take medications as prescribed",
            "Maintain regular check-ups with healthcare provider"
        ],
        "severity": "serious"
    },
    "Asthma": {
        "symptoms": ["wheezing", "shortness of breath", "chest tightness", "coughing", "difficulty breathing", "rapid breathing"],
        "description": "A condition in which your airways narrow and swell and may produce extra mucus. This can make breathing difficult and trigger coughing and wheezing.",
        "precautions": [
            "Identify and avoid triggers",
            "Use prescribed inhalers correctly",
            "Keep rescue inhaler readily available",
            "Follow your asthma action plan",
            "Monitor peak flow readings regularly"
        ],
        "severity": "moderate"
    },
    "Pneumonia": {
        "symptoms": ["cough with phlegm", "fever", "chills", "shortness of breath", "chest pain", "fatigue", "nausea", "confusion"],
        "description": "An infection that inflames the air sacs in one or both lungs. The air sacs may fill with fluid or pus, causing cough with phlegm or pus, fever, and difficulty breathing.",
        "precautions": [
            "Complete the full course of prescribed antibiotics",
            "Get plenty of rest",
            "Stay hydrated",
            "Use a humidifier",
            "Seek emergency care if breathing becomes difficult"
        ],
        "severity": "serious"
    },
    "Bronchitis": {
        "symptoms": ["cough", "mucus production", "fatigue", "shortness of breath", "chest discomfort", "mild fever", "chills"],
        "description": "Inflammation of the lining of bronchial tubes, which carry air to and from the lungs. Often develops from a cold or other respiratory infection.",
        "precautions": [
            "Rest and drink plenty of fluids",
            "Use a humidifier",
            "Avoid smoke and air pollutants",
            "Take over-the-counter pain relievers",
            "Use cough suppressants only at night if needed"
        ],
        "severity": "moderate"
    },
    "Sinusitis": {
        "symptoms": ["facial pain", "nasal congestion", "runny nose", "reduced sense of smell", "headache", "cough", "fever", "fatigue"],
        "description": "Inflammation or swelling of the tissue lining the sinuses. When sinuses become blocked and filled with fluid, germs can grow and cause an infection.",
        "precautions": [
            "Use saline nasal spray",
            "Apply warm compresses to face",
            "Use a humidifier",
            "Stay hydrated",
            "Take decongestants as recommended"
        ],
        "severity": "mild"
    },
    "Urinary Tract Infection": {
        "symptoms": ["frequent urination", "burning sensation when urinating", "cloudy urine", "strong-smelling urine", "pelvic pain", "blood in urine"],
        "description": "An infection in any part of the urinary system. Most infections involve the lower urinary tract — the bladder and the urethra.",
        "precautions": [
            "Drink plenty of water",
            "Complete full course of antibiotics",
            "Urinate frequently",
            "Practice good hygiene",
            "Avoid irritating feminine products"
        ],
        "severity": "moderate"
    },
    "Arthritis": {
        "symptoms": ["joint pain", "stiffness", "swelling", "reduced range of motion", "redness around joints", "fatigue", "joint warmth"],
        "description": "Inflammation of one or more joints, causing pain and stiffness that can worsen with age. The most common types are osteoarthritis and rheumatoid arthritis.",
        "precautions": [
            "Maintain a healthy weight",
            "Exercise regularly with low-impact activities",
            "Apply heat or cold therapy",
            "Take medications as prescribed",
            "Consider physical therapy"
        ],
        "severity": "moderate"
    },
    "Depression": {
        "symptoms": ["persistent sadness", "loss of interest", "fatigue", "sleep changes", "appetite changes", "difficulty concentrating", "feelings of worthlessness", "thoughts of death"],
        "description": "A mood disorder that causes a persistent feeling of sadness and loss of interest. It affects how you feel, think and behave and can lead to various emotional and physical problems.",
        "precautions": [
            "Seek professional mental health support",
            "Stay connected with friends and family",
            "Exercise regularly",
            "Maintain a regular sleep schedule",
            "Take medications as prescribed by a psychiatrist"
        ],
        "severity": "serious"
    },
    "Anxiety Disorder": {
        "symptoms": ["excessive worry", "restlessness", "rapid heartbeat", "sweating", "trembling", "difficulty sleeping", "difficulty concentrating", "irritability"],
        "description": "A mental health disorder characterized by feelings of worry, anxiety, or fear that are strong enough to interfere with daily activities.",
        "precautions": [
            "Practice relaxation techniques",
            "Exercise regularly",
            "Limit caffeine and alcohol",
            "Get adequate sleep",
            "Consider therapy such as CBT"
        ],
        "severity": "moderate"
    },
    "Anemia": {
        "symptoms": ["fatigue", "weakness", "pale skin", "shortness of breath", "dizziness", "cold hands and feet", "headache", "irregular heartbeat"],
        "description": "A condition in which you lack enough healthy red blood cells to carry adequate oxygen to your body's tissues. Having anemia can make you feel tired and weak.",
        "precautions": [
            "Eat iron-rich foods",
            "Take iron supplements if prescribed",
            "Consume vitamin C to improve iron absorption",
            "Identify and treat underlying causes",
            "Get regular blood tests"
        ],
        "severity": "moderate"
    },
    "Thyroid Disorder": {
        "symptoms": ["fatigue", "weight changes", "sensitivity to cold", "dry skin", "hair loss", "constipation", "depression", "muscle weakness"],
        "description": "Conditions that affect the thyroid gland, a butterfly-shaped gland in the neck. The thyroid controls metabolism through hormone production.",
        "precautions": [
            "Take thyroid medications as prescribed",
            "Get regular thyroid function tests",
            "Maintain a balanced diet",
            "Exercise regularly",
            "Monitor symptoms and report changes to doctor"
        ],
        "severity": "moderate"
    },
    "Skin Infection": {
        "symptoms": ["redness", "swelling", "warmth", "pain", "pus", "fever", "itching", "blisters"],
        "description": "An infection of the skin caused by bacteria, viruses, fungi, or parasites. Symptoms vary depending on the type and severity of infection.",
        "precautions": [
            "Keep the affected area clean and dry",
            "Apply prescribed topical medications",
            "Take antibiotics if prescribed",
            "Avoid scratching",
            "Cover wounds properly"
        ],
        "severity": "mild"
    },
    "Food Poisoning": {
        "symptoms": ["nausea", "vomiting", "diarrhea", "stomach cramps", "fever", "headache", "weakness", "loss of appetite"],
        "description": "Illness caused by eating contaminated food. Infectious organisms — including bacteria, viruses, and parasites — or their toxins are the most common causes.",
        "precautions": [
            "Stay hydrated with clear fluids",
            "Rest your stomach",
            "Gradually introduce bland foods",
            "Avoid dairy and fatty foods",
            "Seek medical attention if symptoms persist"
        ],
        "severity": "moderate"
    },
    "Acid Reflux (GERD)": {
        "symptoms": ["heartburn", "chest pain", "difficulty swallowing", "regurgitation", "chronic cough", "hoarseness", "feeling of lump in throat"],
        "description": "A digestive disorder that occurs when acidic stomach juices back up into the esophagus. This backwash can irritate the lining of your esophagus.",
        "precautions": [
            "Avoid trigger foods like spicy or acidic items",
            "Eat smaller meals",
            "Don't lie down after eating",
            "Elevate head of bed",
            "Take antacids or prescribed medications"
        ],
        "severity": "mild"
    },
    "Conjunctivitis (Pink Eye)": {
        "symptoms": ["redness in eye", "itchy eyes", "watery eyes", "discharge from eye", "crusty eyelashes", "sensitivity to light", "gritty feeling"],
        "description": "Inflammation or infection of the transparent membrane that lines your eyelid and eyeball. Can be caused by viruses, bacteria, or allergies.",
        "precautions": [
            "Avoid touching or rubbing eyes",
            "Wash hands frequently",
            "Use prescribed eye drops",
            "Don't share towels or pillows",
            "Replace eye makeup"
        ],
        "severity": "mild"
    },
    "Kidney Stones": {
        "symptoms": ["severe pain in side and back", "pain during urination", "pink or red urine", "cloudy urine", "nausea", "vomiting", "frequent urination"],
        "description": "Hard deposits made of minerals and salts that form inside your kidneys. They can affect any part of your urinary tract.",
        "precautions": [
            "Drink plenty of water",
            "Reduce sodium intake",
            "Limit animal protein",
            "Take pain medications as needed",
            "Follow dietary recommendations from doctor"
        ],
        "severity": "serious"
    },
    "Appendicitis": {
        "symptoms": ["abdominal pain starting near navel", "pain moving to lower right abdomen", "nausea", "vomiting", "loss of appetite", "fever", "constipation"],
        "description": "Inflammation of the appendix, a finger-shaped pouch that projects from your colon on the lower right side of your abdomen. It's a medical emergency.",
        "precautions": [
            "Seek immediate medical attention",
            "Do not eat or drink until seeing a doctor",
            "Avoid pain medications that may mask symptoms",
            "Surgery is often required",
            "Follow post-operative care instructions"
        ],
        "severity": "emergency"
    },
    "Vertigo": {
        "symptoms": ["spinning sensation", "loss of balance", "nausea", "vomiting", "sweating", "abnormal eye movements", "headache", "ringing in ears"],
        "description": "A sensation of feeling off balance. It's often caused by an inner ear problem and can cause you to feel like you or your surroundings are spinning.",
        "precautions": [
            "Move slowly when changing positions",
            "Sit or lie down when feeling dizzy",
            "Avoid sudden head movements",
            "Use a cane for stability if needed",
            "Perform vestibular rehabilitation exercises"
        ],
        "severity": "moderate"
    },
    "Eczema": {
        "symptoms": ["dry skin", "itching", "red patches", "rough patches", "small raised bumps", "thickened skin", "sensitive skin"],
        "description": "A condition that makes your skin red and itchy. It's common in children but can occur at any age. Eczema is long lasting and tends to flare periodically.",
        "precautions": [
            "Moisturize regularly",
            "Avoid harsh soaps and detergents",
            "Use prescribed topical corticosteroids",
            "Identify and avoid triggers",
            "Keep nails short to prevent scratching"
        ],
        "severity": "mild"
    },
    "Gallstones": {
        "symptoms": ["sudden pain in upper right abdomen", "sudden pain in center of abdomen", "back pain between shoulder blades", "nausea", "vomiting"],
        "description": "Hardened deposits of digestive fluid that can form in your gallbladder. They can range in size from as small as a grain of sand to as large as a golf ball.",
        "precautions": [
            "Maintain a healthy weight",
            "Eat a balanced diet low in fat",
            "Don't skip meals",
            "Lose weight gradually if needed",
            "Consult doctor about surgical options"
        ],
        "severity": "serious"
    },
    "Strep Throat": {
        "symptoms": ["severe sore throat", "painful swallowing", "fever", "red swollen tonsils", "white patches on tonsils", "swollen lymph nodes", "headache", "body aches"],
        "description": "A bacterial infection that can make your throat feel sore and scratchy. It's caused by group A Streptococcus bacteria.",
        "precautions": [
            "Complete full course of antibiotics",
            "Rest and get plenty of sleep",
            "Gargle with warm salt water",
            "Drink warm liquids",
            "Use throat lozenges for pain relief"
        ],
        "severity": "moderate"
    },
    "Chickenpox": {
        "symptoms": ["itchy rash", "fluid-filled blisters", "fever", "fatigue", "loss of appetite", "headache", "body aches"],
        "description": "A highly contagious viral infection causing an itchy, blister-like rash. It's caused by the varicella-zoster virus.",
        "precautions": [
            "Keep skin clean and dry",
            "Avoid scratching",
            "Use calamine lotion",
            "Take antihistamines for itching",
            "Stay isolated until blisters crust over"
        ],
        "severity": "moderate"
    },
    "Meningitis": {
        "symptoms": ["severe headache", "stiff neck", "high fever", "sensitivity to light", "nausea", "vomiting", "confusion", "rash"],
        "description": "An inflammation of the membranes surrounding your brain and spinal cord. It's typically caused by a bacterial or viral infection.",
        "precautions": [
            "Seek immediate emergency medical care",
            "Vaccination can prevent some types",
            "Complete antibiotic treatment if bacterial",
            "Rest in a dark, quiet room",
            "Stay hydrated"
        ],
        "severity": "emergency"
    },
    "Hepatitis": {
        "symptoms": ["fatigue", "nausea", "abdominal pain", "loss of appetite", "dark urine", "jaundice", "joint pain", "fever"],
        "description": "Inflammation of the liver, most commonly caused by a viral infection. The condition can be self-limiting or can progress to fibrosis or liver cancer.",
        "precautions": [
            "Avoid alcohol",
            "Get vaccinated for hepatitis A and B",
            "Take antiviral medications if prescribed",
            "Practice safe hygiene",
            "Get regular liver function tests"
        ],
        "severity": "serious"
    },
    "Tonsillitis": {
        "symptoms": ["sore throat", "difficulty swallowing", "tender lymph nodes", "fever", "bad breath", "headache", "stomachache", "stiff neck"],
        "description": "Inflammation of the tonsils, two oval-shaped pads of tissue at the back of the throat. Often caused by common viruses but bacterial infections may also be the cause.",
        "precautions": [
            "Rest your voice",
            "Drink warm or cold fluids",
            "Gargle with salt water",
            "Take prescribed antibiotics if bacterial",
            "Use throat lozenges"
        ],
        "severity": "moderate"
    },
    "Malaria": {
        "symptoms": ["high fever", "chills", "sweating", "headache", "nausea", "vomiting", "muscle pain", "fatigue", "diarrhea"],
        "description": "A serious and sometimes fatal disease caused by parasites that are transmitted to people through bites of infected mosquitoes.",
        "precautions": [
            "Take antimalarial medications as prescribed",
            "Seek immediate medical attention",
            "Use mosquito nets while sleeping",
            "Apply insect repellent",
            "Wear protective clothing in endemic areas"
        ],
        "severity": "serious"
    },
    "Dengue Fever": {
        "symptoms": ["high fever", "severe headache", "pain behind eyes", "muscle pain", "joint pain", "rash", "nausea", "vomiting", "fatigue"],
        "description": "A mosquito-borne tropical disease caused by the dengue virus. It can develop into severe dengue, which can be life-threatening.",
        "precautions": [
            "Rest and stay hydrated",
            "Take pain relievers with acetaminophen",
            "Avoid aspirin and ibuprofen",
            "Monitor for warning signs of severe dengue",
            "Seek medical care if symptoms worsen"
        ],
        "severity": "serious"
    },
    "Typhoid": {
        "symptoms": ["prolonged high fever", "weakness", "stomach pain", "headache", "loss of appetite", "rash", "constipation or diarrhea"],
        "description": "A bacterial infection that can spread throughout the body, affecting many organs. Caused by Salmonella typhi bacteria.",
        "precautions": [
            "Take antibiotics as prescribed",
            "Stay hydrated",
            "Eat easily digestible foods",
            "Practice good hand hygiene",
            "Get vaccinated before traveling to endemic areas"
        ],
        "severity": "serious"
    },
    "Psoriasis": {
        "symptoms": ["red patches of skin", "silvery scales", "dry cracked skin", "itching", "burning", "thick nails", "swollen joints"],
        "description": "A skin disease that causes red, itchy scaly patches, most commonly on the knees, elbows, trunk and scalp. It tends to go through cycles.",
        "precautions": [
            "Moisturize daily",
            "Use prescribed topical treatments",
            "Take prescribed medications",
            "Avoid triggers like stress and skin injuries",
            "Consider phototherapy treatment"
        ],
        "severity": "moderate"
    },
    "Tuberculosis": {
        "symptoms": ["persistent cough", "coughing up blood", "chest pain", "fatigue", "weight loss", "fever", "night sweats", "loss of appetite"],
        "description": "A potentially serious infectious disease that mainly affects the lungs. It is caused by bacteria that spread from person to person through microscopic droplets.",
        "precautions": [
            "Complete full course of antibiotics (6-9 months)",
            "Cover mouth when coughing",
            "Ventilate living spaces",
            "Isolate during infectious period",
            "Regular follow-up with healthcare provider"
        ],
        "severity": "serious"
    },
    "Heart Disease": {
        "symptoms": ["chest pain", "shortness of breath", "pain in neck jaw or throat", "pain in upper abdomen or back", "numbness in legs or arms", "fatigue", "irregular heartbeat"],
        "description": "A range of conditions that affect your heart, including coronary artery disease, heart rhythm problems, and heart defects you're born with.",
        "precautions": [
            "Follow a heart-healthy diet",
            "Exercise regularly",
            "Maintain healthy weight",
            "Manage stress",
            "Take prescribed medications consistently"
        ],
        "severity": "serious"
    },
    "Stroke": {
        "symptoms": ["sudden numbness", "confusion", "trouble speaking", "vision problems", "severe headache", "difficulty walking", "dizziness", "loss of balance"],
        "description": "A medical emergency that occurs when blood flow to part of your brain is interrupted or reduced. Brain tissue begins to die within minutes.",
        "precautions": [
            "Call emergency services immediately",
            "Note time when symptoms started",
            "Do not drive yourself to hospital",
            "Remember FAST: Face, Arms, Speech, Time",
            "Follow rehabilitation program after treatment"
        ],
        "severity": "emergency"
    },
    "Osteoporosis": {
        "symptoms": ["back pain", "loss of height", "stooped posture", "bone fractures", "weak grip strength"],
        "description": "A condition that weakens bones, making them fragile and more likely to break. It develops slowly over several years.",
        "precautions": [
            "Get adequate calcium and vitamin D",
            "Do weight-bearing exercises",
            "Avoid smoking and excess alcohol",
            "Take prescribed medications",
            "Prevent falls at home"
        ],
        "severity": "moderate"
    },
    "Fibromyalgia": {
        "symptoms": ["widespread pain", "fatigue", "cognitive difficulties", "sleep problems", "headaches", "depression", "anxiety", "tingling in hands and feet"],
        "description": "A disorder characterized by widespread musculoskeletal pain accompanied by fatigue, sleep, memory and mood issues.",
        "precautions": [
            "Exercise regularly with low-impact activities",
            "Get adequate sleep",
            "Reduce stress",
            "Take medications as prescribed",
            "Consider cognitive behavioral therapy"
        ],
        "severity": "moderate"
    },
    "Celiac Disease": {
        "symptoms": ["diarrhea", "bloating", "gas", "fatigue", "weight loss", "anemia", "skin rash", "mouth ulcers"],
        "description": "An immune reaction to eating gluten, a protein found in wheat, barley and rye. It damages the small intestine lining over time.",
        "precautions": [
            "Follow strict gluten-free diet",
            "Read food labels carefully",
            "Avoid cross-contamination",
            "Take nutritional supplements if needed",
            "Regular follow-up with gastroenterologist"
        ],
        "severity": "moderate"
    },
    "Irritable Bowel Syndrome": {
        "symptoms": ["abdominal pain", "bloating", "gas", "diarrhea", "constipation", "mucus in stool", "cramping"],
        "description": "A common disorder that affects the large intestine. It's a chronic condition that needs to be managed long term.",
        "precautions": [
            "Identify and avoid trigger foods",
            "Eat high-fiber foods gradually",
            "Stay hydrated",
            "Exercise regularly",
            "Manage stress effectively"
        ],
        "severity": "mild"
    },
    "Chronic Fatigue Syndrome": {
        "symptoms": ["extreme fatigue", "sleep problems", "difficulty concentrating", "muscle pain", "headaches", "sore throat", "tender lymph nodes"],
        "description": "A complicated disorder characterized by extreme fatigue that can't be explained by any underlying medical condition. The fatigue may worsen with activity.",
        "precautions": [
            "Pace yourself and don't overexert",
            "Maintain regular sleep schedule",
            "Gentle exercise as tolerated",
            "Reduce stress",
            "Consider cognitive behavioral therapy"
        ],
        "severity": "moderate"
    },
    "Lupus": {
        "symptoms": ["fatigue", "joint pain", "skin rashes", "fever", "sensitivity to light", "hair loss", "mouth sores", "swelling"],
        "description": "A systemic autoimmune disease that occurs when your body's immune system attacks your own tissues and organs. It can affect joints, skin, kidneys, and more.",
        "precautions": [
            "Take medications as prescribed",
            "Protect yourself from sun exposure",
            "Get regular check-ups",
            "Manage stress",
            "Stay active with gentle exercise"
        ],
        "severity": "serious"
    },
    "Multiple Sclerosis": {
        "symptoms": ["numbness or weakness", "vision problems", "tingling sensations", "electric shock sensations", "tremor", "fatigue", "dizziness", "slurred speech"],
        "description": "A disease in which the immune system eats away at the protective covering of nerves. It can cause communication problems between the brain and body.",
        "precautions": [
            "Take disease-modifying medications as prescribed",
            "Stay physically active",
            "Manage fatigue with rest",
            "Stay cool in hot weather",
            "Work with a rehabilitation team"
        ],
        "severity": "serious"
    },
    "Parkinson's Disease": {
        "symptoms": ["tremor", "slowed movement", "rigid muscles", "impaired posture", "loss of automatic movements", "speech changes", "writing changes"],
        "description": "A progressive nervous system disorder that affects movement. Symptoms start gradually, sometimes starting with a barely noticeable tremor in just one hand.",
        "precautions": [
            "Take medications on schedule",
            "Exercise regularly",
            "Work with physical therapist",
            "Make home safety modifications",
            "Join support groups"
        ],
        "severity": "serious"
    },
    "Gout": {
        "symptoms": ["intense joint pain", "lingering discomfort", "inflammation", "redness", "limited range of motion", "swelling", "warmth in affected joint"],
        "description": "A complex form of arthritis characterized by sudden, severe attacks of pain, swelling, redness and tenderness in one or more joints, often the big toe.",
        "precautions": [
            "Limit alcohol and sugary drinks",
            "Reduce purine-rich foods",
            "Stay hydrated",
            "Maintain healthy weight",
            "Take prescribed medications"
        ],
        "severity": "moderate"
    },
    "Carpal Tunnel Syndrome": {
        "symptoms": ["numbness in hand", "tingling in fingers", "weakness in hand", "dropping objects", "pain radiating up arm", "wrist pain"],
        "description": "A condition caused by pressure on the median nerve. The carpal tunnel is a narrow passageway surrounded by bones and ligaments on the palm side of your hand.",
        "precautions": [
            "Take frequent breaks from repetitive activities",
            "Wear a wrist splint at night",
            "Do hand exercises",
            "Keep wrists in neutral position",
            "Consider ergonomic equipment"
        ],
        "severity": "mild"
    },
    "Sciatica": {
        "symptoms": ["lower back pain", "pain radiating down leg", "numbness in leg", "tingling in leg", "muscle weakness", "difficulty moving leg"],
        "description": "Pain that radiates along the path of the sciatic nerve, which branches from your lower back through your hips and buttocks and down each leg.",
        "precautions": [
            "Apply hot or cold packs",
            "Stretch regularly",
            "Maintain good posture",
            "Stay active with gentle exercises",
            "Consider physical therapy"
        ],
        "severity": "moderate"
    },
    "Shingles": {
        "symptoms": ["pain", "burning sensation", "numbness", "tingling", "red rash", "fluid-filled blisters", "itching", "fever", "headache"],
        "description": "A viral infection that causes a painful rash. It's caused by the varicella-zoster virus — the same virus that causes chickenpox.",
        "precautions": [
            "Start antiviral medication within 72 hours",
            "Keep rash clean and dry",
            "Apply cool compresses",
            "Take pain medications as needed",
            "Get shingles vaccine for prevention"
        ],
        "severity": "moderate"
    }
}

# Build comprehensive symptoms list
ALL_SYMPTOMS = sorted(list(set(
    symptom 
    for disease_data in DISEASE_DATABASE.values() 
    for symptom in disease_data["symptoms"]
)))

class SymptomsInput(BaseModel):
    symptoms: list[str]

class ChatInput(BaseModel):
    message: str

class PredictionResult(BaseModel):
    disease: str
    confidence: float
    description: str
    precautions: list[str]
    severity: str
    matched_symptoms: list[str]

class ChatResponse(BaseModel):
    response: str
    suggestions: list[str]

def calculate_disease_match(input_symptoms: list[str], disease_symptoms: list[str]) -> tuple[float, list[str]]:
    """Calculate how well input symptoms match a disease"""
    input_set = set(s.lower().strip() for s in input_symptoms)
    disease_set = set(s.lower().strip() for s in disease_symptoms)
    
    matched = input_set.intersection(disease_set)
    
    if not matched:
        return 0.0, []
    
    # Calculate match score based on:
    # 1. Percentage of input symptoms that match
    # 2. Percentage of disease symptoms covered
    input_match_ratio = len(matched) / len(input_set) if input_set else 0
    disease_coverage_ratio = len(matched) / len(disease_set) if disease_set else 0
    
    # Weighted combination
    confidence = (input_match_ratio * 0.6 + disease_coverage_ratio * 0.4) * 100
    
    # Add some variance to make it more realistic
    confidence = min(95, max(15, confidence + random.uniform(-5, 5)))
    
    return round(confidence, 1), list(matched)

@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}

@app.get("/symptoms")
async def get_symptoms() -> dict[str, list[str]]:
    """Get all available symptoms for the dropdown"""
    return {"symptoms": ALL_SYMPTOMS}

@app.post("/predict")
async def predict_disease(input_data: SymptomsInput) -> dict[str, list[PredictionResult]]:
    """Predict diseases based on input symptoms"""
    if not input_data.symptoms:
        return {"predictions": []}
    
    predictions = []
    
    for disease_name, disease_data in DISEASE_DATABASE.items():
        confidence, matched = calculate_disease_match(
            input_data.symptoms, 
            disease_data["symptoms"]
        )
        
        if confidence > 10:  # Only include if there's meaningful match
            predictions.append(PredictionResult(
                disease=disease_name,
                confidence=confidence,
                description=disease_data["description"],
                precautions=disease_data["precautions"],
                severity=disease_data["severity"],
                matched_symptoms=matched
            ))
    
    # Sort by confidence descending
    predictions.sort(key=lambda x: x.confidence, reverse=True)
    
    # Return top 5 predictions
    return {"predictions": predictions[:5]}

# Health chatbot responses
CHATBOT_RESPONSES = {
    "greeting": {
        "patterns": ["hello", "hi", "hey", "good morning", "good afternoon", "good evening", "greetings"],
        "response": "Hello! I'm your AI Health Assistant. I can help you understand symptoms, provide general health information, and answer basic health-related questions. How can I assist you today?",
        "suggestions": ["Tell me about common symptoms", "How does disease prediction work?", "What should I do if I feel sick?"]
    },
    "how_it_works": {
        "patterns": ["how does this work", "how do you predict", "how does prediction work", "explain the system", "how accurate"],
        "response": "I use a symptom-matching algorithm to compare your symptoms against a database of common diseases. The system calculates a confidence score based on how many of your symptoms match each disease profile. While this can be helpful for understanding potential conditions, please remember that this is not a substitute for professional medical diagnosis.",
        "suggestions": ["What symptoms can you recognize?", "How many diseases do you cover?", "Should I see a doctor?"]
    },
    "symptoms_info": {
        "patterns": ["symptoms", "what symptoms", "common symptoms", "tell me about symptoms", "symptom list"],
        "response": "I can recognize over 100 different symptoms across various categories including: respiratory (cough, shortness of breath), digestive (nausea, abdominal pain), neurological (headache, dizziness), musculoskeletal (joint pain, muscle aches), and many more. You can enter your symptoms in the prediction tool to get potential matches.",
        "suggestions": ["Start symptom check", "What diseases do you cover?", "How accurate are predictions?"]
    },
    "diseases_info": {
        "patterns": ["diseases", "what diseases", "conditions", "how many diseases", "disease database"],
        "response": "Our database includes over 50 common diseases and conditions, ranging from mild illnesses like the common cold to more serious conditions. Each disease entry includes detailed descriptions, associated symptoms, and recommended precautions. The system is designed to help you understand potential conditions, not to provide definitive diagnoses.",
        "suggestions": ["Tell me about flu symptoms", "What is COVID-19?", "Common cold vs flu"]
    },
    "emergency": {
        "patterns": ["emergency", "urgent", "severe pain", "can't breathe", "chest pain", "heart attack", "stroke", "911", "ambulance"],
        "response": "If you're experiencing a medical emergency such as severe chest pain, difficulty breathing, signs of stroke, or any life-threatening symptoms, please call emergency services (911) immediately or go to the nearest emergency room. Do not rely on online tools for emergency situations.",
        "suggestions": ["What are stroke symptoms?", "Heart attack warning signs", "When to call 911"]
    },
    "prevention": {
        "patterns": ["prevent", "prevention", "stay healthy", "avoid getting sick", "boost immunity", "healthy lifestyle"],
        "response": "Here are some general tips to stay healthy: 1) Wash hands frequently with soap and water, 2) Get adequate sleep (7-9 hours for adults), 3) Eat a balanced diet rich in fruits and vegetables, 4) Exercise regularly, 5) Stay hydrated, 6) Get recommended vaccinations, 7) Manage stress effectively, and 8) Avoid smoking and limit alcohol consumption.",
        "suggestions": ["How to boost immunity?", "Healthy diet tips", "Exercise recommendations"]
    },
    "doctor_visit": {
        "patterns": ["see a doctor", "visit doctor", "medical attention", "when to see doctor", "need doctor", "consult doctor"],
        "response": "You should consider seeing a doctor if: 1) Symptoms persist for more than a few days, 2) You have a high fever (over 103°F/39.4°C), 3) Symptoms are severe or worsening, 4) You have difficulty breathing, 5) You experience chest pain, 6) You have symptoms of infection that aren't improving, or 7) You're unsure about your condition. When in doubt, it's always better to consult a healthcare professional.",
        "suggestions": ["What is considered a fever?", "Telemedicine options", "Finding a doctor"]
    },
    "fever": {
        "patterns": ["fever", "high temperature", "temperature", "what is fever"],
        "response": "A fever is generally considered to be a body temperature above 100.4°F (38°C). Low-grade fever (100.4-102.2°F) is common with many infections. Moderate fever (102.2-104°F) may require attention. High fever (above 104°F) or fever lasting more than 3 days should be evaluated by a healthcare provider. Stay hydrated, rest, and consider fever-reducing medications like acetaminophen or ibuprofen.",
        "suggestions": ["How to reduce fever?", "When is fever dangerous?", "Fever in children"]
    },
    "medication": {
        "patterns": ["medication", "medicine", "drugs", "what should i take", "over the counter"],
        "response": "I cannot recommend specific medications as this requires professional medical advice. Over-the-counter medications can help with common symptoms: pain relievers for headaches, antihistamines for allergies, decongestants for congestion, and antacids for heartburn. Always read labels, follow dosage instructions, and consult a pharmacist or doctor if you're unsure or taking other medications.",
        "suggestions": ["Common OTC medications", "Drug interactions", "Natural remedies"]
    },
    "thanks": {
        "patterns": ["thank you", "thanks", "appreciate", "helpful", "great help"],
        "response": "You're welcome! I'm glad I could help. Remember, while I can provide general health information, please consult with healthcare professionals for personalized medical advice. Is there anything else you'd like to know?",
        "suggestions": ["Start symptom check", "Learn about prevention", "Goodbye"]
    },
    "goodbye": {
        "patterns": ["bye", "goodbye", "see you", "exit", "quit", "close"],
        "response": "Goodbye! Take care of your health, and don't hesitate to return if you have more questions. Remember to consult healthcare professionals for any medical concerns. Stay healthy!",
        "suggestions": ["Start new conversation", "Check symptoms", "Learn about diseases"]
    },
    "default": {
        "patterns": [],
        "response": "I'm here to help with general health questions and symptom information. I can help you understand symptoms, learn about common diseases, or provide general health tips. What would you like to know?",
        "suggestions": ["Check my symptoms", "Tell me about diseases", "Health prevention tips", "When to see a doctor"]
    }
}

def get_chatbot_response(message: str) -> ChatResponse:
    """Generate a response from the health chatbot"""
    message_lower = message.lower().strip()
    
    # Check for specific disease queries
    for disease_name, disease_data in DISEASE_DATABASE.items():
        if disease_name.lower() in message_lower:
            response = f"**{disease_name}**\n\n{disease_data['description']}\n\n**Common Symptoms:** {', '.join(disease_data['symptoms'][:5])}{'...' if len(disease_data['symptoms']) > 5 else ''}\n\n**Severity:** {disease_data['severity'].capitalize()}"
            return ChatResponse(
                response=response,
                suggestions=[f"Precautions for {disease_name}", "Check my symptoms", "Learn about other diseases"]
            )
    
    # Check for precaution queries
    for disease_name, disease_data in DISEASE_DATABASE.items():
        if f"precaution" in message_lower and disease_name.lower() in message_lower:
            precautions = "\n".join(f"• {p}" for p in disease_data['precautions'])
            response = f"**Precautions for {disease_name}:**\n\n{precautions}"
            return ChatResponse(
                response=response,
                suggestions=["Check my symptoms", "Learn about other diseases", "When to see a doctor"]
            )
    
    # Check patterns for general responses
    for category, data in CHATBOT_RESPONSES.items():
        if category == "default":
            continue
        for pattern in data["patterns"]:
            if pattern in message_lower:
                return ChatResponse(
                    response=data["response"],
                    suggestions=data["suggestions"]
                )
    
    # Return default response
    return ChatResponse(
        response=CHATBOT_RESPONSES["default"]["response"],
        suggestions=CHATBOT_RESPONSES["default"]["suggestions"]
    )

@app.post("/chat")
async def chat(input_data: ChatInput) -> ChatResponse:
    """Handle chatbot conversation"""
    return get_chatbot_response(input_data.message)

@app.get("/diseases")
async def get_diseases() -> dict[str, list[str]]:
    """Get list of all diseases in the database"""
    return {"diseases": list(DISEASE_DATABASE.keys())}

@app.get("/disease/{disease_name}")
async def get_disease_details(disease_name: str) -> dict:
    """Get details about a specific disease"""
    # Find the disease (case-insensitive)
    for name, data in DISEASE_DATABASE.items():
        if name.lower() == disease_name.lower():
            return {
                "name": name,
                **data
            }
    
    return {"error": "Disease not found"}
