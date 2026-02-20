import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    # 1. Find the path to your robot package
    pkg_share = get_package_share_directory('my_robot_arm')
    
    # 2. Find the URDF file we just created
    urdf_file = os.path.join(pkg_share, 'urdf', 'robot.urdf.xacro')

    # 3. Setup the Robot State Publisher (The "Brain" of the body)
    # It reads the URDF and publishes the robot structure
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': Command(['xacro ', urdf_file])}]
    )

    # 4. Setup the GUI Slider (To move joints manually)
    joint_state_publisher_gui = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        name='joint_state_publisher_gui'
    )

    # 5. Setup RViz (The Visualization Window)
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen'
    )

    # 6. Return the Launch Description
    return LaunchDescription([
        robot_state_publisher,
        joint_state_publisher_gui,
        rviz_node
    ])