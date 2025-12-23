# Chapter 2 Code Examples: Python ↔ ROS Bridge

This directory contains Python code examples demonstrating AI model integration with ROS 2 using rclpy.

## Examples

### Basic rclpy (Beginner)
1. `01_minimal_publisher.py` - Simple publisher node
2. `02_minimal_subscriber.py` - Simple subscriber node

### AI Integration (Intermediate)
3. `03_vision_model_node.py` - PyTorch vision model as ROS node
4. `04_policy_network_node.py` - RL policy network publishing actions
5. `05_sensor_to_tensor.py` - Utility: ROS messages → NumPy/PyTorch tensors
6. `06_complete_ai_loop.py` - Full perception-decision-control loop

## Prerequisites

### System Requirements
- ROS 2 Humble installed and sourced
- Python 3.10+
- CUDA (optional, for GPU inference)

### Python Dependencies

Install from `requirements.txt`:
```bash
pip install -r requirements.txt
```

Required packages:
- `rclpy` - ROS 2 Python client library
- `numpy` - Tensor operations
- `torch` - PyTorch for AI models

## Running Examples

### Basic Examples

```bash
# Terminal 1: Run publisher
python3 01_minimal_publisher.py

# Terminal 2: Run subscriber
python3 02_minimal_subscriber.py
```

### AI Integration Examples

```bash
# Ensure ROS 2 is sourced
source /opt/ros/humble/setup.bash

# Run vision model node (subscribes to camera, publishes detections)
python3 03_vision_model_node.py

# Run policy network node (subscribes to observations, publishes actions)
python3 04_policy_network_node.py

# Run complete AI loop
python3 06_complete_ai_loop.py
```

## AI Context

These examples show how to:
- **Deploy trained models** on robots using ROS 2
- **Convert ROS messages** to tensors for AI inference
- **Publish AI outputs** as motor commands
- **Handle timing** (inference frequency vs control frequency)

## Troubleshooting

### CUDA/ROS Conflicts
If you encounter CUDA library conflicts, use separate virtual environments:
```bash
python3 -m venv ros2_ai_env
source ros2_ai_env/bin/activate
pip install -r requirements.txt
```

### Import Errors
Ensure ROS 2 is sourced before running Python scripts:
```bash
source /opt/ros/humble/setup.bash
```

## Testing

Run pytest tests to validate examples:
```bash
pytest ../../tests/code-examples/ -v
```

## Next Steps

After mastering rclpy integration, proceed to Chapter 3 to understand robot structure (URDF) and kinematic constraints.
