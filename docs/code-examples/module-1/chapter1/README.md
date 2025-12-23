# Chapter 1 Code Examples: ROS 2 CLI Basics

This directory contains bash scripts demonstrating ROS 2 command-line tools for exploring live systems.

## Examples

### 1. `ros2_cli_basics.sh`
Basic node inspection commands:
- List all running nodes
- Get info about specific nodes
- View node publishers and subscribers

### 2. `ros2_topic_inspect.sh`
Topic exploration commands:
- List all active topics
- Echo messages from topics
- Get topic info (publishers, subscribers, message types)

### 3. `ros2_service_inspect.sh`
Service inspection commands:
- List available services
- Call services with example requests
- Get service type information

## Running Examples

### Prerequisites
- ROS 2 Humble installed and sourced
- ROS 2 demo nodes running (e.g., turtlesim)

### Setup

```bash
# Source ROS 2
source /opt/ros/humble/setup.bash

# Launch demo nodes (in separate terminal)
ros2 run turtlesim turtlesim_node

# Run examples
bash ros2_cli_basics.sh
bash ros2_topic_inspect.sh
bash ros2_service_inspect.sh
```

## AI Context

These commands are essential for understanding the ROS 2 nervous system:
- **Nodes** = AI model services (vision, policy, control)
- **Topics** = Data streams carrying sensor data and control commands
- **Services** = One-off computations (path planning, IK solving)

## Next Steps

After mastering these CLI tools, proceed to Chapter 2 to wrap your Python AI models in ROS 2 nodes.
