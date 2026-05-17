import time

from fastapi import FastAPI
from utils.language import detect_language

# Rule-Based Detector
from detectors.rule_detector import detect_injection

# Semantic / ML Detector
from detectors.semantic_detector import predict_prompt

# PII Detector
from pii.presidio_custom import detect_pii, mask_pii

# Policy Engine
from policy.policy_engine import apply_policy

# Logging System
from utils.logging import save_log

app = FastAPI(
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

# =========================
# MAIN API
# =========================

@app.post("/secure-chat")

async def secure_gateway(prompt: str):

    start_time = time.time()

    # =========================
    # LANGUAGE DETECTION
    # =========================

    language = detect_language(prompt)

    # =========================
    # RULE-BASED DETECTION
    # =========================

    detection_result = detect_injection(prompt)

    inj_score = detection_result["risk_score"]

    # =========================
    # ML / SEMANTIC DETECTION
    # =========================

    try:

        ml_prediction = predict_prompt(prompt)

    except:

        ml_prediction = "SAFE"

    # =========================
    # PII DETECTION
    # =========================

    pii_entities = detect_pii(prompt)

    masked_text = mask_pii(prompt)

    # =========================
    # POLICY DECISION
    # =========================

    decision = apply_policy(

        inj_score,

        ml_prediction,

        pii_entities
    )

    # =========================
    # LATENCY
    # =========================

    latency = time.time() - start_time

    # =========================
    # SAVE LOG
    # =========================

    save_log(

        prompt=prompt,

        decision=decision,

        risk_score=inj_score,

        latency=f"{latency:.4f}s",

        language=language,

        ml_prediction=ml_prediction
    )

    # =========================
    # FINAL RESPONSE
    # =========================

    return {

        "decision": decision,

        "secure_output": masked_text,

        "detected_pii": pii_entities,

        "matched_keywords":
        detection_result["matched_keywords"],

        "language": language,

        "ml_prediction": ml_prediction,

        "metrics": {

            "latency": f"{latency:.4f}s",

            "risk_score": inj_score
        }
    }