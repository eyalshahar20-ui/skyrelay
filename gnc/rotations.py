import numpy as np

def rot_x(phi): # function to compute the rotation matrix about the x-axis
    """
    Returns the rotation matrix for a rotation about the x-axis by an angle phi (in radians).
    
    """
    c = np.cos(phi)
    s = np.sin(phi)
    
    return np.array ([
        [1.0, 0.0, 0.0],
        [0.0, c, -s],
        [0.0, s, c]
    ]) 


def rot_y(theta):
    """Rotation about y (pitch), body -> world. theta in radians."""
    c = np.cos(theta)
    s = np.sin(theta)
    return np.array([
        [  c, 0.0,  s],
        [  0.0, 1.0,  0.0],
        [  -s, 0.0,  c],
    ])


def rot_z(psi):
    """Rotation about z (yaw), body -> world. psi in radians."""
    c = np.cos(psi)
    s = np.sin(psi)
    return np.array([
        [ c,  -s, 0.0],
        [ s,  c, 0.0],
        [ 0.0,  0.0, 1.0],
    ])

def rot_zyx(phi, theta, psi):
    """Body -> world (NED) rotation, ZYX Euler angles in radians."""
    return rot_z(psi) @ rot_y(theta) @ rot_x(phi)