cmake_minimum_required(VERSION 3.8)
project(my_robot_arm)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# Find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(urdf REQUIRED)
find_package(xacro REQUIRED)

# ---------------------------------------------------------
# THIS IS THE CRITICAL PART WE MISSED LAST TIME
# It tells ROS to copy the 'urdf' and 'launch' folders
# ---------------------------------------------------------
install(DIRECTORY urdf launch
  DESTINATION share/${PROJECT_NAME}
)

ament_package()