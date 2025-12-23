---
title: "Chapter 2: Python ↔ ROS Bridge - Connecting AI Brains to Robot Bodies"
description: "Deploy PyTorch/TensorFlow models on robots using rclpy for sensor-to-AI-to-actuator data flow"
keywords: [rclpy, python, ros2, ai-integration, pytorch, tensorflow, physical-ai]
sidebar_position: 3
estimated_minutes: 120
difficulty: intermediate
prerequisites: [chapter-1-foundations, python, pytorch-or-tensorflow]
learning_objectives:
  - "Install and configure rclpy in AI development environments"
  - "Implement rclpy publisher and subscriber nodes"
  - "Integrate pre-trained AI models into ROS 2 nodes"
  - "Convert tensors↔messages for AI model integration"
  - "Debug common AI-ROS integration issues"
rag_topics: [rclpy, python-ros-bridge, ai-deployment, model-integration]
rag_audience: [ai-students, ml-engineers, python-developers]
---

# Chapter 2: Python ↔ ROS Bridge - Connecting AI Brains to Robot Bodies

:::info Chapter Status
**This chapter is awaiting content authoring**. Structure defined per specification contract at `specs/001-ros2-nervous-system/contracts/chapter2-python-ros-bridge.md`.
:::

## Content Structure (13 Sections)

1. **Introduction** (200-300 words)
2. **Setting Up rclpy in AI Environments** (400-500 words)
3. **Minimal Publisher Node** (350-450 words)
4. **Minimal Subscriber Node** (350-450 words)
5. **ROS 2 Message Types for AI** (450-550 words)
6. **Tensor ↔ Message Conversion** (500-600 words)
7. **Integrating Vision Models** (600-700 words)
8. **Integrating Policy Networks** (600-700 words)
9. **Complete Physical AI Loop** (500-600 words)
10. **Troubleshooting AI-ROS Integration** (450-550 words)
11. **Summary** (200-250 words)
12. **Practice Exercises** (200-250 words)
13. **Further Reading** (100-150 words)

## Required Code Examples (6)

1. `01_minimal_publisher.py` - Basic rclpy publisher
2. `02_minimal_subscriber.py` - Basic rclpy subscriber
3. `03_vision_model_node.py` - PyTorch vision model as ROS node
4. `04_policy_network_node.py` - RL policy publishing actions
5. `05_sensor_to_tensor.py` - Utility functions for conversion
6. `06_complete_ai_loop.py` - Full perception-decision-control

## Required Diagrams (3)

- `rclpy-architecture.svg` - Python → rclpy → ROS 2 → Hardware layers
- `ai-integration-data-flow.svg` - Camera→tensor→model→action→motor
- `timing-diagram.svg` - Inference vs control frequency

---

**Estimated Reading Time**: 120 minutes
**Next Chapter**: [Chapter 3: Humanoid URDF](./chapter-3-urdf) →
