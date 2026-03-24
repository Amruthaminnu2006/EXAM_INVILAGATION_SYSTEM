import yaml
import time
import threading
import cv2
import numpy as np
from utils.logger import logger
from modules.video_loader import VideoLoader
from modules.detector import Detector
from modules.tracker import Tracker
from modules.pose_estimator import PoseEstimator
from modules.behavior_analyzer import BehaviorAnalyzer
from modules.scoring import ScoringSystem
from modules.cross_camera import CrossCameraCorrelator
from dashboard.app import run_flask, frame_buffer, event_log, student_scores

def load_config(config_path="config/config.yaml"):
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)

def main():
    config = load_config()
    
    # Initialize Core modules
    video_loader = VideoLoader(
        config['video']['front_path'],
        config['video']['back_path'],
        (config['video']['frame_width'], config['video']['frame_height'])
    )
    
    detector = Detector(
        config['detection']['model_path'],
        config['detection']['confidence_threshold'],
        config['detection']['target_classes']
    )
    
    tracker = Tracker(config['tracking']['algorithm'])
    pose_estimator = PoseEstimator()
    behavior_analyzer = BehaviorAnalyzer(
        config['behavior']['side_look_threshold'],
        config['behavior']['side_look_count'],
        config['behavior']['time_window']
    )
    
    scoring_system = ScoringSystem(
        config['scoring']['weights'],
        config['scoring']['decay_rate']
    )
    
    correlator = CrossCameraCorrelator()

    # Start dashboard in separate thread
    flask_thread = threading.Thread(target=run_flask, args=(config['dashboard']['port'],))
    flask_thread.daemon = True
    flask_thread.start()
    logger.info(f"Dashboard started on port {config['dashboard']['port']}")

    # Start video loading
    video_loader.start()

    try:
        logger.info("Starting main processing loop")
        while True:
            try:
                # Catch up to the latest frame if the queue is building up
                # This ensures the dashboard stays "Live" and doesn't lag/freeze
                qsize = video_loader.front_queue.qsize()
                if qsize > 1:
                    for _ in range(qsize - 1):
                        video_loader.front_queue.get_nowait()
                
                qsize_b = video_loader.back_queue.qsize()
                if qsize_b > 1:
                    for _ in range(qsize_b - 1):
                        video_loader.back_queue.get_nowait()

                frame_f, frame_b = video_loader.get_synced_frames()
                
                if frame_f is None:
                    time.sleep(0.01)
                    continue

                # Process Front Camera
                detections_f = detector.detect(frame_f)
                tracks_f = tracker.update(detections_f, frame_f)
                gaze_f = pose_estimator.estimate_gaze(frame_f, tracks_f)
                
                # Update scores
                suspicious_events = behavior_analyzer.analyze(tracks_f, gaze_f, detections_f)
                current_scores = scoring_system.update_scores(suspicious_events, tracks_f)

                # Draw detections on frame_f for dashboard
                for tid, tdata in tracks_f.items():
                    bbox = tdata["bbox"]
                    status = scoring_system.get_status(tid)
                    score = current_scores.get(tid, 0)
                    
                    # Detect if currently engaged in suspicious behavior
                    # Check current frame events for ANY suspicious activity
                    active_events = [e["type"] for e in suspicious_events if e["id"] == tid]
                    is_suspicious = any(t in ["phone_detected", "smartwatch_detected", "chit_detected", 
                                              "talking_proximity", "side_look_frequent"] 
                                     for t in active_events)
                    
                    # Also check recent history for persistent red box (last 3 seconds)
                    if not is_suspicious:
                        recent_logs = [el for el in event_log if el["id"] == tid and time.time() - el["timestamp"] < 3.0]
                        if any(l["type"] in ["phone_detected", "smartwatch_detected", "chit_detected", 
                                            "talking_proximity", "side_look_frequent"] for l in recent_logs):
                            is_suspicious = True

                    # Color logic: RED for ALERT or ANY suspicious activity, Orange for WATCHLIST, Green for NORMAL
                    if status == "ALERT" or is_suspicious:
                        color = (0, 0, 255) # Red in BGR
                        if is_suspicious:
                            status = "SUSPICIOUS!"
                    elif status == "WATCHLIST":
                        color = (0, 165, 255) # Orange in BGR
                    else:
                        color = (0, 255, 0) # Green in BGR
                    
                    cv2.rectangle(frame_f, (int(bbox[0]), int(bbox[1])), (int(bbox[2]), int(bbox[3])), color, 2)
                    cv2.putText(frame_f, f"ID:{tid} {status} ({int(score)})", (int(bbox[0]), int(bbox[1]-10)), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

                # Update Dashboard shared data
                if frame_f is not None:
                    frame_buffer["front"] = frame_f.copy()
                    if int(time.time()) % 10 == 0: 
                        logger.info(f"Frame buffer 'front' updated. Queue size: {video_loader.front_queue.qsize()}")
                    
                if frame_b is not None:
                    frame_buffer["back"] = frame_b.copy()
                else:
                    # If back is missing, we use a placeholder or empty frame if first run
                    if frame_buffer.get("back") is None and frame_f is not None:
                        frame_buffer["back"] = np.zeros_like(frame_f)
                
                if suspicious_events:
                    logger.info(f"Events: {suspicious_events}")
                    for event in suspicious_events:
                        event_msg = {"timestamp": time.time(), "id": event["id"], "type": event["type"]}
                        event_log.append(event_msg)
                
                student_scores.update(current_scores)
                
            except Exception as e:
                logger.error(f"Error in processing loop: {e}", exc_info=True)
                time.sleep(1) # Wait a bit before retrying

    except KeyboardInterrupt:
        logger.info("System shutting down...")
    finally:
        video_loader.stop()

if __name__ == "__main__":
    main()
