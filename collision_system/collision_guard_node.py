import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class CollisionGuardNode(Node):
    def __init__(self):
        super().__init__('collision_guard')
        self.subscriber_ = self.create_subscription(
            Float32, '/sensor/radar_dist', self.radar_callback, 10)
        self.get_logger().info("Collision Guard Node Started.")

    def radar_callback(self, msg):
        dist = msg.data
        if dist < 0.3:
            self.get_logger().fatal(f"🔴 EMERGENCY BRAKE! Obstacle too close: {dist:.2f} m")
        elif dist <= 1.0:
            self.get_logger().warn(f" 🚨 SLOW DOWN! Obstacle detected: {dist:.2f} m")
        else:
            self.get_logger().info(f"🟢 PATH CLEAR. Distance: {dist:.2f} m")

def main(args=None):
    rclpy.init(args=args)
    node = CollisionGuardNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
