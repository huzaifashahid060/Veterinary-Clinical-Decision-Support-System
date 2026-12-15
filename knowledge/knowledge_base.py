"""
Knowledge Base for Veterinary Clinical Decision Support System
Structured knowledge using simple but clear representation suitable for KRR.
Expanded version with more categories, symptoms and conditions.
"""

# Pet Categories
CATEGORIES = {
    "Dog": {
        "description": "Canine patients (all breeds)",
        "common_species": ["Dog"]
    },
    "Cat": {
        "description": "Feline patients (all breeds)",
        "common_species": ["Cat"]
    },
    "Bird": {
        "description": "Avian patients (Parrots, Budgies, Cockatiels, etc.)",
        "common_species": ["Parrot", "Budgie", "Cockatiel", "Cockatoo", "Lovebird", "Other Bird"]
    },
    "Rabbit": {
        "description": "Rabbits (pet rabbits)",
        "common_species": ["Rabbit"]
    },
    "Guinea Pig": {
        "description": "Guinea pigs / Cavies",
        "common_species": ["Guinea Pig"]
    },
    "Hamster": {
        "description": "Hamsters and similar small rodents",
        "common_species": ["Hamster", "Gerbil", "Mouse"]
    }
}

# Symptoms organized by category
# Each symptom has an ID, display name, description, and severity weight (1-5)
SYMPTOMS = {
    "Dog": [
        {"id": "fever", "name": "Hot body / Fever", "description": "Body feels hot to touch or rectal temperature elevated", "weight": 3},
        {"id": "not_eating", "name": "Not eating / Loss of appetite", "description": "Refusing food or significantly reduced appetite", "weight": 3},
        {"id": "lethargy", "name": "Lethargy / Low energy", "description": "Unusually tired, less active than normal", "weight": 3},
        {"id": "vomiting", "name": "Vomiting", "description": "Throwing up food or fluid", "weight": 3},
        {"id": "diarrhea", "name": "Diarrhea", "description": "Loose or watery stools", "weight": 2},
        {"id": "coughing", "name": "Coughing", "description": "Persistent or frequent coughing", "weight": 2},
        {"id": "difficulty_breathing", "name": "Difficulty breathing", "description": "Labored breathing, open-mouth breathing, or rapid breathing", "weight": 5},
        {"id": "limping", "name": "Limping / Lameness", "description": "Favoring one or more legs", "weight": 2},
        {"id": "excessive_thirst", "name": "Excessive thirst / Drinking a lot", "description": "Drinking much more water than usual", "weight": 2},
        {"id": "seizure", "name": "Seizure / Fitting", "description": "Uncontrolled shaking, collapse, or loss of consciousness", "weight": 5},
        {"id": "itchy_skin", "name": "Itchy skin / Scratching a lot", "description": "Excessive scratching, licking or chewing skin", "weight": 2},
        {"id": "ear_problems", "name": "Ear shaking / Head tilting / Ear discharge", "description": "Shaking head, scratching ears, bad smell from ears", "weight": 2},
        {"id": "bloating", "name": "Bloated / Distended abdomen", "description": "Stomach looks swollen, may be restless or trying to vomit", "weight": 5},
        {"id": "collapse", "name": "Collapse / Weakness", "description": "Sudden inability to stand or extreme weakness", "weight": 5},
        {"id": "blood_in_urine", "name": "Blood in urine / Difficulty urinating", "description": "Pink/red urine or straining to pee", "weight": 4},
    ],
    "Cat": [
        {"id": "fever", "name": "Hot body / Fever", "description": "Body feels hot or temperature elevated", "weight": 3},
        {"id": "not_eating", "name": "Not eating / Loss of appetite", "description": "Refusing food (cats can develop hepatic lipidosis quickly)", "weight": 4},
        {"id": "lethargy", "name": "Lethargy / Hiding", "description": "Very quiet, hiding, less interactive", "weight": 3},
        {"id": "vomiting", "name": "Vomiting", "description": "Throwing up (occasional hairballs vs frequent)", "weight": 3},
        {"id": "diarrhea", "name": "Diarrhea", "description": "Loose stools", "weight": 2},
        {"id": "difficulty_breathing", "name": "Difficulty breathing / Open mouth breathing", "description": "Labored or open-mouth breathing (serious in cats)", "weight": 5},
        {"id": "urinary_straining", "name": "Straining to urinate / Frequent trips to litter", "description": "May indicate urinary blockage (especially male cats)", "weight": 5},
        {"id": "excessive_thirst", "name": "Excessive thirst", "description": "Drinking a lot of water", "weight": 2},
        {"id": "weight_loss", "name": "Weight loss", "description": "Noticeable loss of body condition", "weight": 3},
        {"id": "sneezing", "name": "Sneezing / Nasal discharge", "description": "Upper respiratory signs", "weight": 2},
        {"id": "itchy_skin", "name": "Itchy skin / Over-grooming", "description": "Excessive licking, scratching or bald patches", "weight": 2},
        {"id": "bad_breath", "name": "Bad breath / Drooling", "description": "Foul smell from mouth or excessive saliva", "weight": 2},
        {"id": "limping", "name": "Limping / Reluctance to jump", "description": "Difficulty jumping or favoring a leg", "weight": 2},
        {"id": "collapse", "name": "Collapse / Extreme weakness", "description": "Unable to stand or very weak", "weight": 5},
        {"id": "eye_problems", "name": "Eye discharge / Squinting / Cloudy eye", "description": "Watery, red or cloudy eyes", "weight": 2},
    ],
    "Bird": [
        {"id": "not_feeding", "name": "Not feeding / Not eating", "description": "Refusing food, sitting near food but not eating", "weight": 4},
        {"id": "fluffed_up", "name": "Fluffed up / Sitting fluffed", "description": "Feathers puffed out, looking 'sick'", "weight": 4},
        {"id": "lethargy", "name": "Lethargy / Low energy", "description": "Less active, sleepy, not playing or vocalizing", "weight": 3},
        {"id": "egg_binding", "name": "Egg binding / Straining to lay egg", "description": "Female bird straining, tail bobbing, sitting on bottom of cage, possible visible egg", "weight": 5},
        {"id": "difficulty_breathing", "name": "Difficulty breathing / Tail bobbing", "description": "Open-mouth breathing, tail bobbing with each breath, respiratory noise", "weight": 5},
        {"id": "diarrhea_or_watery_droppings", "name": "Watery / Abnormal droppings", "description": "Very watery, discolored, or reduced droppings", "weight": 3},
        {"id": "regurgitation", "name": "Regurgitation", "description": "Bringing up food (can be normal courtship or sign of crop issues)", "weight": 2},
        {"id": "balance_issues", "name": "Balance problems / Falling", "description": "Unable to perch properly, falling, weakness", "weight": 4},
        {"id": "discharge_eyes_nose", "name": "Discharge from eyes or nostrils", "description": "Wetness or crusting around eyes/nose", "weight": 3},
        {"id": "feather_plucking", "name": "Feather plucking / Self-mutilation", "description": "Pulling out own feathers", "weight": 2},
        {"id": "swollen_crop", "name": "Swollen or full crop", "description": "Crop feels full, hard or doughy for a long time", "weight": 3},
        {"id": "bleeding", "name": "Bleeding / Blood on feathers", "description": "Any visible bleeding (birds can lose blood quickly)", "weight": 5},
        {"id": "seizure_or_tremors", "name": "Seizures / Tremors / Twitching", "description": "Uncontrolled movements or shaking", "weight": 5},
        {"id": "closed_eyes", "name": "Sitting with eyes closed for long periods", "description": "Often a sign of significant illness in birds", "weight": 4},
    ],
    "Rabbit": [
        {"id": "not_eating", "name": "Not eating / Reduced appetite", "description": "Refusing pellets, hay or treats (very serious in rabbits)", "weight": 5},
        {"id": "no_droppings", "name": "No droppings / Reduced fecal pellets", "description": "Fewer or no droppings in the litter / cage", "weight": 5},
        {"id": "lethargy", "name": "Lethargy / Hunched posture", "description": "Sitting hunched, less active, hiding", "weight": 4},
        {"id": "teeth_grinding", "name": "Teeth grinding / Loud tooth grinding", "description": "Can indicate pain", "weight": 4},
        {"id": "diarrhea", "name": "Diarrhea / Soft stools", "description": "Unformed or very soft droppings", "weight": 3},
        {"id": "difficulty_breathing", "name": "Difficulty breathing / Open mouth breathing", "description": "Labored breathing (rabbits are nose breathers)", "weight": 5},
        {"id": "head_tilt", "name": "Head tilt / Loss of balance", "description": "Head tilted to one side, circling or rolling", "weight": 4},
        {"id": "runny_eyes_nose", "name": "Runny eyes or nose", "description": "Discharge from eyes or nostrils", "weight": 2},
        {"id": "limping", "name": "Limping / Reluctance to move", "description": "Favoring a leg or not wanting to hop", "weight": 3},
        {"id": "bloating", "name": "Bloated abdomen", "description": "Stomach feels tight or swollen", "weight": 5},
        {"id": "urine_sludge", "name": "Thick urine / Sludgy urine / Blood in urine", "description": "White thick urine or red-tinged urine", "weight": 3},
        {"id": "overgrown_teeth", "name": "Difficulty eating / Drooling / Overgrown teeth signs", "description": "May drop food, have wet chin, or prefer soft food only", "weight": 3},
    ],
    "Guinea Pig": [
        {"id": "not_eating", "name": "Not eating / Reduced appetite", "description": "Refusing food (guinea pigs can go downhill quickly)", "weight": 5},
        {"id": "lethargy", "name": "Lethargy / Hiding / Less active", "description": "Quieter than normal, less vocal, hiding", "weight": 3},
        {"id": "difficulty_breathing", "name": "Difficulty breathing / Wheezing", "description": "Labored breathing, clicking or wheezing sounds", "weight": 5},
        {"id": "diarrhea", "name": "Diarrhea / Soft stools", "description": "Loose or watery droppings", "weight": 3},
        {"id": "sneezing", "name": "Sneezing / Runny nose or eyes", "description": "Upper respiratory signs", "weight": 3},
        {"id": "limping", "name": "Limping / Reluctance to move", "description": "Favoring a leg or not wanting to walk", "weight": 2},
        {"id": "hair_loss", "name": "Hair loss / Bald patches / Itching", "description": "Losing fur, scratching a lot", "weight": 2},
        {"id": "swollen_belly", "name": "Swollen or hard belly", "description": "Abdomen looks or feels distended", "weight": 4},
        {"id": "drooling", "name": "Drooling / Wet chin / Difficulty chewing", "description": "Possible dental problems", "weight": 3},
        {"id": "blood_in_urine", "name": "Blood in urine / Straining to urinate", "description": "Pink/red urine or signs of pain when peeing", "weight": 4},
        {"id": "head_tilt", "name": "Head tilt / Balance problems", "description": "Head tilted or circling", "weight": 4},
        {"id": "weight_loss", "name": "Weight loss / Looking thin", "description": "Visible loss of body condition", "weight": 3},
    ],
    "Hamster": [
        {"id": "not_eating", "name": "Not eating / Reduced appetite", "description": "Leaving food uneaten or not filling cheek pouches", "weight": 4},
        {"id": "lethargy", "name": "Lethargy / Very quiet / Sleeping more", "description": "Less active than normal", "weight": 3},
        {"id": "diarrhea", "name": "Wet tail / Diarrhea", "description": "Wet, stained rear end or very soft stools (serious in hamsters)", "weight": 5},
        {"id": "difficulty_breathing", "name": "Difficulty breathing / Clicking sounds", "description": "Labored or noisy breathing", "weight": 5},
        {"id": "sneezing", "name": "Sneezing / Runny nose or eyes", "description": "Discharge from nose or eyes", "weight": 3},
        {"id": "wet_tail_area", "name": "Wet or dirty bottom", "description": "Fur around rear is wet or soiled", "weight": 4},
        {"id": "lumps", "name": "Lumps / Swellings on body", "description": "Any unusual lumps under the skin", "weight": 3},
        {"id": "overgrown_teeth", "name": "Difficulty eating / Overgrown teeth signs", "description": "Dropping food, weight loss, or visible long teeth", "weight": 3},
        {"id": "hair_loss", "name": "Hair loss / Bald patches", "description": "Losing fur in patches", "weight": 2},
        {"id": "bleeding", "name": "Bleeding / Injury", "description": "Any visible bleeding or open wound", "weight": 4},
        {"id": "seizure", "name": "Seizure / Twitching / Collapse", "description": "Uncontrolled movements or sudden collapse", "weight": 5},
        {"id": "swollen_cheek", "name": "Swollen cheek pouch / One side of face swollen", "description": "Possible impacted cheek pouch or abscess", "weight": 3},
    ]
}

# Conditions / Possible diagnoses
CONDITIONS = {
    # ==================== DOG ====================
    "canine_fever_infection": {
        "name": "Possible Infection / Fever",
        "categories": ["Dog"],
        "key_symptoms": ["fever", "lethargy", "not_eating"],
        "urgency": "Urgent",
        "description": "Elevated body temperature often indicates infection, inflammation, or other systemic illness.",
        "advice": "Check rectal temperature if possible. Offer water. Contact your veterinarian the same day, especially if temperature > 39.5°C or other symptoms are present.",
        "red_flags": ["Difficulty breathing", "Collapse", "Seizure", "Temperature > 41°C"]
    },
    "canine_gastroenteritis": {
        "name": "Gastroenteritis (Stomach/Intestinal Upset)",
        "categories": ["Dog"],
        "key_symptoms": ["vomiting", "diarrhea", "not_eating", "lethargy"],
        "urgency": "Monitor to Urgent",
        "description": "Common inflammation of the digestive tract. Can be dietary indiscretion, infection, or parasites.",
        "advice": "Withhold food for 12 hours (keep water available). Offer small amounts of bland food later if improving. See vet if vomiting persists > 24h, blood is present, or dog becomes very weak.",
        "red_flags": ["Blood in vomit or stool", "Severe lethargy", "Repeated unproductive vomiting"]
    },
    "canine_respiratory_distress": {
        "name": "Respiratory Distress",
        "categories": ["Dog"],
        "key_symptoms": ["difficulty_breathing", "coughing"],
        "urgency": "Emergency",
        "description": "Difficulty breathing is always serious in dogs.",
        "advice": "Keep the dog calm and cool. Do not force exercise. Seek emergency veterinary care immediately.",
        "red_flags": ["Blue/pale gums", "Collapse", "Open-mouth breathing at rest"]
    },
    "canine_bloat": {
        "name": "Gastric Dilatation-Volvulus (Bloat) – Life Threatening",
        "categories": ["Dog"],
        "key_symptoms": ["bloating", "collapse", "vomiting"],
        "urgency": "Emergency",
        "description": "A life-threatening emergency where the stomach fills with gas and can twist. More common in deep-chested breeds.",
        "advice": "This is a true emergency. Go to the nearest veterinary hospital immediately. Do not wait. Time is critical.",
        "red_flags": ["Unsuccessful attempts to vomit", "Restlessness", "Pale gums", "Rapid decline"]
    },
    "canine_seizure": {
        "name": "Seizure Activity",
        "categories": ["Dog"],
        "key_symptoms": ["seizure"],
        "urgency": "Emergency",
        "description": "Seizures can have many causes (epilepsy, toxins, metabolic disease, brain issues).",
        "advice": "Keep the dog safe from injury, do not put anything in the mouth. Note the duration. Seek veterinary care the same day, or emergency care if seizures are prolonged or repeated.",
        "red_flags": ["Seizure lasting > 5 minutes", "Multiple seizures", "Difficulty breathing after seizure"]
    },
    "canine_skin_allergy": {
        "name": "Skin Allergy / Itchy Skin",
        "categories": ["Dog"],
        "key_symptoms": ["itchy_skin"],
        "urgency": "Monitor",
        "description": "Common causes include fleas, food allergy, environmental allergy or infection.",
        "advice": "Check for fleas. Avoid bathing with harsh products. See a vet if itching is severe, skin is broken, or not improving.",
        "red_flags": ["Open sores", "Severe hair loss", "Signs of infection"]
    },
    "canine_ear_infection": {
        "name": "Ear Infection / Otitis",
        "categories": ["Dog"],
        "key_symptoms": ["ear_problems"],
        "urgency": "Monitor to Urgent",
        "description": "Very common in dogs, especially those with floppy ears or allergies.",
        "advice": "Do not put anything in the ear unless advised by a vet. Book a veterinary appointment soon.",
        "red_flags": ["Severe pain", "Head tilt", "Loss of balance", "Facial paralysis"]
    },
    "canine_urinary": {
        "name": "Urinary Tract Problem",
        "categories": ["Dog"],
        "key_symptoms": ["blood_in_urine"],
        "urgency": "Urgent",
        "description": "Could be infection, crystals, stones or other urinary disease.",
        "advice": "See a veterinarian promptly. Provide a urine sample if possible.",
        "red_flags": ["Complete inability to urinate", "Severe pain", "Vomiting + urinary signs"]
    },

    # ==================== CAT ====================
    "feline_anorexia": {
        "name": "Anorexia (Not Eating) – High Risk in Cats",
        "categories": ["Cat"],
        "key_symptoms": ["not_eating", "lethargy"],
        "urgency": "Urgent",
        "description": "Cats that stop eating are at risk of hepatic lipidosis (fatty liver) within a few days.",
        "advice": "Do not wait. A cat that has not eaten properly for 24–48 hours should be seen by a veterinarian. Try offering strong-smelling wet food while arranging the visit.",
        "red_flags": ["More than 48 hours without food", "Jaundice (yellow gums/eyes)", "Severe lethargy"]
    },
    "feline_urinary_blockage": {
        "name": "Possible Urinary Blockage",
        "categories": ["Cat"],
        "key_symptoms": ["urinary_straining"],
        "urgency": "Emergency",
        "description": "Especially dangerous in male cats. A blocked cat cannot urinate and can become critically ill within hours.",
        "advice": "This is a true emergency. Go to a veterinary clinic or emergency hospital immediately. Do not wait.",
        "red_flags": ["Crying in litter box", "No urine produced", "Lethargy + straining", "Vomiting"]
    },
    "feline_upper_respiratory": {
        "name": "Upper Respiratory Infection (Cat Flu)",
        "categories": ["Cat"],
        "key_symptoms": ["sneezing", "not_eating", "lethargy"],
        "urgency": "Monitor to Urgent",
        "description": "Common viral or bacterial infection of the nose and throat.",
        "advice": "Keep the cat warm, offer strong-smelling wet food, clean discharge gently. See vet if not eating for >24h, breathing becomes difficult, or eyes are severely affected.",
        "red_flags": ["Open-mouth breathing", "Complete anorexia", "High fever"]
    },
    "feline_respiratory_distress": {
        "name": "Respiratory Distress in Cat",
        "categories": ["Cat"],
        "key_symptoms": ["difficulty_breathing"],
        "urgency": "Emergency",
        "description": "Open-mouth breathing in cats is almost always an emergency.",
        "advice": "Keep the cat calm and cool. Go to a veterinarian or emergency clinic immediately.",
        "red_flags": ["Blue/pale gums", "Collapse", "Extreme lethargy"]
    },
    "feline_dental": {
        "name": "Dental Disease / Oral Pain",
        "categories": ["Cat"],
        "key_symptoms": ["bad_breath", "not_eating"],
        "urgency": "Monitor to Urgent",
        "description": "Dental disease is extremely common in cats and can cause significant pain and reduced appetite.",
        "advice": "Book a veterinary dental check. Soft food may help temporarily.",
        "red_flags": ["Complete refusal to eat", "Facial swelling", "Bleeding from mouth"]
    },
    "feline_skin": {
        "name": "Skin Problem / Over-grooming",
        "categories": ["Cat"],
        "key_symptoms": ["itchy_skin"],
        "urgency": "Monitor",
        "description": "Can be due to fleas, allergy, stress or other skin disease.",
        "advice": "Check for fleas. See a vet if bald patches appear or the skin is damaged.",
        "red_flags": ["Open wounds", "Severe self-trauma"]
    },
    "feline_collapse": {
        "name": "Collapse / Extreme Weakness",
        "categories": ["Cat"],
        "key_symptoms": ["collapse"],
        "urgency": "Emergency",
        "description": "Sudden collapse or extreme weakness needs urgent assessment.",
        "advice": "Keep the cat warm and quiet. Go to a veterinarian or emergency clinic immediately.",
        "red_flags": ["Pale gums", "Difficulty breathing", "Unresponsiveness"]
    },

    # ==================== BIRD ====================
    "avian_egg_binding": {
        "name": "Egg Binding (Dystocia)",
        "categories": ["Bird"],
        "key_symptoms": ["egg_binding"],
        "urgency": "Emergency",
        "description": "A serious and potentially life-threatening condition where a female bird cannot pass an egg. Common in parrots, budgies, cockatiels and other pet birds.",
        "advice": "This is an emergency. Keep the bird warm (but not overheated), quiet, and in a dark or low-stress environment. Do not try to remove the egg yourself. Take the bird to an avian veterinarian or emergency clinic as soon as possible. Delay can lead to exhaustion, infection, or death.",
        "red_flags": ["Straining for hours", "Sitting on the floor of the cage", "Tail bobbing", "Weakness", "Visible egg but no progress"]
    },
    "avian_illness_general": {
        "name": "General Illness / Sick Bird",
        "categories": ["Bird"],
        "key_symptoms": ["not_feeding", "fluffed_up", "lethargy"],
        "urgency": "Urgent",
        "description": "Birds hide illness until they are quite sick. Fluffed-up appearance + not eating is a classic warning sign.",
        "advice": "Keep the bird warm (around 25–30°C if possible), quiet, and offer favorite foods. Contact an avian veterinarian the same day. Do not wait to 'see if it improves'.",
        "red_flags": ["Difficulty breathing", "Falling from perch", "Complete anorexia for >12–24 hours"]
    },
    "avian_respiratory": {
        "name": "Respiratory Problem in Bird",
        "categories": ["Bird"],
        "key_symptoms": ["difficulty_breathing"],
        "urgency": "Emergency",
        "description": "Respiratory disease in birds can progress very quickly.",
        "advice": "Seek avian veterinary care urgently. Keep the bird warm and minimize stress during transport.",
        "red_flags": ["Open-mouth breathing", "Tail bobbing", "Audible clicking or wheezing"]
    },
    "avian_crop_or_digestive": {
        "name": "Possible Crop Stasis or Digestive Issue",
        "categories": ["Bird"],
        "key_symptoms": ["not_feeding", "regurgitation", "diarrhea_or_watery_droppings", "swollen_crop"],
        "urgency": "Urgent",
        "description": "Problems with the crop or digestive tract are common reasons birds stop eating.",
        "advice": "Do not force-feed unless instructed by a veterinarian. Keep warm and seek avian vet advice promptly.",
        "red_flags": ["Crop that feels full and doughy for many hours", "Severe lethargy"]
    },
    "avian_bleeding": {
        "name": "Bleeding in Bird",
        "categories": ["Bird"],
        "key_symptoms": ["bleeding"],
        "urgency": "Emergency",
        "description": "Birds have small blood volume and can go into shock quickly from blood loss.",
        "advice": "Apply gentle pressure with clean cloth if possible. Keep warm and quiet. Go to an avian vet or emergency clinic immediately.",
        "red_flags": ["Heavy bleeding", "Weakness", "Pale beak/cere"]
    },
    "avian_neurological": {
        "name": "Neurological Signs in Bird",
        "categories": ["Bird"],
        "key_symptoms": ["seizure_or_tremors", "balance_issues"],
        "urgency": "Emergency",
        "description": "Seizures, tremors or severe balance problems need urgent investigation.",
        "advice": "Keep the bird safe from injury (soft bedding, low perches or padded floor). Seek avian veterinary care urgently.",
        "red_flags": ["Continuous seizure", "Inability to stand", "Difficulty breathing"]
    },

    # ==================== RABBIT ====================
    "rabbit_gi_stasis": {
        "name": "Gastrointestinal Stasis (GI Stasis)",
        "categories": ["Rabbit"],
        "key_symptoms": ["not_eating", "no_droppings", "lethargy", "bloating"],
        "urgency": "Emergency",
        "description": "One of the most dangerous conditions in rabbits. The gut slows or stops. Can become life-threatening within hours.",
        "advice": "This is an emergency. Take the rabbit to a rabbit-savvy veterinarian immediately. Do not wait. Keep the rabbit warm during transport.",
        "red_flags": ["No droppings for many hours", "Complete anorexia", "Hunched painful posture", "Teeth grinding"]
    },
    "rabbit_dental": {
        "name": "Dental Disease / Overgrown Teeth",
        "categories": ["Rabbit"],
        "key_symptoms": ["overgrown_teeth", "not_eating", "drooling"],
        "urgency": "Urgent",
        "description": "Rabbits' teeth grow continuously. Dental problems are extremely common and cause pain and reduced eating.",
        "advice": "See a rabbit-experienced veterinarian. Soft foods may help temporarily but proper dental treatment is needed.",
        "red_flags": ["Complete stop in eating", "Significant weight loss", "Abscesses"]
    },
    "rabbit_respiratory": {
        "name": "Respiratory Infection / Difficulty Breathing",
        "categories": ["Rabbit"],
        "key_symptoms": ["difficulty_breathing", "runny_eyes_nose"],
        "urgency": "Urgent to Emergency",
        "description": "Rabbits are obligate nose breathers. Respiratory problems can become critical quickly.",
        "advice": "Seek veterinary care promptly, especially if breathing looks labored. Keep the rabbit calm and in good ventilation.",
        "red_flags": ["Open-mouth breathing", "Blue-tinged gums/lips", "Severe lethargy"]
    },
    "rabbit_head_tilt": {
        "name": "Head Tilt (Torticollis) / Balance Problems",
        "categories": ["Rabbit"],
        "key_symptoms": ["head_tilt"],
        "urgency": "Urgent",
        "description": "Often caused by ear infection or E. cuniculi (a parasite). Needs proper diagnosis and treatment.",
        "advice": "See a rabbit-savvy vet soon. Keep the environment safe so the rabbit cannot injure itself.",
        "red_flags": ["Rapid worsening", "Inability to eat", "Rolling"]
    },
    "rabbit_urinary": {
        "name": "Urinary Problem / Sludge / Stones",
        "categories": ["Rabbit"],
        "key_symptoms": ["urine_sludge"],
        "urgency": "Urgent",
        "description": "Rabbits can develop urinary sludge or stones that cause pain and difficulty urinating.",
        "advice": "Veterinary assessment is recommended. Encourage drinking and provide plenty of hay.",
        "red_flags": ["Straining with no urine", "Blood in urine + lethargy", "Painful posture"]
    },

    # ==================== GUINEA PIG ====================
    "gp_not_eating": {
        "name": "Anorexia / Not Eating in Guinea Pig",
        "categories": ["Guinea Pig"],
        "key_symptoms": ["not_eating", "lethargy", "weight_loss"],
        "urgency": "Urgent to Emergency",
        "description": "Guinea pigs can decline very rapidly when they stop eating. Dental disease is a common underlying cause.",
        "advice": "Seek a guinea pig-experienced veterinarian the same day. Offer favorite foods and critical care formula if available while arranging the visit.",
        "red_flags": ["Complete anorexia > 12–24 hours", "Hunched posture", "No droppings"]
    },
    "gp_respiratory": {
        "name": "Respiratory Infection in Guinea Pig",
        "categories": ["Guinea Pig"],
        "key_symptoms": ["difficulty_breathing", "sneezing"],
        "urgency": "Urgent to Emergency",
        "description": "Respiratory disease is common and can become serious quickly in guinea pigs.",
        "advice": "See a veterinarian promptly. Keep the environment clean and well ventilated but not drafty.",
        "red_flags": ["Open-mouth breathing", "Severe lethargy", "Blue-tinged gums"]
    },
    "gp_dental": {
        "name": "Dental Problems in Guinea Pig",
        "categories": ["Guinea Pig"],
        "key_symptoms": ["drooling", "not_eating"],
        "urgency": "Urgent",
        "description": "Like rabbits, guinea pigs have continuously growing teeth and dental disease is very common.",
        "advice": "Veterinary dental examination is needed. Soft foods can help short-term.",
        "red_flags": ["Complete refusal to eat", "Significant weight loss"]
    },
    "gp_scurvy": {
        "name": "Possible Vitamin C Deficiency (Scurvy)",
        "categories": ["Guinea Pig"],
        "key_symptoms": ["lethargy", "limping", "not_eating", "hair_loss"],
        "urgency": "Urgent",
        "description": "Guinea pigs cannot make their own vitamin C. Deficiency causes weakness, joint pain, poor coat and reduced appetite.",
        "advice": "See a vet and ensure the diet includes vitamin C (pellets + fresh vegetables). Do not rely only on water drops long-term.",
        "red_flags": ["Severe weakness", "Bleeding", "Complete anorexia"]
    },
    "gp_urinary": {
        "name": "Urinary Problem in Guinea Pig",
        "categories": ["Guinea Pig"],
        "key_symptoms": ["blood_in_urine"],
        "urgency": "Urgent",
        "description": "Urinary stones and sludge are relatively common in guinea pigs.",
        "advice": "Veterinary assessment is recommended soon.",
        "red_flags": ["Straining with no urine produced", "Severe pain", "Lethargy"]
    },

    # ==================== HAMSTER ====================
    "hamster_wet_tail": {
        "name": "Wet Tail (Proliferative Ileitis) / Severe Diarrhea",
        "categories": ["Hamster"],
        "key_symptoms": ["diarrhea", "wet_tail_area", "lethargy", "not_eating"],
        "urgency": "Emergency",
        "description": "Wet tail is a serious and often rapidly fatal condition in hamsters, especially young ones. It causes severe diarrhea and dehydration.",
        "advice": "This is an emergency. Take the hamster to a veterinarian experienced with small rodents immediately. Keep warm during transport.",
        "red_flags": ["Very wet and soiled rear", "Extreme lethargy", "Sunken eyes", "Collapse"]
    },
    "hamster_respiratory": {
        "name": "Respiratory Infection in Hamster",
        "categories": ["Hamster"],
        "key_symptoms": ["difficulty_breathing", "sneezing"],
        "urgency": "Urgent",
        "description": "Respiratory infections can progress quickly in small rodents.",
        "advice": "See a small-mammal veterinarian promptly. Keep the cage clean and avoid drafts or strong smells.",
        "red_flags": ["Open-mouth breathing", "Severe lethargy", "Blue-tinged extremities"]
    },
    "hamster_impacted_pouch": {
        "name": "Impacted Cheek Pouch / Abscess",
        "categories": ["Hamster"],
        "key_symptoms": ["swollen_cheek", "not_eating"],
        "urgency": "Urgent",
        "description": "Food can get stuck in the cheek pouch or an abscess can form, causing swelling and pain.",
        "advice": "Do not try to empty the pouch yourself aggressively. See a veterinarian experienced with hamsters.",
        "red_flags": ["Very large swelling", "Discharge", "Severe lethargy"]
    },
    "hamster_general_illness": {
        "name": "General Illness / Not Eating in Hamster",
        "categories": ["Hamster"],
        "key_symptoms": ["not_eating", "lethargy"],
        "urgency": "Urgent",
        "description": "Hamsters hide illness well. Reduced appetite and lethargy are important warning signs.",
        "advice": "Seek veterinary care the same day if possible. Keep the hamster warm and quiet.",
        "red_flags": ["Complete anorexia", "Hunched posture", "Difficulty breathing"]
    },
    "hamster_trauma_bleeding": {
        "name": "Injury / Bleeding",
        "categories": ["Hamster"],
        "key_symptoms": ["bleeding"],
        "urgency": "Urgent to Emergency",
        "description": "Even small amounts of blood loss can be serious in a tiny animal.",
        "advice": "Apply gentle pressure if safe to do so. Keep warm. Seek veterinary help promptly.",
        "red_flags": ["Heavy bleeding", "Collapse", "Pale appearance"]
    }
}

# Urgency order for sorting
URGENCY_ORDER = {
    "Emergency": 0,
    "Urgent to Emergency": 1,
    "Urgent": 2,
    "Monitor to Urgent": 3,
    "Monitor": 4,
    "Home Care": 5
}
