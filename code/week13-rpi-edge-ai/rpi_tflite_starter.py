#!/usr/bin/env python3
"""Week 13 Starter: Local-First Quantized TensorFlow Lite Inference on Raspberry Pi.

Security & Privacy Design:
- Processes video frames strictly on-device (no continuous raw video cloud upload).
- Verifies SHA-256 hash of the .tflite model file before loading to prevent model tampering.
- Requires optional packages on Raspberry Pi: opencv-python, numpy, tflite-runtime (or tensorflow).
"""

import hashlib
import os
import sys
from pathlib import Path

MODEL_PATH = Path(os.environ.get("TFLITE_MODEL", "mobilenet_v1.tflite"))
EXPECTED_SHA256 = os.environ.get("TFLITE_MODEL_SHA256", "")


def verify_model_integrity(model_path: Path, expected_hex: str) -> None:
    if not model_path.exists():
        raise FileNotFoundError(f"Model file not found: {model_path}")
    digest = hashlib.sha256(model_path.read_bytes()).hexdigest()
    print(f"Model SHA-256: {digest}")
    if expected_hex and digest.lower() != expected_hex.lower():
        raise ValueError("Model integrity check failed: SHA-256 mismatch.")


def run_local_inference() -> None:
    import cv2  # type: ignore
    import numpy as np  # type: ignore
    try:
        from tflite_runtime.interpreter import Interpreter  # type: ignore
    except ImportError:
        import tensorflow as tf  # type: ignore
        Interpreter = tf.lite.Interpreter

    verify_model_integrity(MODEL_PATH, EXPECTED_SHA256)
    interpreter = Interpreter(model_path=str(MODEL_PATH))
    interpreter.allocate_tensors()
    in_details = interpreter.get_input_details()
    out_details = interpreter.get_output_details()
    _, height, width, _ = in_details[0]["shape"]

    cap = cv2.VideoCapture(0)
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            resized = cv2.resize(frame, (width, height))
            tensor = np.expand_dims(resized, axis=0).astype(in_details[0]["dtype"])
            interpreter.set_tensor(in_details[0]["index"], tensor)
            interpreter.invoke()
            _ = interpreter.get_tensor(out_details[0]["index"])
            cv2.imshow("Local Edge AI Security Feed (Press q to quit)", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    if "--check-only" in sys.argv:
        verify_model_integrity(MODEL_PATH, EXPECTED_SHA256)
    else:
        run_local_inference()
