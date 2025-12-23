# Chapter 3 Code Examples: Humanoid URDF

This directory contains URDF files and Python utilities for understanding and analyzing humanoid robot structure.

## Examples

### URDF Files
1. `simple_humanoid.urdf` - Minimal biped URDF (torso + limbs)
2. `annotated_humanoid.urdf` - Same URDF with AI-focused inline comments

### Python Utilities
3. `urdf_parser.py` - Parse URDF and print kinematic structure
4. `action_space_extractor.py` - Extract DOFs and joint limits for RL policy design

## Prerequisites

### System Requirements
- ROS 2 Humble installed
- Python 3.10+
- URDF visualization tools (optional): RViz2

### Python Dependencies

```bash
pip install numpy
# rclpy already installed from chapter 2
```

## Running Examples

### Validate URDF Files

```bash
# Check URDF is valid XML
check_urdf simple_humanoid.urdf

# Visualize in RViz (optional)
ros2 launch urdf_tutorial display.launch.py model:=simple_humanoid.urdf
```

### Parse URDF Structure

```bash
# Parse and print kinematic tree
python3 urdf_parser.py simple_humanoid.urdf

# Extract action space for RL
python3 action_space_extractor.py simple_humanoid.urdf
```

## AI Context

URDF defines:
- **Links** = Rigid body segments (bones) your AI controls
- **Joints** = Degrees of freedom (DOFs) = Action dimensions for RL policies
- **Joint limits** = Constraints on policy outputs (angle ranges, velocity limits)

### Action Space Design

When designing RL policies for humanoid robots:

1. **Identify DOFs**: Count revolute and prismatic joints
2. **Extract joint limits**: These constrain continuous action outputs
3. **Map to action vector**: Each actuated joint = one action dimension

Example:
```
Humanoid with:
- 2 arm joints (shoulder, elbow) = 2 action dimensions
- 2 leg joints (hip, knee) = 2 action dimensions
Total action space: 4D continuous vector
```

## Modifying URDF

Common modifications for AI deployment:

### Add Camera Sensor
Changes observation space—your vision model subscribes to `/camera/image`

### Add Gripper End-Effector
Changes action space—additional DOF for gripper control

### Adjust Joint Limits
Affects policy feasibility—ensure training matches robot capabilities

## Next Steps

After understanding URDF structure, you can:
- Design action/observation spaces for RL policies
- Understand kinematic constraints affecting policy training
- Customize humanoid platforms for specific AI tasks

## Resources

- **URDF Specification**: http://wiki.ros.org/urdf/XML
- **ROS 2 URDF Tutorial**: https://docs.ros.org/en/humble/Tutorials/Intermediate/URDF/URDF-Main.html
