# Research: Module-1 Implementation

**Date**: 2025-12-23
**Feature**: 001-ros2-nervous-system
**Phase**: 0 (Research & Technology Decisions)

## Purpose

Resolve technical unknowns and document technology choices for implementing Module-1 as a Docusaurus-based documentation site with AI-focused ROS 2 educational content.

---

## Research Area 1: Docusaurus Setup and Configuration

### Decision: Docusaurus 3.x as Documentation Framework

**Rationale**:
- **Native Markdown/MDX support**: Aligns with constitution principle II (Markdown-based content)
- **Built-in search**: Algolia DocSearch integration supports findability without custom implementation
- **Versioning support**: Critical for future book editions and content updates
- **Component integration**: React/MDX enables custom components for interactive diagrams, code playgrounds (future RAG chatbot embedding)
- **GitHub Pages deployment**: One-command deployment via `docusaurus deploy` with built-in optimizations
- **Active ecosystem**: Large community, extensive plugin library, regular updates

**Alternatives Considered**:
1. **MkDocs Material**: Rejected - Python-based tooling less familiar to web developers, limited component extensibility for future chatbot
2. **GitBook**: Rejected - Closed-source, paid tiers for advanced features, vendor lock-in concerns
3. **VuePress**: Rejected - Smaller community than Docusaurus, Vue vs React preference for future React-based chatbot UI
4. **Nextra (Next.js)**: Rejected - More complex setup, overkill for documentation-first use case

**Best Practices**:
- Use classic preset for documentation-focused sites (vs docs + blog preset)
- Enable offline mode via PWA plugin for accessibility without network
- Configure sidebars.js with auto-generated structure from filesystem
- Use MDX sparingly (only when interactive components needed) to maintain Markdown portability

---

## Research Area 2: Code Example Management

### Decision: Separate `docs/code-examples/` Directory with Inline Documentation

**Rationale**:
- **Constitution Principle III compliance**: Code examples must be runnable without modification
- **Testing isolation**: pytest can validate examples independently of documentation build
- **Reusability**: Same example can be referenced from multiple chapters without duplication
- **Version control**: Code changes tracked separately from content changes, easier review

**Structure**:
```
docs/code-examples/module-1/
├── chapter1/
│   ├── README.md                    # Setup instructions for chapter 1 examples
│   ├── ros2_cli_examples.sh         # Bash script with ros2 CLI commands
│   └── node_inspection.sh           # Example: ros2 node info, topic list
├── chapter2/
│   ├── README.md
│   ├── 01_minimal_publisher.py      # Basic rclpy publisher node
│   ├── 02_minimal_subscriber.py     # Basic rclpy subscriber node
│   ├── 03_vision_model_node.py      # AI example: PyTorch vision model as ROS node
│   ├── 04_policy_network_node.py    # AI example: RL policy publishing actions
│   ├── 05_sensor_to_tensor.py       # Utility: ROS message → NumPy/PyTorch tensor
│   ├── requirements.txt             # Python dependencies (rclpy, torch, numpy)
│   └── tests/                       # pytest tests for all examples
│       ├── test_publisher.py
│       ├── test_subscriber.py
│       └── test_ai_integration.py
└── chapter3/
    ├── README.md
    ├── simple_humanoid.urdf         # Example: minimal biped URDF
    ├── annotated_humanoid.urdf      # Same URDF with inline AI-focused comments
    ├── urdf_parser.py               # Python script to parse and analyze URDF
    └── action_space_extractor.py    # Extract DOFs and joint limits for RL
```

**Best Practices**:
- Each example includes docstring explaining purpose, inputs/outputs, AI context
- `requirements.txt` specifies exact versions (rclpy, torch, numpy) for reproducibility
- Examples use consistent naming: `NN_descriptive_name.py` for ordering
- README in each chapter directory provides quickstart and troubleshooting
- Tests verify examples run without errors (SC-006 compliance)

---

## Research Area 3: Diagram and Visualization Strategy

### Decision: SVG + Mermaid for Diagrams

**Rationale**:
- **SVG for static architecture diagrams**: Vector graphics scale perfectly, accessible (alt text via `<title>`), version-control friendly (text-based)
- **Mermaid for simple flowcharts**: Markdown-native syntax (```` ```mermaid````), Docusaurus plugin support, easy maintenance
- **Draw.io/Excalidraw for complex diagrams**: Export as SVG with embedded metadata, editable source stored separately

**Diagram Requirements (from spec FR-020)**:
1. **ROS 2 Node Graph** (Chapter 1): Camera node → Vision model node → Policy network node → Motor controller node
   - Tool: Draw.io (complexity requires manual layout)
   - Alt text: "Data flow diagram showing physical AI pipeline: camera sensor publishes images to vision model, which publishes detections to policy network, which publishes motor commands to robot controller"

2. **AI Nervous System Metaphor** (Chapter 1): Biological neuron vs ROS 2 topic/node
   - Tool: Excalidraw (hand-drawn aesthetic for conceptual explanation)
   - Alt text: "Comparison of biological nervous system (neuron, synapse, signal) to ROS 2 nervous system (node, topic, message)"

3. **rclpy Architecture** (Chapter 2): Python code ↔ rclpy ↔ ROS 2 middleware ↔ Robot hardware
   - Tool: Mermaid (simple layer diagram)
   - Alt text: "Architecture layers: Python AI code at top, rclpy library below, ROS 2 DDS middleware, robot hardware at bottom"

4. **Humanoid URDF Kinematic Tree** (Chapter 3): Links and joints hierarchy with DOF annotations
   - Tool: Draw.io (tree structure with technical annotations)
   - Alt text: "Kinematic tree of humanoid robot showing torso as root, arms and legs as branches, with joint types and DOF counts annotated"

**Best Practices**:
- Store SVG files in `docs/assets/module-1/`
- Keep editable source files (`.drawio`, `.excalidraw`) in `docs/assets/module-1/source/`
- Use consistent color palette: blue for AI components, green for ROS 2 infrastructure, orange for robot hardware
- Include captions in Markdown below diagrams with figure numbers for referencing

---

## Research Area 4: Testing Strategy for Code Examples

### Decision: pytest + ROS 2 Test Environment

**Rationale**:
- **Constitution Principle III (NON-NEGOTIABLE)**: Code examples must be runnable and tested
- **Success Criterion SC-006**: All examples execute successfully in CI/CD
- **pytest familiarity**: AI developers (target audience) already know pytest from ML projects

**Test Structure**:
```python
# tests/code-examples/module1_chapter2_test.py

import pytest
import rclpy
from rclpy.node import Node

def test_minimal_publisher_imports():
    """Verify example code imports without errors"""
    from docs.code_examples.module_1.chapter2 import minimal_publisher
    assert hasattr(minimal_publisher, 'MinimalPublisher')

def test_minimal_publisher_initialization():
    """Verify node initializes correctly"""
    rclpy.init()
    from docs.code_examples.module_1.chapter2.minimal_publisher import MinimalPublisher
    node = MinimalPublisher()
    assert node.get_name() == 'minimal_publisher'
    node.destroy_node()
    rclpy.shutdown()

def test_vision_model_node_tensor_conversion():
    """Verify ROS Image message converts to PyTorch tensor"""
    from docs.code_examples.module_1.chapter2.sensor_to_tensor import image_msg_to_tensor
    from sensor_msgs.msg import Image
    import numpy as np

    # Create mock ROS Image message
    img_msg = Image()
    img_msg.height = 480
    img_msg.width = 640
    img_msg.encoding = 'rgb8'
    img_msg.data = np.random.randint(0, 255, (480, 640, 3), dtype=np.uint8).tobytes()

    # Convert to tensor
    tensor = image_msg_to_tensor(img_msg)
    assert tensor.shape == (3, 480, 640)  # PyTorch CHW format
```

**CI/CD Integration** (`.github/workflows/test-examples.yml`):
```yaml
name: Test Code Examples
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-22.04
    steps:
      - uses: actions/checkout@v3
      - name: Setup ROS 2 Humble
        uses: ros-tooling/setup-ros@v0.6
        with:
          required-ros-distributions: humble
      - name: Install Python dependencies
        run: pip install -r docs/code-examples/module-1/chapter2/requirements.txt
      - name: Run pytest
        run: pytest tests/code-examples/ -v
```

**Best Practices**:
- Test examples in CI before each deployment (gate for constitution principle III)
- Use Docker for reproducible test environments (ROS 2 Humble + Python 3.10)
- Mock hardware interfaces (cameras, motors) for unit tests
- Include smoke tests (imports work) and functional tests (node lifecycle, message conversion)

---

## Research Area 5: Markdown and Content Organization

### Decision: One Markdown File Per Chapter, Modular Sections

**Rationale**:
- **Single-file chapters**: Easier navigation, better TOC generation, simpler cross-references
- **Modular sections within chapters**: Clear H2 headings enable semantic chunking for RAG (future)
- **Consistent frontmatter**: YAML metadata for each chapter (title, description, keywords for SEO)

**Chapter Template Structure**:
```markdown
---
title: "Chapter 1: ROS 2 Foundations - The Nervous System for Physical AI"
description: "Learn how ROS 2 functions as the middleware nervous system connecting AI brains to robot bodies"
keywords: [ros2, physical ai, nodes, topics, services, middleware, humanoid robotics]
sidebar_position: 1
---

# Chapter 1: ROS 2 Foundations

## Learning Objectives
[3-5 concrete outcomes - FR-023 requirement]

## Prerequisites
[Required background knowledge - FR-022 requirement]

## Introduction
[Chapter overview, motivation, connection to physical AI]

## Section 1: Nodes as Computational Units
[Content with AI analogies]

### Subsection: Nodes in Physical AI Pipelines
[Detailed explanation with examples]

#### Code Example 1: Inspecting Running Nodes
```bash title="ros2_cli_examples.sh"
# ... code ...
```

## Section 2: Topics - Continuous Data Streams
[Content...]

## Section 3: Services - Request-Response Patterns
[Content...]

## Summary
[Key takeaways, connections to next chapter]

## Practice Exercises
[Hands-on activities for learners]

## Further Reading
[Links to ROS 2 docs, research papers]
```

**Best Practices**:
- Use Docusaurus admonitions for important notes:
  ```markdown
  :::tip For AI Developers
  Think of topics like Kafka streams or ZMQ pub-sub in distributed ML systems
  :::
  ```
- Include "Checkpoint" sections every 1000 words for self-assessment
- Use consistent terminology (define once, reuse exact term throughout)
- Link to code examples with relative paths: `[See example](../../code-examples/module-1/chapter1/node_inspection.sh)`

---

## Research Area 6: Accessibility and Beginner-Friendliness

### Decision: Progressive Disclosure + AI-to-Robotics Concept Bridging

**Rationale**:
- **Constitution Principle V**: Beginner-to-intermediate accessibility for AI students with no robotics background
- **Specification emphasis**: Bridge familiar AI concepts to unfamiliar robotics infrastructure

**Implementation Strategies**:

1. **Concept Bridging Pattern** (every technical term):
   ```markdown
   ### ROS 2 Topics

   A **topic** is a named channel for continuous data streams between nodes.

   **AI Analogy**: If you've used Kafka or Redis pub-sub for streaming training
   data to multiple workers, ROS 2 topics serve a similar purpose - but optimized
   for real-time sensor data and control commands in robotics.

   **Technical Definition**: Topics use the publish-subscribe pattern where...
   ```

2. **Progressive Complexity**:
   - **Chapter 1**: Conceptual only (no code), focus on mental models
   - **Chapter 2**: Simple code (minimal publisher/subscriber) before AI integration
   - **Chapter 3**: Advanced (URDF analysis) builds on previous chapters

3. **Visual Aids First**:
   - Introduce concepts with diagrams before text explanations
   - Use "Before/After" visuals (e.g., "Training in simulation → Deployment on robot")

4. **Jargon Management**:
   - Maintain glossary in `docs/glossary.md`
   - First use: **bold** with inline definition
   - Subsequent uses: regular text with optional link to glossary

**Accessibility Checklist** (per chapter):
- [ ] All diagrams have alt text (FR-020)
- [ ] Code examples include explanatory comments
- [ ] Technical terms defined on first use (FR-021)
- [ ] At least one AI analogy per major concept
- [ ] Estimated reading time included in frontmatter
- [ ] Prerequisite knowledge explicitly stated

---

## Research Area 7: Future RAG Integration Preparation

### Decision: Semantic Section Structure + Metadata Annotations

**Rationale**:
- **Constitution Principle IV**: RAG chatbot must answer from indexed book content
- **Planning phase responsibility**: Structure content for future RAG (implementation deferred)

**RAG-Ready Content Structure**:

1. **Semantic Chunking Boundaries**:
   - Each H2 section (## Section Title) becomes one RAG chunk
   - Chunks sized 300-800 words (optimal for embedding context)
   - Cross-references use explicit anchor links (#section-id)

2. **Metadata for Semantic Search**:
   ```markdown
   ---
   title: "Chapter 2: Python ↔ ROS Bridge"
   rag_topics: [rclpy, python, ai-integration, pytorch, tensorflow]
   rag_audience: [ai-students, ml-engineers]
   rag_prerequisites: [python, ros2-basics]
   rag_difficulty: intermediate
   ---
   ```

3. **Question-Answer Hints**:
   - Include "Common Questions" sections with explicit Q&A pairs
   - These become training data for RAG retrieval quality

4. **Code Example Metadata**:
   ```python
   """
   RAG_METADATA:
     title: Minimal ROS 2 Publisher Node
     category: python-basics
     related_concepts: [topics, publishers, rclpy]
     difficulty: beginner
   """
   ```

**Implementation Deferred**:
- Actual embedding generation (vector database population)
- Chatbot UI integration with Docusaurus
- Query processing and retrieval logic
- These will be handled in future module specifications

---

## Summary of Research Decisions

| Area | Decision | Rationale |
|------|----------|-----------|
| Documentation Framework | Docusaurus 3.x | React integration, versioning, GitHub Pages, community |
| Code Example Structure | Separate `docs/code-examples/` | Testing isolation, reusability, constitution compliance |
| Diagram Tools | SVG (Draw.io) + Mermaid | Accessibility, version control, Docusaurus support |
| Testing Strategy | pytest + ROS 2 CI | Constitution Principle III, target audience familiarity |
| Content Organization | Single-file chapters, modular sections | Navigation, RAG chunking, cross-references |
| Accessibility Approach | Progressive disclosure, AI analogies | Target audience (AI students), Principle V |
| RAG Preparation | Semantic structure, metadata annotations | Future chatbot integration, Principle IV |

**All NEEDS CLARIFICATION items from Technical Context resolved** - Ready for Phase 1 (Design & Contracts).
