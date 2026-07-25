
import rclpy
from rclpy.node import Node  # Corrected import path
from std_msgs.msg import String

class SimplePublisher(Node):
    def __init__(self):
        super().__init__("simple_publisher")

        # Create the publisher
        self.pub_ = self.create_publisher(String, "chatter", 10)

        self.counter_ = 0
        self.frequency_ = 1.0  # Frequency in Hz

        self.get_logger().info("Publishing at %f Hz" % self.frequency_)
        
        # Calculate period in seconds (1 / frequency)
        timer_period = 1.0 / self.frequency_
        
        # Corrected syntax: replaced '.' with ',' and used correct period
        self.timer_ = self.create_timer(timer_period, self.timer_callback)

    def timer_callback(self):
        msg = String()
        msg.data = "hello ROS2 - counter: %d" % self.counter_
        
        # Corrected method: .publish() instead of .publisher()
        self.pub_.publish(msg)
        self.counter_ += 1

def main(args=None):
    rclpy.init(args=args)
    simple_publisher = SimplePublisher()
    
    try:
        rclpy.spin(simple_publisher)
    except KeyboardInterrupt:
        pass
    finally:
        # Proper cleanup
        simple_publisher.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__': # Corrected string (removed extra space)
    main()


    
