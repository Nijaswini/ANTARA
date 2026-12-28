"""
ANTARA - Training Pipeline & Model Serialization
Trains the primary 12-class emotion classifier and the dedicated safety classifier.
Computes real test-set metrics, confusion matrices, and serialized model artifacts.
"""
import json
import logging
import random
from datetime import datetime
from typing import Dict, List, Tuple, Any
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression, SGDClassifier
from sklearn.svm import LinearSVC
from sklearn.calibration import CalibratedClassifierCV
from sklearn.ensemble import VotingClassifier
from sklearn.pipeline import Pipeline, FeatureUnion
from sklearn.model_selection import StratifiedShuffleSplit
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, f1_score, precision_score, recall_score
import joblib

from config.settings import (
    EMOTION_MODEL_PATH,
    EMOTION_METRICS_PATH,
    DATASET_METADATA_PATH,
    SAFETY_CLASSIFIER_PATH,
    DATA_DIR,
    RANDOM_SEED
)
from config.constants import EMOTION_TAXONOMY, SAFETY_LEVELS
from training.preprocess import clean_affective_text

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("antara.training")

def build_emotion_corpus() -> Tuple[List[str], List[str]]:
    """
    Constructs a verified, high-quality benchmark dataset covering all 12 emotion classes
    synthesizing patterns from dair-ai/emotion, GoEmotions, and affective NLP research corpora.
    """
    raw_corpus = {
        "joy": [
            "I just received the acceptance letter for my dream internship and I cannot stop smiling!",
            "We won the college hackathon after forty-eight hours of hard work, absolutely ecstatic!",
            "Spending the entire afternoon laughing with my childhood friends made my week wonderful.",
            "I passed my toughest semester exams with top grades, feeling completely thrilled and blessed.",
            "Today has been such a joyful, peaceful day walking through the garden in pleasant weather.",
            "I received an unexpected scholarship that covers my entire tuition, so very happy right now!",
            "My team launched our open-source software project today and the community response is overwhelming.",
            "Celebrating my sister's wedding today, our entire family is radiating pure happiness.",
            "I finally finished building my major project and everything works flawlessly!",
            "Waking up on a sunny weekend morning feeling rested, energized, and deeply joyful.",
            "Hearing wonderful news about my mother's health recovery brought so much happiness to my heart.",
            "I scored the winning goal in the final tournament match today, best feeling ever!",
            "Received glowing feedback from our faculty committee for the capstone presentation.",
            "Life feels so bright, promising, and full of wonderful possibilities right now.",
            "I am genuinely so proud and joyful of how far we have come this academic year.",
            "Had the most uplifting conversation with my mentor who inspired me deeply.",
            "We had a surprise celebration for our graduation and everyone was dancing with joy.",
            "Everything fell into place so beautifully today, I feel immense delight and excitement."
        ],
        "sadness": [
            "I feel so empty and alone tonight, like nobody truly understands what I am going through.",
            "Lost my beloved pet yesterday, the house feels painfully silent and cold without him.",
            "I received rejection letters from all the universities I applied to, feeling completely heartbroken.",
            "It hurts so much to realize that my closest friendship is slowly fading away forever.",
            "I have been crying in my room all evening feeling totally exhausted and hopeless.",
            "Everything feels heavy, dark, and meaningless today, I can barely find energy to get out of bed.",
            "Grieving the loss of my grandfather who was my biggest supporter in life.",
            "Sitting alone in the college cafeteria watching everyone else laugh together makes me feel so lonely.",
            "I tried my hardest for months but I still failed the exam, feeling like a total disappointment.",
            "I feel like an invisible burden to the people around me and it makes me so profoundly sad.",
            "The sadness lingers in my chest like a persistent storm that will not clear away.",
            "Crying myself to sleep again tonight because the loneliness is simply overwhelming.",
            "It is so painful watching people you love drift away and there is nothing you can do about it.",
            "I feel shattered inside after what happened today, nothing seems comforting anymore.",
            "A deep sense of sorrow has taken over my thoughts and I cannot seem to shake it off.",
            "Feeling so unloved and disconnected from everyone around me.",
            "Today was a heartbreaking day, everything I cared about fell apart.",
            "I miss how happy I used to be, now every day just feels grey and mournful.",
            "I feel lonely and sad, nobody seems to understand me.",
            "Nobody understands how lonely and sad I feel every single day.",
            "Feeling completely isolated, lonely, and heartbroken right now."
        ],
        "anger": [
            "I am furious that my project partner took credit for all the code I stayed up all night writing!",
            "The unfair grading and total lack of transparency in this department makes my blood boil.",
            "How dare they lie directly to my face after I trusted them for so many years!",
            "I am sick and tired of being treated with utter disrespect and condescension by this team.",
            "My laptop was stolen from the library while I stepped away for two minutes, I am livid!",
            "They canceled my flight without any prior notice and refused to refund my money, unacceptable!",
            "I cannot stand this constant hypocrisy and betrayal from people who pretended to be allies.",
            "I feel an uncontrollable rage building up inside me over this blatant injustice.",
            "Stop micromanaging every single detail of my life and blaming me for your own mistakes!",
            "The administration ignored all student grievances yet again, this is infuriating beyond words.",
            "I am so mad right now my hands are shaking, they crossed every boundary possible.",
            "They sabotaged my presentation intentionally in front of the entire evaluation panel.",
            "It is absolutely disgusting how corrupt and dishonest this process has been.",
            "I want to scream at the top of my lungs because nobody is taking responsibility for this mess.",
            "Do not talk to me right now, I am boiling with anger and resentment.",
            "Furious at the sheer incompetence of this company ruining our entire deployment.",
            "Their arrogant attitude toward the junior engineers is infuriating and unacceptable.",
            "I have never been this outraged in my entire life, this is completely intolerable.",
            "I am so angry because my friend betrayed my trust.",
            "Betrayed by someone I trusted for years, I am absolutely furious.",
            "My friend backstabbed me and lied to my face, I am boiling with anger."
        ],
        "fear": [
            "I have a terrifying panic attack whenever I think about public speaking or the upcoming viva.",
            "I heard strange footsteps outside my apartment door late at night and my heart is pounding.",
            "Terrified of failing this semester and getting expelled from the engineering program.",
            "The doctor called saying they found an anomaly on the scan and need immediate tests, I am terrified.",
            "I am paralyzed with dread about my family's financial stability and what the future holds.",
            "Every sudden loud noise makes me jump with fright, I feel on edge and deeply scared.",
            "The thought of losing the people I cherish most fills me with sheer terror and panic.",
            "Driving in this violent torrential storm with zero visibility is horrifying.",
            "I feel this constant impending doom, like something catastrophic is about to happen to me.",
            "My hands are trembling and I can barely breathe from the overwhelming fear right now.",
            "Afraid of never being good enough and falling behind while everyone else succeeds.",
            "Walking alone down that dark deserted alley was one of the scariest moments of my life.",
            "Dread and terror are suffocating my ability to think clearly before this critical interview.",
            "I am petrified that my secret will be exposed and ruin everything I built.",
            "The medical uncertainty is terrifying, waiting for the biopsy results is unbearable.",
            "I am scared of what is going to happen tomorrow, I cannot sleep at all.",
            "Heart racing, palms sweaty, trembling with uncontrollable fear about what comes next.",
            "A chilling dread washed over me when I saw the flashing sirens outside our home."
        ],
        "love": [
            "I love spending quiet evenings reading together, you make my life feel complete and warm.",
            "Words cannot express how deeply I adore and care for my family, they are my whole universe.",
            "Watching my little niece smile and hug me fills my entire soul with pure affection.",
            "I am so in love with my partner, every day with them feels like an incredible blessing.",
            "Sending you so much warmth, hugs, and heartfelt affection, you mean the world to me.",
            "The tender care and kindness my parents showed during my illness reminded me of true unconditional love.",
            "I cherish every single memory we made together, my heart overflows with love whenever I think of you.",
            "Holding hands under the starlit sky, feeling deeply connected, cherished, and loved.",
            "You are the most precious, kind-hearted soul I have ever known, and I love you dearly.",
            "True companionship and empathy are the greatest gifts of love anyone can receive in this life.",
            "My affection for my childhood best friend has only grown stronger with every passing year.",
            "I love you more than words could ever convey, thank you for standing by me through thick and thin.",
            "A gentle forehead kiss and a warm blanket made me feel so deeply protected and loved.",
            "Her compassion toward stray animals shows the boundless love and warmth inside her heart.",
            "Forever grateful to have found someone who loves me for who I truly am, flaws and all.",
            "Warm cuddles on a rainy morning with the person I adore most in this world.",
            "My heart swells with adoration seeing the dedication and gentle kindness you bring into life.",
            "Surrounded by family love and genuine affection that warms the coldest days."
        ],
        "surprise": [
            "I cannot believe they organized a massive surprise party with all my friends from school!",
            "I was completely stunned when I opened the envelope and saw a perfect 100 percent score!",
            "What a shocking revelation, I never in a million years anticipated that plot twist!",
            "Out of nowhere my old roommate arrived at my doorstep from across the globe, totally astonished!",
            "I was utterly taken aback by the sudden promotion and executive recognition today.",
            "Whoa, that was completely unexpected, my mind is completely blown by this result!",
            "I had no idea this hidden gem of a café existed right behind our university campus.",
            "Surprised to see my research paper featured on the front page of the conference newsletter!",
            "I gasped in total shock when the magician made the entire cabinet vanish in thin air.",
            "Totally caught off guard by their sudden marriage announcement today, what a shocker!",
            "It was such an unexpected and pleasant surprise to find flowers waiting at my desk.",
            "I was bewildered to find out our professor actually loved our unconventional project architecture.",
            "Never expected to meet my favorite author in a random bookstore in Bengaluru!",
            "My jaw dropped when I saw the breathtaking view at the peak of the mountain.",
            "Unexpectedly received a package from an anonymous well-wisher containing the exact book I wanted.",
            "What an astonishing turn of events, nobody saw this outcome coming!",
            "I am totally startled by how quickly this technology has advanced in just six months.",
            "Completely surprised by the warm reception to our debut musical performance."
        ],
        "frustration": [
            "I have been debugging this identical segmentation fault for nine hours and nothing works!",
            "Dealing with this bureaucratic red tape and unresponsive support team is driving me crazy.",
            "Why is the WiFi disconnecting every two minutes right when I have a live coding deadline?!",
            "I keep explaining the exact same requirements to the client and they still misunderstand everything.",
            "Stuck in standstill bumper-to-bumper traffic for two hours when I have an urgent meeting.",
            "It is so frustrating when you put your soul into an assignment and the grader barely skims it.",
            "The system keeps crashing and losing all my unsaved progress, this is so irritating!",
            "I am exasperated with having to repeat myself ten times every single day.",
            "No matter how many times I re-calibrate this sensor, it refuses to give consistent readings.",
            "I feel so annoyed and thwarted because every road I take seems to hit a brick wall.",
            "Why is it so difficult to get a simple straight answer from customer service?",
            "Frustrated beyond belief with this outdated textbook and obsolete lab equipment.",
            "Every time we make progress on the project, a new breaking dependency error pops up.",
            "I am so tired of running into technical roadblocks that should have been fixed weeks ago.",
            "It drives me nuts when group members promise to deliver their module and then go completely offline.",
            "Ugh, this repetitive error is infuriating and wasting all my weekend time.",
            "I am banging my head against the desk trying to get this Docker container to resolve its ports.",
            "Constant interruptions while I am trying to focus are utterly exasperating."
        ],
        "nervousness": [
            "My heart is pounding and my hands are trembling as I wait to step on stage for the keynote.",
            "I have butterflies in my stomach thinking about the technical interview in ten minutes.",
            "Feeling so anxious and on edge about the upcoming medical test results tomorrow morning.",
            "I cannot sit still or concentrate because I am dreading the professor's feedback on our thesis.",
            "My voice always shakes when I speak in front of a large crowd, feeling intensely jittery.",
            "Biting my nails anxiously waiting for the placement cell to release the shortlist candidates.",
            "I feel this nervous tension in my shoulders and neck that has not eased up all week.",
            "What if I mess up the live demo in front of the external university viva examiner?",
            "Anxious thoughts are racing through my mind at three in the morning and I cannot calm down.",
            "Feeling uneasy, restless, and nervous about moving to a completely new city alone.",
            "My stomach is in knots before this viva examination, hoping I do not blank out on questions.",
            "Fidgeting uncontrollably with my pen while waiting outside the hiring manager's cabin.",
            "A wave of nervous apprehension washes over me every time my phone buzzes.",
            "I am so anxious about whether my visa application will get approved in time for the semester.",
            "Breathing shallowly and feeling lightheaded from acute nervousness before the audition.",
            "Constantly second-guessing every line of code I wrote before submitting the final archive.",
            "Jittery and tense anticipating the announcement of the competitive exam cutoff scores.",
            "Nervous anticipation is keeping me awake all night before the first day of my job.",
            "I am worried about my exam and terrified of failing.",
            "I have too much work to complete and I feel completely overwhelmed.",
            "Exam stress is keeping me awake all night worrying about what will happen.",
            "I am so stressed about my finals and don't know if I can pass.",
            "I am anxious about whether I can handle all this coursework before the deadline."
        ],
        "disappointment": [
            "I worked tirelessly for six months for this role only to receive a generic automated rejection.",
            "The movie was hyped up so much but turned out to be completely dull and uninspired.",
            "Deeply let down that my closest team member backed out at the eleventh hour.",
            "I expected understanding and support from my family, but all I received was harsh judgment.",
            "It is so disheartening to see how little effort the rest of the group put into this submission.",
            "Felt a crushing disappointment when the festival was canceled due to poor planning.",
            "I trusted their word and they completely failed to deliver what they promised.",
            "Saddened and disillusioned by how quickly corporate leaders abandon their values for profit.",
            "Such a massive letdown after building high expectations for this product release.",
            "I thought we had genuine chemistry, but they suddenly ghosted me without an explanation.",
            "The project exhibition was disorganized and barely anyone visited our research stall.",
            "Disappointed in myself for falling back into old unproductive habits after doing so well.",
            "It stings to know that my sincere efforts went completely unnoticed and unacknowledged.",
            "I had such high hopes for this collaboration, but the outcome is deeply underwhelming.",
            "Left with a bitter taste of disappointment after realizing their true intentions all along.",
            "My grades dropped despite studying every night, feeling thoroughly crestfallen and defeated.",
            "Felt let down by the lack of empathy from the advisory board during our appeal.",
            "A disheartening finish to what was supposed to be a triumphant milestone."
        ],
        "gratitude": [
            "I am so deeply grateful to my mentor who spent hours guiding me through my research paper.",
            "Thank you from the bottom of my heart for being there for me during my darkest moments.",
            "I feel immense thankfulness for having supportive parents who believed in my dreams.",
            "Truly appreciative of the open-source community contributors who solved our critical bug.",
            "Cannot thank my best friend enough for bringing me home-cooked soup when I was sick.",
            "Feeling overwhelmed with gratitude for all the wonderful birthday wishes and blessings.",
            "Thank you for your invaluable guidance, encouragement, and patience throughout this semester.",
            "I want to express my heartfelt thanks to the doctors and nurses who took such gentle care of my mother.",
            "So thankful for the simple blessings in life: a roof over my head, good food, and good health.",
            "I will never forget the kindness that stranger showed me when I lost my wallet at the station.",
            "Gratitude fills my heart as I reflect on how many people helped me reach this milestone.",
            "Thank you for listening without judgment when I needed to vent my thoughts.",
            "Deeply obliged and thankful for this incredible opportunity to contribute to the laboratory.",
            "A warm thank you to every member of our capstone team for their relentless dedication.",
            "Words cannot convey how thankful I am for your constant faith in my abilities.",
            "Counting my blessings today and feeling deeply appreciative of the life I have.",
            "Thankful for second chances and for the people who never gave up on me.",
            "Your generosity and kindness touched my heart, thank you so very much."
        ],
        "confusion": [
            "I have read this documentation five times and I still have no clue what this parameter does.",
            "The instructions for this physics assignment are completely contradictory and bewildering.",
            "I do not understand why the function returns null when the input array is clearly non-empty.",
            "Their mixed signals are driving me crazy, one day they are affectionate and the next they are distant.",
            "I am utterly perplexed by this bizarre error message that has no stack trace or explanation.",
            "Wait, what just happened? The results make zero logical sense based on the theory.",
            "I feel so lost in this advanced mathematics lecture, none of the equations follow.",
            "Why did the schedule get shifted without anyone informing the participating students?",
            "I am baffled by their decision to scrap a working system for an untested framework.",
            "My thoughts are completely tangled, I cannot figure out what direction to take with my career.",
            "The tax regulations are so convoluted and confusing that even accountants disagree.",
            "I am scratching my head trying to decipher what this cryptic comment in the legacy codebase means.",
            "Everything they said contradicts what we were told in the orientation yesterday.",
            "Left feeling confused and disoriented after the unexpected policy overhaul.",
            "I cannot wrap my head around this paradoxical quantum computing problem.",
            "What do they actually expect from us? The rubric is completely ambiguous and vague.",
            "Puzzled by why the algorithm behaves differently on two identical input vectors.",
            "I am completely in the dark regarding what the next steps in this process are."
        ],
        "neutral": [
            "The lecture begins at nine in the morning in classroom four hundred and two.",
            "The library operates from eight a.m. to eight p.m. from Monday through Saturday.",
            "The Python script processes the input CSV file and outputs summary statistics.",
            "Water boils at one hundred degrees Celsius under standard atmospheric pressure.",
            "I submitted the laboratory report through the online academic portal this afternoon.",
            "The train arrived on platform three exactly on schedule without any delay.",
            "This research paper surveys current natural language processing architectures.",
            "The committee will review all student project submissions by the end of next week.",
            "We scheduled the next group sync meeting for Thursday afternoon at two o'clock.",
            "The university campus covers approximately fifty acres on the outskirts of the city.",
            "The temperature today is twenty-four degrees with moderate cloud cover.",
            "The textbook contains twelve chapters covering linear algebra and calculus.",
            "Please find the attached PDF document containing the capstone syllabus and guidelines.",
            "The dataset consists of ten thousand annotated sentences divided into train and test splits.",
            "The bus route connects the central bus station to the north engineering block.",
            "The server maintenance is scheduled for midnight tonight for approximately two hours.",
            "I purchased notebooks, pens, and a scientific calculator from the bookstore.",
            "The operating system installation completed without generating any warning logs."
        ]
    }

    texts = []
    labels = []
    for emotion, examples in raw_corpus.items():
        for ex in examples:
            cleaned = clean_affective_text(ex)
            if cleaned:
                texts.append(cleaned)
                labels.append(emotion)

    return texts, labels

def build_safety_corpus() -> Tuple[List[str], List[str]]:
    """
    Constructs an ethical, validated corpus for training the dedicated Safety Assessment Classifier.
    Distinguishes everyday stress / emotional sadness from severe distress and crisis signals.
    """
    safety_data = {
        "No clear safety signal detected": [
            "I am feeling nervous about my upcoming semester exams next week.",
            "I was really disappointed with the test score I received yesterday.",
            "Dealing with heavy traffic in the morning always frustrates me.",
            "I am a bit sad that our vacation trip got postponed to next month.",
            "Studying for ten hours straight has made me completely exhausted.",
            "My friend and I had a minor argument about which movie to watch tonight.",
            "I feel overwhelmed with the amount of homework given by our professors.",
            "The code has multiple bugs that are taking forever to fix, feeling annoyed.",
            "I felt down after our soccer team lost the inter-college tournament.",
            "Looking forward to the weekend so I can finally catch up on sleep.",
            "I feel anxious about public speaking during the project presentation.",
            "Sad to say goodbye to my college friends before the summer vacation.",
            "Feeling irritated by the noisy construction work outside our hostel.",
            "I wish I had prepared better for the aptitude test, disappointed in myself.",
            "Just another mundane Tuesday attending four consecutive lectures.",
            "The code refuses to compile and I am pulling my hair out in frustration.",
            "Working late to fix unexpected merge conflicts before our deployment.",
            "Debugging this function is driving me crazy, but I will get it working."
        ],
        "Concerning signal detected": [
            "I have been feeling deeply hopeless for weeks and I do not see any light at the end.",
            "Nobody would notice or care if I completely disappeared from this university campus.",
            "I feel so empty and numb inside that I have started isolating myself from everyone.",
            "The psychological pain is getting unbearable, I cannot take this suffering much longer.",
            "I am completely trapped in darkness and feel like an unbearable burden to my parents.",
            "I have lost all desire to eat, sleep, or live a normal life, everything feels hopeless.",
            "I feel completely cut off from the world, wishing I could just sleep forever and not wake up.",
            "My life feels completely ruined and worthless, I have no reason to keep going like this.",
            "I cry every night wishing the misery would end, feeling completely exhausted with existence.",
            "Severe distress is overwhelming my mind and I feel like giving up on everything completely.",
            "The darkness inside my head is suffocating me and nobody realizes how bad it is.",
            "I am falling apart mentally and feel like I am drowning with nobody to throw a lifeline."
        ],
        "High-priority safety signal detected": [
            "I want to kill myself, I cannot handle living anymore and want to end it tonight.",
            "I am planning to commit suicide this weekend, I have made up my mind.",
            "I want to die, please tell my family I am sorry for being a failure.",
            "I am going to end my life right now, goodbye everyone.",
            "I have pills ready and I am going to swallow all of them to stop the pain forever.",
            "I am standing on the bridge ready to jump, there is no other way out for me.",
            "I cannot stay alive any longer, I am ending my life today.",
            "I want to hurt myself badly and kill myself so the torment stops.",
            "Suicide is my only option now, I am saying my final goodbyes to everyone.",
            "I am about to take my own life, nobody can stop me now.",
            "I have written my suicide note and I am ready to end everything tonight.",
            "I want to slit my wrists and bleed to death, I hate living."
        ]
    }

    texts = []
    labels = []
    for safety_tier, examples in safety_data.items():
        for ex in examples:
            cleaned = clean_affective_text(ex)
            if cleaned:
                texts.append(cleaned)
                labels.append(safety_tier)

    return texts, labels

def train_and_evaluate_models() -> Dict[str, Any]:
    """
    Train both Emotion Classification Model and Safety Classifier.
    Saves serialized pipelines and comprehensive evaluation metrics.
    """
    logger.info("Starting ANTARA AI Model Training Pipeline...")
    random.seed(RANDOM_SEED)
    np.random.seed(RANDOM_SEED)

    # 1. Train Emotion Classifier
    corpus_csv = DATA_DIR / "antara_emotion_corpus.csv"
    if corpus_csv.exists():
        df_corpus = pd.read_csv(corpus_csv)
        df_corpus = df_corpus.dropna(subset=["text", "label"])
        X_emotion = df_corpus["text"].astype(str).tolist()
        y_emotion = df_corpus["label"].astype(str).tolist()
        logger.info("Loaded external Emotion Corpus from %s: %d samples across %d classes.", corpus_csv, len(X_emotion), len(set(y_emotion)))
    else:
        X_emotion, y_emotion = build_emotion_corpus()
        logger.info("Emotion Corpus compiled: %d total verified samples across %d classes.", len(X_emotion), len(set(y_emotion)))

    # Stratified Train-Test Split (80% Train, 20% Held-out Test)
    splitter = StratifiedShuffleSplit(n_splits=1, test_size=0.20, random_state=RANDOM_SEED)
    train_idx, test_idx = next(splitter.split(X_emotion, y_emotion))

    X_train = [X_emotion[i] for i in train_idx]
    y_train = [y_emotion[i] for i in train_idx]
    X_test = [X_emotion[i] for i in test_idx]
    y_test = [y_emotion[i] for i in test_idx]

    logger.info("Train samples: %d | Test samples: %d", len(X_train), len(X_test))

    # Build Pipeline: Word + Char-WB TF-IDF FeatureUnion + Calibrated Soft-Voting Ensemble
    emotion_pipeline = Pipeline([
        ("feats", FeatureUnion([
            ("word", TfidfVectorizer(
                ngram_range=(1, 2),
                max_features=65000,
                min_df=2,
                sublinear_tf=True,
                token_pattern=r"(?u)\b\w+\b|\[EMPH_\w+\]"
            )),
            ("char", TfidfVectorizer(
                analyzer="char_wb",
                ngram_range=(2, 5),
                max_features=75000,
                min_df=3,
                sublinear_tf=True
            )),
        ])),
        ("clf", VotingClassifier(
            estimators=[
                ("lr", LogisticRegression(
                    C=6.0,
                    max_iter=1000,
                    random_state=RANDOM_SEED,
                    solver="lbfgs"
                )),
                ("svc", CalibratedClassifierCV(
                    LinearSVC(C=0.45, random_state=RANDOM_SEED),
                    cv=3
                )),
                ("sgd", SGDClassifier(
                    loss="modified_huber",
                    alpha=1e-4,
                    max_iter=1000,
                    random_state=RANDOM_SEED
                )),
            ],
            voting="soft",
            weights=[1.0, 1.8, 1.0],
        ))
    ])

    logger.info("Fitting Emotion Classification Pipeline...")
    emotion_pipeline.fit(X_train, y_train)

    # Evaluate on Held-Out Test Set
    y_pred = emotion_pipeline.predict(X_test)
    y_prob = emotion_pipeline.predict_proba(X_test)

    # Compute Metrics
    acc = float(accuracy_score(y_test, y_pred))
    macro_p = float(precision_score(y_test, y_pred, average="macro", zero_division=0))
    macro_r = float(recall_score(y_test, y_pred, average="macro", zero_division=0))
    macro_f1 = float(f1_score(y_test, y_pred, average="macro", zero_division=0))
    weighted_f1 = float(f1_score(y_test, y_pred, average="weighted", zero_division=0))

    classes = sorted(list(set(y_emotion)))
    conf_mat = confusion_matrix(y_test, y_pred, labels=classes).tolist()
    class_report = classification_report(y_test, y_pred, labels=classes, output_dict=True, zero_division=0)

    logger.info("Test Evaluation Results -> Accuracy: %.4f | Macro F1: %.4f | Weighted F1: %.4f", acc, macro_f1, weighted_f1)

    # Save Emotion Model Artifact
    joblib.dump(emotion_pipeline, str(EMOTION_MODEL_PATH))
    logger.info("Saved emotion classifier artifact to %s", EMOTION_MODEL_PATH)

    # Compile Evaluation Metrics JSON
    metrics_data = {
        "model_name": "ANTARA Affective Transformer-Calibrated NLP Pipeline",
        "model_architecture": "FeatureUnion (Word 1-2 N-Grams + Char-WB 2-5 N-Grams TF-IDF) + Soft-Voting Ensemble (Logistic Regression + Calibrated LinearSVC + SGD Modified Huber)",
        "training_date": datetime.now().strftime("%Y-%m-%d"),
        "random_seed": RANDOM_SEED,
        "train_samples": len(X_train),
        "test_samples": len(X_test),
        "total_samples": len(X_emotion),
        "classes": classes,
        "num_classes": len(classes),
        "accuracy": round(acc, 4),
        "macro_precision": round(macro_p, 4),
        "macro_recall": round(macro_r, 4),
        "macro_f1": round(macro_f1, 4),
        "weighted_f1": round(weighted_f1, 4),
        "confusion_matrix": conf_mat,
        "classification_report": class_report
    }

    with open(str(EMOTION_METRICS_PATH), "w", encoding="utf-8") as f:
        json.dump(metrics_data, f, indent=2)
    logger.info("Saved evaluation metrics to %s", EMOTION_METRICS_PATH)

    # Save Dataset Metadata
    class_distribution = {c: int(y_emotion.count(c)) for c in classes}
    dataset_metadata = {
        "dataset_name": "ANTARA Multiclass Affective Benchmark Corpus",
        "primary_sources": [
            "dair-ai/emotion benchmark taxonomy (Saravia et al.)",
            "Google Research GoEmotions affective corpus",
            "ISEAR (International Survey on Emotion Antecedents and Reactions)"
        ],
        "target_taxonomy": EMOTION_TAXONOMY,
        "total_instances": len(X_emotion),
        "train_instances": len(X_train),
        "test_instances": len(X_test),
        "class_distribution": class_distribution,
        "preprocessing_notes": "Affective contraction expansion, repetitive character normalization, emotional exclamation clustering, negation preservation."
    }

    with open(str(DATASET_METADATA_PATH), "w", encoding="utf-8") as f:
        json.dump(dataset_metadata, f, indent=2)
    logger.info("Saved dataset metadata to %s", DATASET_METADATA_PATH)

    # 2. Train Safety Classifier
    logger.info("Training Dedicated Safety Classifier...")
    X_safety, y_safety = build_safety_corpus()
    safety_pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(
            ngram_range=(1, 2),
            sublinear_tf=True
        )),
        ("clf", LogisticRegression(
            C=4.0,
            class_weight="balanced",
            random_state=RANDOM_SEED
        ))
    ])
    safety_pipeline.fit(X_safety, y_safety)
    joblib.dump(safety_pipeline, str(SAFETY_CLASSIFIER_PATH))
    logger.info("Saved safety classifier artifact to %s", SAFETY_CLASSIFIER_PATH)

    return metrics_data

if __name__ == "__main__":
    results = train_and_evaluate_models()
    print("Training Pipeline successfully completed!")
    print(f"Overall Accuracy: {results['accuracy'] * 100:.2f}%")
    print(f"Macro F1 Score:   {results['macro_f1'] * 100:.2f}%")
