"""Tests for the MinimalPublisher node."""

import os
import sys

import pytest

# Skip the whole module if rclpy isn't available in the test environment
rclpy = pytest.importorskip('rclpy')

# Ensure package root is on sys.path so we can import test_pkg when running pytest
# project root for imports is two levels up from this test file
root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
if root not in sys.path:
    sys.path.insert(0, root)


class FakePublisher:
    """Small fake publisher to capture published messages."""

    def __init__(self):
        self.published = []

    def publish(self, msg):
        # store a shallow copy of the message (String has simple fields)
        self.published.append(msg)


def test_minimal_publisher_publishes():
    """Verify node creation, timer publish behavior, counter increment, and message formatting."""
    rclpy.init()
    # import local package after sys.path manipulation to satisfy linters
    from test_pkg.minimal_publisher import MinimalPublisher
    node = None
    try:
        node = MinimalPublisher()

        # Verify node was created with the expected name and type
        assert isinstance(node, MinimalPublisher)
        # Node.get_name() returns the node name
        assert node.get_name() == 'minimal_publisher'

        # Basic sanity checks: publisher_ and timer exist
        assert hasattr(node, 'publisher_')
        assert hasattr(node, 'timer')

        # Verify the publisher is advertising on the expected topic name.
        # rclpy Publisher implementations expose the topic name under
        # different attribute names depending on version; try common ones.
        pub = node.publisher_
        topic_name = None
        for attr in ('topic', 'topic_name', 'get_topic_name'):
            if hasattr(pub, attr):
                val = getattr(pub, attr)
                try:
                    # callable getters
                    if callable(val):
                        topic_name = val()
                    else:
                        topic_name = val
                except Exception:
                    continue
                break
        assert topic_name == 'topic'

        # Replace the real ROS2 publisher with a fake one to capture publishes
        fake_pub = FakePublisher()
        node.publisher_ = fake_pub

        # First call: i starts at 0
        node.timer_callback()
        assert len(fake_pub.published) == 1
        # ensure the published message is the expected type and content
        from std_msgs.msg import String as StdString
        assert isinstance(fake_pub.published[0], StdString)
        assert fake_pub.published[0].data == 'Hello, world! 0'
        assert node.i == 1

        # Second call: i was incremented
        node.timer_callback()
        assert len(fake_pub.published) == 2
        assert isinstance(fake_pub.published[1], StdString)
        assert fake_pub.published[1].data == 'Hello, world! 1'
        assert node.i == 2

    finally:
        if node is not None:
            try:
                node.destroy_node()
            except Exception:
                # ignore cleanup errors
                pass
        try:
            rclpy.shutdown()
        except Exception:
            pass
