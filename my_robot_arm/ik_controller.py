import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
import math
import threading

class StrictIKController(Node):
    def __init__(self):
        super().__init__('strict_ik_controller')
        self.publisher_ = self.create_publisher(JointState, 'joint_states', 10)
        
        # Robot Dimensions
        self.link2_length = 0.24 # z-axix
        self.tolerance = 0.01
        self.current_angle = 0.0 

        # Timer to keep holding the position
        self.timer = self.create_timer(0.1, self.publish_current_state)

        self.get_logger().info("STRICT IK Controller Started!")

    def publish_current_state(self):
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = ['joint1']
        msg.position = [self.current_angle]
        self.publisher_.publish(msg)

    def update_target(self, target_x, target_z):
        # 1. Check Distance (Safety)
        distance = math.sqrt(target_x**2 + target_z**2)
        if abs(distance - self.link2_length) > self.tolerance:
            self.get_logger().error(f"IK FAILED. Target distance {distance:.2f}m != {self.link2_length}m")
            return

        # 2. Calculate Math Angle
        math_theta = math.atan2(target_z, target_x)
        
        # 3. TRANSLATE TO ROBOT ANGLE (The Fix!)
        # Robot 0 is Up (Z), Robot 90 is Forward (X)
        # Formula: Robot = 90 degrees - Math Angle
        robot_theta = (math.pi / 2.0) - math_theta
        
        self.current_angle = robot_theta
        self.get_logger().info(f"Target: ({target_x}, {target_z}) -> Robot Angle: {math.degrees(robot_theta):.2f}°")

def input_thread(node):
    while rclpy.ok():
        try:
            print("\n--- Enter Target (X, Z) ---")
            x = float(input("X: "))
            z = float(input("Z: "))
            node.update_target(x, z)
        except ValueError:
            print("Invalid number.")

def main(args=None):
    rclpy.init(args=args)
    node = StrictIKController()
    thread = threading.Thread(target=input_thread, args=(node,), daemon=True)
    thread.start()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()