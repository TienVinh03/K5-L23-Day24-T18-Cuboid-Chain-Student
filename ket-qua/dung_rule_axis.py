"""Candidate E1 axis flag. Nam can import rule_axis into checks.py.

Experimental gates need calibration on round-1 audit; never detects 180-degree
front/back reversal. Synthetic tests are not real precision/recall evidence.
"""
import math

import numpy as np


def rule_axis(box, ctx):
    """Flag >30-degree axial disagreement on an elongated vehicle point set.

    Skip occlusion, near-square boxes, small samples, and isotropic clouds.
    Remove the bottom 0.25 m to reduce road contamination. Clipped surfaces
    can still bias PCA: inspect every flag in camera and all LiDAR views.
    """
    if (box["cls"] not in {"Car", "Truck", "Bus"}
            or box.get("occluded", False) or box["l"] / box["w"] < 1.5):
        return []
    points = ctx.points_in_box(box)
    points = points[points[:, 2] > box["z"] - box["h"] / 2 + 0.25]
    if len(points) < 20 or not np.isfinite(points[:, :3]).all():
        return []
    xy = points[:, :2].astype(float)
    xy -= np.median(xy, axis=0)
    values, vectors = np.linalg.eigh(xy.T @ xy / len(xy))
    if values[1] <= 1e-8 or values[1] / max(values[0], 1e-8) < 3:
        return []
    axis = math.atan2(vectors[1, 1], vectors[0, 1])
    delta = abs((axis - box["yaw"] + math.pi / 2) % math.pi - math.pi / 2)
    return ["E1"] if delta > math.radians(30) + 1e-10 else []
