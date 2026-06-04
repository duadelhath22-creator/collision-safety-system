import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class RadarSensorNode(Node):
    def __init__(self):
        super().__init__('radar_sensor')
        self.publisher_ = self.create_publisher(Float32, '/sensor/radar_dist', 10)
        self.timer_ = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info("Radar Sensor Node Started.")

    def timer_callback(self):
        msg = Float32()
        msg.data = random.uniform(0.1, 2.5)  # Simulate distance in meters
        self.publisher_.publish(msg)
        self.get_logger().info(f"Published Radar Distance: {msg.data:.2f} m")

def main(args=None):
    rclpy.init(args=args)
    node = RadarSensorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
