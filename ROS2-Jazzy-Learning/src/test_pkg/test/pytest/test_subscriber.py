"""Unit tests for MinimalSubscriber."""

import os
import sys

import pytest

# Skip tests if rclpy isn't available
rclpy = pytest.importorskip('rclpy')

# Ensure package root is importable
root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
if root not in sys.path:
    sys.path.insert(0, root)


def test_minimal_subscriber_logs_message(monkeypatch):
    """Call listener_callback with a fake message and assert logger.info is called."""
    # import locally after sys.path change
    from test_pkg.minimal_subscriber import MinimalSubscriber
    from std_msgs.msg import String

    rclpy.init()
    node = None
    try:
        node = MinimalSubscriber()

        # capture logger.info calls
        calls = []

        class FakeLogger:
            def info(self, text):
                calls.append(text)

        monkeypatch.setattr(node, 'get_logger', lambda: FakeLogger())

        msg = String()
        msg.data = 'testing'

        # Call listener directly
        node.listener_callback(msg)

        assert len(calls) == 1
        assert 'I heard: "testing"' in calls[0]

    finally:
        if node is not None:
            try:
                node.destroy_node()
            except Exception:
                pass
        try:
            rclpy.shutdown()
        except Exception:
            pass
