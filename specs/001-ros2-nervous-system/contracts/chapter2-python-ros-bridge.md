# Chapter 2 Contract: Python ↔ ROS Bridge - Connecting AI Brains to Robot Bodies

**Chapter ID**: `chapter-2-python-bridge`
**File Path**: `docs/module-1/chapter-2-python-bridge.md`
**Estimated Reading Time**: 120 minutes
**Difficulty**: Intermediate
**Prerequisites**: Chapter 1, Python programming, basic PyTorch/TensorFlow

---

## Learning Objectives (FR-023)

1. **Install and configure** rclpy in Python AI development environments (conda/venv with PyTorch)
2. **Implement** rclpy publisher and subscriber nodes for sensor-to-AI and AI-to-actuator data flow
3. **Integrate** pre-trained AI models (vision, RL policies) into ROS 2 nodes with proper tensor↔message conversion
4. **Debug** common AI-ROS integration issues (CUDA conflicts, timing mismatches, multi-sensor synchronization)
5. **Deploy** a complete perception-decision-control loop using Python AI models and rclpy

---

## Required Sections

1. **Introduction** (200-300 words): Bridge from Chapter 1 concepts to Python implementation
2. **Setting Up rclpy in AI Environments** (400-500 words, FR-006): Conda/venv setup, dependency management, PyTorch/TensorFlow compatibility
3. **Minimal Publisher Node** (350-450 words, FR-007): Basic rclpy publisher, node lifecycle, message creation
4. **Minimal Subscriber Node** (350-450 words, FR-007): Basic rclpy subscriber, callbacks, message handling
5. **ROS 2 Message Types for AI** (450-550 words, FR-009): Common sensor messages (Image, LaserScan, JointState), how to access fields, structure
6. **Tensor ↔ Message Conversion** (500-600 words, FR-010): Image→tensor for vision models, JointState→observation vector for RL, action tensor→motor commands
7. **Integrating Vision Models** (600-700 words, FR-007): Wrap PyTorch vision model in rclpy node, subscribe to camera, publish detections
8. **Integrating Policy Networks** (600-700 words, FR-007): Wrap RL policy in rclpy node, subscribe to observations, publish actions
9. **Complete Physical AI Loop** (500-600 words, FR-007): Sense→infer→act pipeline with timing considerations
10. **Troubleshooting AI-ROS Integration** (450-550 words, FR-011): CUDA/ROS conflicts, model loading delays, inference frequency vs control frequency, multi-sensor sync
11. **Summary** (200-250 words)
12. **Practice Exercises** (200-250 words): Integrate custom model, optimize inference latency, add new sensor modality
13. **Further Reading** (100-150 words)

---

## Required Code Examples (FR-007, FR-008)

| Example ID | File Path | Description | AI-Related |
|------------|-----------|-------------|------------|
| `minimal-publisher` | `chapter2/01_minimal_publisher.py` | Basic rclpy publisher node | No |
| `minimal-subscriber` | `chapter2/02_minimal_subscriber.py` | Basic rclpy subscriber node | No |
| `vision-model-node` | `chapter2/03_vision_model_node.py` | PyTorch vision model as ROS node | Yes |
| `policy-network-node` | `chapter2/04_policy_network_node.py` | RL policy publishing actions | Yes |
| `sensor-to-tensor` | `chapter2/05_sensor_to_tensor.py` | Utility functions for conversion | Yes |
| `complete-ai-loop` | `chapter2/06_complete_ai_loop.py` | Full perception-decision-control | Yes |

**All examples must**:
- Include PyTorch/NumPy imports and model loading patterns (FR-008)
- Have docstrings explaining AI context
- Show tensor shape transformations explicitly
- Include error handling for common issues
- Have corresponding pytest tests in `tests/code-examples/`

---

## Required Diagrams (FR-003, FR-020)

1. **rclpy Architecture Layers**: Python AI code → rclpy → ROS 2 middleware → Robot hardware (Mermaid diagram)
2. **AI Integration Data Flow**: Camera → Image msg → Tensor conversion → PyTorch model → Action tensor → Motor command msg → Actuator
3. **Timing Diagram**: Show inference frequency (10Hz) vs control frequency (100Hz) mismatch and solution

---

## Validation Checklist

- [ ] All 13 required sections present
- [ ] 5 learning objectives in frontmatter
- [ ] 6 Python code examples (3 AI-focused) with tests (FR-007, FR-008)
- [ ] All examples tested with pytest (SC-006 requirement)
- [ ] Tensor conversion patterns demonstrated (FR-010)
- [ ] AI-specific troubleshooting documented (FR-011)
- [ ] 3 diagrams with alt text (FR-020)
- [ ] Total word count: 4500-5500 words
- [ ] Estimated reading time: 120 minutes

---

## Success Criteria (SC-002)

**After completing this chapter, AI developers should be able to**:
- Integrate a pre-trained PyTorch model into an rclpy node (subscribing to sensor topics, publishing control commands) in under 20 minutes without documentation
