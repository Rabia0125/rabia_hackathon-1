# Chapter 1 Contract: ROS 2 Foundations - The Nervous System for Physical AI

**Chapter ID**: `chapter-1-foundations`
**File Path**: `docs/module-1/chapter-1-foundations.md`
**Estimated Reading Time**: 90 minutes
**Difficulty**: Beginner
**Prerequisites**: Python basics, command-line familiarity

---

## Learning Objectives (MUST include 3-5 items, FR-023)

By the end of this chapter, learners will be able to:

1. **Explain** how ROS 2 functions as a nervous system connecting AI brains (models) to physical robot bodies (actuators)
2. **Distinguish** between topics (continuous data streams) and services (request-response) and choose appropriate patterns for physical AI scenarios
3. **Design** a node graph mapping AI components (vision, policy, control) to ROS 2 nodes with correct topic/service connections
4. **Analyze** existing ROS 2 systems using command-line tools (ros2 node, ros2 topic, ros2 service) to understand data flow
5. **Relate** ROS 2 concepts to familiar AI infrastructure (model serving, message queues, distributed pipelines)

---

## Required Sections (MUST be present)

### 1. Introduction (H2)
- **Word Count**: 200-300 words
- **Purpose**: Hook AI developers with relevance to their existing knowledge
- **Required Content**:
  - Why ROS 2 matters for physical AI (transition from simulation/cloud to embodied agents)
  - Nervous system metaphor introduction (biological neurons ↔ ROS 2 nodes/topics)
  - Preview of what learners will build by end of chapter
  - Connection to AI developer pain points: "You've trained a policy network—now how does it control a robot?"

### 2. The Robotic Nervous System Metaphor (H2)
- **Word Count**: 300-400 words
- **Purpose**: Establish core mental model before technical details
- **Required Content**:
  - Biological nervous system analogy: brain → spinal cord → muscles
  - Physical AI equivalent: AI models → ROS 2 middleware → robot actuators
  - Why distributed architecture matters (modularity, fault isolation, parallel processing)
  - Diagram REQUIRED (FR-003): Side-by-side comparison biological vs ROS 2 nervous systems
- **Diagram Spec**: `ai-nervous-system-metaphor.svg`
  - Left side: Biological (brain, neurons, synapses, muscles)
  - Right side: ROS 2 (perception node, topics, policy node, motor controller)
  - Alt text: "Comparison of biological nervous system with ROS 2 architecture for physical AI"

### 3. Nodes: Computational Units in the Nervous System (H2)
- **Word Count**: 400-500 words
- **Purpose**: Define fundamental building block with AI analogies
- **Required Content (FR-001)**:
  - Node definition: Computational process in ROS 2 graph
  - **AI Analogy**: Nodes as containerized model services (like ML microservices in K8s)
  - Types of nodes in physical AI: sensor nodes (data sources), AI model nodes (inference), controller nodes (actuation)
  - Node lifecycle basics (initialization, spin, shutdown)
  - Why modularity matters: swap vision model without touching policy network
- **Code Example REQUIRED (FR-005)**: `ros2-cli-basics.sh`
  - List all running nodes in a system
  - Get info about a specific node (subscribers, publishers)
  - Language: `bash`
  - Expected output shown inline
  - AI Context comment: "In a physical AI system, you'd see nodes like /camera_node, /vision_model, /policy_network"

### 4. Topics: Continuous Data Streams (H2)
- **Word Count**: 500-600 words
- **Purpose**: Explain pub-sub pattern with AI data pipeline parallels
- **Required Content (FR-002)**:
  - Topic definition: Named channel for publish-subscribe messaging
  - **AI Analogy**: Topics like Kafka streams or Redis pub-sub for training data distribution
  - When to use topics: High-frequency sensor data (camera frames, joint states), control commands (motor velocities)
  - Publish-subscribe pattern benefits: decoupling, 1-to-N communication, real-time streaming
  - Message types introduction (will detail in Chapter 2)
- **Diagram REQUIRED (FR-003)**: `ros2-topic-data-flow.svg`
  - Camera node → `/camera/image` topic → Vision model node → `/detections` topic → Policy network node
  - Show multiple subscribers on same topic (e.g., both policy and logging nodes subscribe to `/detections`)
  - Alt text: "Data flow diagram showing topics connecting camera sensor to AI vision model to policy network"
- **Code Example REQUIRED (FR-005)**: `ros2-topic-inspect.sh`
  - List all active topics
  - Echo messages from a topic (e.g., `/camera/image` metadata)
  - Get topic info (publishers, subscribers, message type)
  - AI Context: "Topics carry sensor observations to your AI model and carry model outputs to robot controllers"

### 5. Services: Request-Response for Discrete Operations (H2)
- **Word Count**: 350-450 words
- **Purpose**: Explain RPC pattern and when to use vs topics
- **Required Content (FR-002)**:
  - Service definition: Synchronous request-response communication
  - **AI Analogy**: Services like REST API calls or gRPC in ML infrastructure
  - When to use services: One-off computations (inverse kinematics, path planning, model parameter updates)
  - Comparison: Topics (continuous, async) vs Services (discrete, sync)
  - Example physical AI use case: Policy network publishes continuous actions via topic, but requests trajectory plan via service when needed
- **Code Example REQUIRED (FR-005)**: `ros2-service-inspect.sh`
  - List available services
  - Call a service with example request
  - AI Context: "Use services for heavyweight computations your AI might need occasionally, like 'plan path from A to B'"

### 6. DDS Middleware: The Real-Time Message Bus (H2)
- **Word Count**: 300-400 words
- **Purpose**: Explain infrastructure enabling low-latency communication (FR-004)
- **Required Content**:
  - DDS (Data Distribution Service) conceptual overview—NO deep dive
  - **AI Analogy**: DDS like gRPC or ZMQ for model serving, but optimized for real-time robotics constraints
  - Why ROS 2 uses DDS: Low latency (<10ms typical), discovery (nodes find each other automatically), QoS policies (reliability/latency trade-offs)
  - Relevance to physical AI: Fast perception-to-action loops required for reactive behaviors (analogous to biological neural transmission speeds)
- **Note**: Do NOT cover QoS configuration details (deferred to advanced modules)

### 7. Putting It Together: A Physical AI Pipeline Example (H2)
- **Word Count**: 400-500 words
- **Purpose**: Synthesize all concepts into concrete physical AI scenario
- **Required Content**:
  - Scenario: Humanoid robot waves when it sees a person
  - Component breakdown:
    - Camera node publishes images to `/camera/image` topic
    - Vision model node subscribes to `/camera/image`, publishes detections to `/person_detected` topic
    - Policy network node subscribes to `/person_detected`, publishes arm joint commands to `/arm/commands` topic
    - Motor controller node subscribes to `/arm/commands`, actuates arm motors
  - Walk through data flow step-by-step
  - Highlight: Each component is independent, testable, swappable
- **Diagram REQUIRED (FR-003)**: `physical-ai-pipeline-complete.svg`
  - Full node graph showing all 4 nodes and 3 topics
  - Data flow arrows clearly marked with topic names
  - Alt text: "Complete ROS 2 node graph for physical AI: camera, vision model, policy network, and motor controller connected via topics"

### 8. Hands-On: Exploring a Live System (H2)
- **Word Count**: 250-350 words
- **Purpose**: Guided activity using CLI tools from earlier examples
- **Required Content**:
  - Assumption: Learner has ROS 2 demo nodes running (turtlesim or equivalent)
  - Step-by-step: Use `ros2 node list`, `ros2 topic list`, `ros2 topic echo` to explore
  - Encourage experimentation: "Try echoing different topics—what data do you see?"
  - Connection to AI: "Imagine each topic is a data stream your AI model consumes or produces"

### 9. Summary (H2)
- **Word Count**: 200-250 words
- **Purpose**: Reinforce key concepts and bridge to next chapter
- **Required Content**:
  - Recap: ROS 2 as nervous system (nodes = neurons, topics = synapses)
  - Key takeaways: Nodes for computation, topics for continuous data, services for discrete operations, DDS for real-time infrastructure
  - Preview Chapter 2: "Now that you understand the nervous system architecture, we'll connect your Python AI code to it using rclpy"

### 10. Practice Exercises (H2)
- **Word Count**: 150-200 words (instructions)
- **Required Content**:
  - Exercise 1: Design a node graph for physical AI scenario (learner chooses: object detection, navigation, manipulation)
  - Exercise 2: Analyze existing ROS 2 system using CLI tools, document node graph
  - Exercise 3: Compare/contrast: When would you use topic vs service? Provide 3 examples
  - Estimated time: 30-40 minutes total
  - Solutions provided: Yes (in separate file)

### 11. Further Reading (H2)
- **Word Count**: 100-150 words
- **Required Content**:
  - Official ROS 2 documentation links (concepts, tutorials)
  - Research papers on DDS for robotics (optional, for depth)
  - Blog posts on physical AI architectures
  - Note: Links must be current and validated

---

## Required Diagrams (FR-003, FR-020)

| Diagram ID | File Path | Tool | Alt Text | Section |
|------------|-----------|------|----------|---------|
| `ai-nervous-system-metaphor` | `docs/assets/module-1/ai-nervous-system-metaphor.svg` | Excalidraw | "Comparison of biological nervous system (neuron, synapse, muscle) with ROS 2 system (node, topic, actuator)" | Section 2 |
| `ros2-topic-data-flow` | `docs/assets/module-1/ros2-topic-data-flow.svg` | Draw.io | "Data flow showing topics connecting camera sensor to vision model to policy network" | Section 4 |
| `physical-ai-pipeline-complete` | `docs/assets/module-1/physical-ai-pipeline-complete.svg` | Draw.io | "Complete node graph for physical AI: camera, vision model, policy network, motor controller with topics labeled" | Section 7 |

**All diagrams MUST include**:
- SVG format (scalable, accessible)
- Alt text (accessibility requirement)
- Source file in `docs/assets/module-1/source/` for future edits
- Consistent color palette: Blue (AI), Green (ROS 2), Orange (Hardware)

---

## Required Code Examples (FR-005)

| Example ID | File Path | Language | Category | Description | Section |
|------------|-----------|----------|----------|-------------|---------|
| `ros2-cli-basics` | `docs/code-examples/module-1/chapter1/ros2_cli_basics.sh` | bash | cli | List nodes, get node info | Section 3 |
| `ros2-topic-inspect` | `docs/code-examples/module-1/chapter1/ros2_topic_inspect.sh` | bash | cli | List topics, echo messages, get topic info | Section 4 |
| `ros2-service-inspect` | `docs/code-examples/module-1/chapter1/ros2_service_inspect.sh` | bash | cli | List services, call a service | Section 5 |

**All code examples MUST**:
- Be copy-paste ready (no placeholders)
- Include comments explaining each command
- Show expected output inline
- Have AI context comments relating to physical AI use cases
- Executable on ROS 2 Humble with default demos running

---

## Validation Checklist

Before marking Chapter 1 complete, verify:

- [ ] All 11 required sections present
- [ ] Word count within specified ranges per section (total ~3000-4000 words)
- [ ] 5 learning objectives listed in frontmatter (FR-023)
- [ ] Prerequisites explicitly stated (FR-022)
- [ ] 3 diagrams created with alt text (FR-020)
- [ ] 3 bash code examples present and runnable
- [ ] All technical terms defined on first use (FR-021)
- [ ] At least 3 AI analogies throughout chapter (bridging requirement)
- [ ] Practice exercises section with 3 exercises
- [ ] Solutions file created for exercises
- [ ] Further reading section with validated links
- [ ] Markdown linting passes (no broken links, valid syntax)
- [ ] Estimated reading time calculated and added to frontmatter

---

## Frontmatter Template

```markdown
---
title: "Chapter 1: ROS 2 Foundations - The Nervous System for Physical AI"
description: "Learn how ROS 2 functions as the middleware nervous system connecting AI brains to robot bodies through nodes, topics, and services"
keywords: [ros2, nodes, topics, services, dds, middleware, physical-ai, nervous-system, humanoid-robotics]
sidebar_position: 1
estimated_minutes: 90
difficulty: beginner
prerequisites: [python-basics, command-line]
learning_objectives:
  - "Explain how ROS 2 functions as a nervous system for physical AI"
  - "Distinguish between topics and services for different AI use cases"
  - "Design node graphs mapping AI components to ROS 2 architecture"
  - "Analyze ROS 2 systems using command-line tools"
  - "Relate ROS 2 to familiar AI infrastructure patterns"
rag_topics: [ros2-basics, nodes, topics, services, middleware, ai-deployment]
rag_audience: [ai-students, ml-engineers, python-developers]
---
```

---

## Dependencies

**Depends on**:
- Book introduction (assumes ROS 2 environment setup complete)
- No other chapters (Chapter 1 is entry point)

**Depended on by**:
- Chapter 2 (Python ↔ ROS Bridge) - builds on node/topic concepts
- Chapter 3 (Humanoid URDF) - references node graph design patterns

---

## Success Criteria (from spec SC-001)

**After completing this chapter, 90% of AI students should be able to**:
- Correctly map a physical AI architecture diagram (vision→policy→control) to ROS 2 primitives (nodes/topics/services)
- Tested via: Comprehension quiz with node graph design exercise

This contract defines the complete specification for Chapter 1 implementation.
