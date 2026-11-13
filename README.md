# SkyRelay

A simulated UAV that takes off from a moving car, climbs to the best cellular signal,
tracks the car with camera and lidar while keeping line of sight, and lands back on the
car while it drives. Built end to end as a systems-engineering project.

**Stack:** Ubuntu 24.04 · ROS 2 Jazzy · Gazebo Harmonic · PX4 v1.17.0 SITL · uXRCE-DDS · C++ (Eigen) · Python

## Milestones

- [ ] M0 Environment set up (PX4 SITL + Gazebo + ROS 2, takeoff from QGroundControl)
- [ ] M1 Offboard control
- [ ] M2 Car in the world, broadcasting GPS on ROS 2
- [ ] M3 Launch from the driving car and follow
- [ ] M4 Signal model
- [ ] M5 Classical signal search with line of sight
- [ ] M6 GStreamer camera pipeline and perception
- [ ] M7 EKF car tracker (car GPS + camera + lidar, GPS dropouts)
- [ ] M8 MPC tracking with kinematic models
- [ ] M9 30-minute mission and landing on the moving car
- [ ] M10 AI on the device
- [ ] M11 RL guidance vs classical
- [ ] M12 Real-time optimization and failsafes
