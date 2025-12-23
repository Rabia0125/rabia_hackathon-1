"""
Test that the testing framework is configured correctly.

This is a minimal test to verify pytest works and ROS 2 Python
client library (rclpy) can be imported.
"""

import pytest


def test_pytest_works():
    """Verify pytest is functional."""
    assert True, "pytest is working"


def test_can_import_numpy():
    """Verify NumPy is available (required for tensor operations)."""
    try:
        import numpy as np
        assert np.__version__ is not None
    except ImportError:
        pytest.fail("numpy not installed - run: pip install numpy")


def test_can_import_rclpy():
    """Verify ROS 2 Python client library is available."""
    try:
        import rclpy
        assert True
    except ImportError:
        pytest.skip("rclpy not installed (requires ROS 2 Humble)")


def test_can_import_torch():
    """Verify PyTorch is available (required for AI integration examples)."""
    try:
        import torch
        assert torch.__version__ is not None
    except ImportError:
        pytest.skip("torch not installed - run: pip install torch")


# Additional tests will be added as code examples are implemented
# - test_minimal_publisher.py - Tests for basic publisher node
# - test_minimal_subscriber.py - Tests for basic subscriber node
# - test_vision_model_node.py - Tests for AI vision integration
# - test_policy_network_node.py - Tests for RL policy integration
# - test_urdf_parser.py - Tests for URDF parsing utilities
