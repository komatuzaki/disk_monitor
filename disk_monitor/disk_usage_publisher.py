# SPDX-FileCopyrightText: 2026 komatuzaki
# SPDX-License-Identifier: BSD-3-Clause

import shutil

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class DiskUsagePublisher(Node):
    """ルートディレクトリのディスク使用率(%)を配信するノード."""

    def __init__(self):
        super().__init__('disk_usage_publisher')
        self.declare_parameter('target_path', '/')
        self.declare_parameter('warning_threshold', 80.0)
        self.declare_parameter('publish_period', 1.0)

        self.target_path = self.get_parameter('target_path').value
        self.warning_threshold = self.get_parameter('warning_threshold').value
        period = self.get_parameter('publish_period').value

        self.publisher_ = self.create_publisher(Float32, 'disk_usage', 10)
        self.timer = self.create_timer(period, self.publish_usage)

    def get_disk_usage_percent(self) -> float:
        usage = shutil.disk_usage(self.target_path)
        if usage.total == 0:
            return 0.0
        return round((usage.used / usage.total) * 100.0, 2)

    def publish_usage(self):
        percent = self.get_disk_usage_percent()
        msg = Float32()
        msg.data = float(percent)
        self.publisher_.publish(msg)
        if percent >= self.warning_threshold:
            self.get_logger().warning(
                f'High disk usage on {self.target_path}: {percent:.2f}%'
            )
        else:
            self.get_logger().info(
                f'Disk usage on {self.target_path}: {percent:.2f}%'
            )


def main(args=None):
    rclpy.init(args=args)
    node = DiskUsagePublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
