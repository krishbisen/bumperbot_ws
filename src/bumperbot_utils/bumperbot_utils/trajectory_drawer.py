#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry, Path
from geometry_msgs.msg import PoseStamped


class TrajectoryDrawer(Node):
    def __init__(self):
        super().__init__('trajectory_drawer')
        
        # Declare parameter for odom topic (optional challenge)
        self.declare_parameter('odom_topic', '/bumperbot_controller/odom')
        odom_topic = self.get_parameter('odom_topic').value
        
        # Create subscriber to odometry topic
        self.odom_sub = self.create_subscription(
            Odometry,
            odom_topic,
            self.odom_callback,
            10
        )
        
        # Create publisher for trajectory
        self.traj_pub = self.create_publisher(
            Path,
            '/bumperbot_controller/trajectory',
            10
        )
        
        # Initialize path message
        self.path = Path()
        
        self.get_logger().info(f'Trajectory Drawer Node started, subscribing to {odom_topic}')
    
    def odom_callback(self, msg):
        # Create PoseStamped from Odometry
        pose_stamped = PoseStamped()
        pose_stamped.header = msg.header
        pose_stamped.pose = msg.pose.pose
        
        # Append to path
        self.path.poses.append(pose_stamped)
        1   
        # Update path header with current timestamp and frame
        self.path.header = msg.header
        
        # Publish the trajectory
        self.traj_pub.publish(self.path)


def main(args=None):
    rclpy.init(args=args)
    node = TrajectoryDrawer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()