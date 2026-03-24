import cv2
import numpy as np
from utils.logger import logger

class PoseEstimator:
    """
    Simple proximity-aware gaze estimator.
    Students look toward their nearest close neighbor if one exists.
    """
    def __init__(self):
        logger.info("PoseEstimator initialized - proximity-aware detection")

    def estimate_gaze(self, frame, tracks):
        """
        Determines gaze based on proximity to other students.
        Only assigns left/right gaze if a student has a VERY close neighbor (<120px).
        Otherwise, gaze is "center" (normal behavior).
        """
        gaze_data = {}
        
        if len(tracks) == 0:
            return gaze_data
        
        # Get all student positions
        positions = {}
        for tid, tdata in tracks.items():
            bbox = tdata["bbox"]
            center_x = (bbox[0] + bbox[2]) / 2
            center_y = (bbox[1] + bbox[3]) / 2
            positions[tid] = (center_x, center_y)
        
        # For each student, check if they have a VERY close neighbor
        for tid, (x, y) in positions.items():
            closest_neighbor = None
            min_distance = float('inf')
            neighbor_direction = None
            
            for other_tid, (other_x, other_y) in positions.items():
                if other_tid == tid:
                    continue
                
                # Calculate distance
                dist = ((x - other_x)**2 + (y - other_y)**2)**0.5
                
                # Only consider VERY close neighbors (< 120px = suspicious proximity)
                if dist < 120 and abs(y - other_y) < 80:  # Same row
                    if dist < min_distance:
                        min_distance = dist
                        closest_neighbor = other_tid
                        neighbor_direction = "left" if other_x < x else "right"
            
            # Assign gaze: only look sideways if there's a VERY close neighbor
            if closest_neighbor and min_distance < 120:
                gaze_data[tid] = neighbor_direction
            else:
                gaze_data[tid] = "center"  # Normal - looking at own paper
        
        return gaze_data
