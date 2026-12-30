"""Gesture mapping: landmark positions -> game actions."""
def classify(landmarks):
    # landmarks: list of (x,y); thumb tip vs index tip distance
    if not landmarks or len(landmarks)<9: return "none"
    dx=landmarks[4][0]-landmarks[8][0]; dy=landmarks[4][1]-landmarks[8][1]
    if (dx*dx+dy*dy)**0.5<0.05: return "click"
    return "move"
