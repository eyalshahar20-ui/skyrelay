import numpy as np
from gnc.rotations import rot_zyx

def test_orthogonal():
    rng = np.random.default_rng(0)
    for _ in range(100):
        phi, theta, psi = rng.uniform(-np.pi, np.pi, 3)
        R = rot_zyx(phi, theta, psi)
        assert np.allclose(R @ R.T, np.eye(3))
        assert np.isclose(np.linalg.det(R), 1.0)

import numpy as np
from gnc.rotations import rot_zyx

def test_yaw_90_nose():
    # Test that a yaw of 90 degrees (pi/2 radians) rotates the nose to the east
    phi = 0.0  # roll
    theta = 0.0  # pitch
    psi = np.pi / 2  # yaw

    R = rot_zyx(phi, theta, psi)

    # The expected rotation matrix for a yaw of 90 degrees
    expected_R = np.array([
        [0.0, -1.0, 0.0],
        [1.0, 0.0, 0.0],
        [0.0, 0.0, 1.0]
    ])

    assert np.allclose(R, expected_R), f"Rotation matrix does not match expected value.\nExpected:\n{expected_R}\nGot:\n{R}"


import numpy as np
from gnc.rotations import rot_zyx

def test_det_is_one():
    # Test that the determinant of the rotation matrix is 1
    phi = np.random.uniform(-np.pi, np.pi)
    theta = np.random.uniform(-np.pi, np.pi)
    psi = np.random.uniform(-np.pi, np.pi)

    R = rot_zyx(phi, theta, psi)
    det_R = np.linalg.det(R)

    assert np.isclose(det_R, 1.0), f"Determinant of rotation matrix is not 1. Got: {det_R}"

import numpy as np
from gnc.rotations import rot_zyx

def test_roll_90_right_wing_points_down():
    # Test that a roll of 90 degrees (pi/2 radians) points the right wing down
    phi = np.pi / 2  # roll
    theta = 0.0      # pitch
    psi = 0.0        # yaw

    R = rot_zyx(phi, theta, psi)

    # The expected rotation matrix for a roll of 90 degrees
    expected_R = np.array([
        [1.0, 0.0, 0.0],
        [0.0, 0.0, -1.0],
        [0.0, 1.0, 0.0]
    ])

    assert np.allclose(R, expected_R), f"Rotation matrix does not match expected value.\nExpected:\n{expected_R}\nGot:\n{R}"