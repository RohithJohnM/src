# 1-Joint Autonomous Robotic Arm (RViz Simulation)

This repository contains a ROS 2 simulation of a 1-joint autonomous robotic arm. It features a custom URDF model and a Python-based Inverse Kinematics (IK) controller that calculates joint angles to reach specific (X, Z) coordinates in 2D space.

## Features
* **Custom URDF Design:** A virtual robotic arm with a fixed base (0.47m) and a single rotating revolute joint attached to a sweeping arm (0.24m).
* **Headless Launch:** Uses a custom `view_robot.launch.py` to launch RViz2 and the Robot State Publisher without the manual GUI slider, allowing programmatic control.
* **Strict IK Controller:** A Python node (`ik_controller.py`) that uses `atan2` trigonometry to calculate exact joint angles.
* **Safety Limits:** The brain mathematically validates the target distance using the Pythagorean theorem before moving, rejecting unreachable coordinates.
* **Smooth Animation Loop:** Linear interpolation breaks the movement down into 50 micro-steps to simulate smooth, realistic servo motion instead of instantaneous teleportation.

## Prerequisites
* ROS 2 (Humble / Iron / etc.)
* Python 3
* `rviz2` and `robot_state_publisher` packages installed.

## Installation & Build
1. Clone this repository into the `src` folder of your ROS 2 workspace:
   ```bash
   cd ~/ros2_ws/src
   git clone <YOUR_GITHUB_URL_HERE>

2.  Build the package:
    ```bash

    cd ~/ros2_ws
    colcon build --packages-select my_robot_arm

3.  Source the workspace:
    ```bash

    source install/setup.bash

## How to Run the Simulation

You will need two separate terminal windows to run the "Body" (RViz) and the "Brain" (Controller).

Terminal 1: Launch the Visualizer
    ```bash
    cd ~/ros2_ws
    source install/setup.bash
    ros2 launch my_robot_arm view_robot.launch.py

(Note: In RViz, ensure the Fixed Frame is set to world and the RobotModel Description Topic is set to /robot_description)

Terminal 2: Start the IK Controller
    ```bash
    cd ~/ros2_ws
    source install/setup.bash
    python3 src/my_robot_arm/ik_controller.py

## Usage & Coordinate System

Once the controller is running, it will prompt you for **X** and **Z** target coordinates.

- **X-Axis:** Forward Reach  
- **Z-Axis:** Vertical Height (Up)  

Since this is a **single-joint rigid arm** with a length of **0.24 m**, valid coordinates must fall **exactly on the circumference of a 0.24 m radius circle** centered at the joint origin.

---

## Coordinate Constraint

To be valid, the target must satisfy:

\[
\sqrt{X^2 + Z^2} = 0.24
\]

Any coordinate outside or inside this radius will be rejected by the controller.

---

## Example Commands

- `X: 0.24, Z: 0.0`  
  → Arm points perfectly **horizontal**

- `X: 0.0, Z: 0.24`  
  → Arm points perfectly **vertical**

- `X: 0.17, Z: 0.17`  
  → Arm points at approximately a **45° angle**