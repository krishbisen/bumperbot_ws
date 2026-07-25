import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SimpleSubscriber(Node):
    def __init__(self):
        super().__init__("simple_subscriber")
        # Create a subscription to the 'chatter' topic
        self.sub_ = self.create_subscription(
            String, 
            "chatter", 
            self.msgCallback, 
            10
        )

    def msgCallback(self, msg):
        # Log the received message to the console
        self.get_logger().info("I heard: %s" % msg.data)


def main(args=None):
    rclpy.init(args=args)
    
    simple_subscriber = SimpleSubscriber()
    
    # Keep the node alive to listen for messages
    rclpy.spin(simple_subscriber)
    
    # Clean up
    simple_subscriber.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()