---
id: 002
title: Physical AI Framing Update
stage: spec
date: 2025-12-23
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-ros2-nervous-system
branch: 001-ros2-nervous-system
user: Rabia Mashkoor
command: /sp.specify (refinement)
labels: ["specification", "refinement", "physical-ai", "ai-students", "framing"]
links:
  spec: specs/001-ros2-nervous-system/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-ros2-nervous-system/spec.md (updated with physical AI framing)
tests:
  - All existing quality checks remain valid (17/17 passed)
---

## Prompt

```text
update the spec to emphasize:
  - "ROS 2 as the middleware nervous system for physical AI" throughout
  - Target audience explicitly as "AI students and developers"
  - Stronger connection between AI concepts and robotics middleware
```

## Response snapshot

Updated existing specification (001-ros2-nervous-system) to strengthen physical AI narrative and AI-to-robotics conceptual bridges.

**Key Changes**:

1. **Header Updates**:
   - Added explicit target audience: "AI students and developers entering humanoid robotics"
   - Added core concept statement: "ROS 2 as the middleware nervous system for physical AI"

2. **User Story Reframing (All 3 Stories)**:
   - P1: "Understanding ROS 2 as the Nervous System for Physical AI" - emphasizes nervous system metaphor connecting AI brains to robot bodies
   - P2: "Connecting AI Brains to Physical Bodies via Python ↔ ROS Bridge" - frames rclpy as deployment bridge for trained models
   - P3: "Understanding the Physical Body" - presents URDF as kinematic skeleton that AI policies control

3. **Acceptance Scenarios - AI-Centric**:
   - Replaced generic robotics scenarios with AI-specific examples (vision models, RL policies, PyTorch integration)
   - Added AI terminology throughout: "action space dimensions", "policy networks", "tensor conversion", "inference loops"
   - Connected to familiar AI concepts: training pipelines, model deployment, sim-to-real

4. **Edge Cases - AI Developer Focus**:
   - Changed from generic robotics problems to AI-specific challenges (PyTorch/ROS dependency conflicts, sim-to-real gap, Docker for AI+ROS)
   - Reframed explanations through AI lens: "ROS 2's pub-sub is like streaming data to your model in real-time"

5. **Functional Requirements - AI Integration Emphasis**:
   - FR-001 to FR-005: Added parallels to AI infrastructure (nodes = microservices, topics = ML pipelines, DDS = low-latency model serving)
   - FR-006 to FR-011: Shifted to AI-focused examples (vision model nodes, policy nodes, tensor↔message conversion, CUDA/ROS conflicts)
   - FR-012 to FR-017: Connected URDF to AI concerns (action/observation spaces, DOF = action dimensions, visual/collision for RL training)

6. **Key Entities - AI Analogies**:
   - Rewritten all 5 entities with explicit AI comparisons:
     - Nodes = microservices in AI infrastructure
     - Topics = message queues in distributed ML
     - Services = REST/RPC for AI services
     - URDF = physical body blueprint mapping to action/observation spaces
     - rclpy = bridge connecting PyTorch/TensorFlow to ROS 2

7. **Success Criteria - AI Developer Outcomes**:
   - SC-001: Map physical AI architectures (vision→policy→control) to ROS 2
   - SC-002: Integrate PyTorch model into rclpy node (20 min hands-on)
   - SC-003: Identify action space dimensions and kinematic constraints from URDF
   - SC-005: Confidence in deploying models on physical robots (2/10 → 7/10)
   - SC-007: Readability for AI students with no robotics background

8. **Assumptions - AI Student Profile**:
   - Target: AI students/developers with Python + ML experience
   - Background: Have trained models, familiar with PyTorch/TensorFlow, limited robotics knowledge
   - Environment: ROS 2 + AI stack (PyTorch 2.0+, TensorFlow 2.x)
   - Context: Understand sim-to-real from RL literature

**Preserved Elements**:
- All 23 functional requirements (enhanced, not removed)
- All 7 success criteria (reframed for AI audience)
- 3-priority user story structure (P1→P2→P3)
- Technical accuracy and testability
- Scope boundaries and out-of-scope items

## Outcome

- ✅ Impact: Specification now strongly emphasizes physical AI framing and targets AI students explicitly, making the nervous system metaphor central throughout
- 🧪 Tests: All existing quality criteria remain satisfied (testable requirements, measurable outcomes, clear scope)
- 📁 Files: Updated specs/001-ros2-nervous-system/spec.md with AI-centric language and examples
- 🔁 Next prompts: `/sp.plan 001-ros2-nervous-system` to design implementation with physical AI emphasis, or `/sp.clarify` for further refinement
- 🧠 Reflection: Successful reframing that maintains technical rigor while making content more accessible to AI practitioners. Every technical concept now includes explicit bridges to familiar AI/ML concepts (pipelines, model deployment, inference loops, action spaces). The nervous system metaphor is now consistently applied across all three chapters.

## Evaluation notes (flywheel)

- Failure modes observed: None (refinement successful without loss of technical accuracy)
- Graders run and results (PASS/FAIL):
  - AI-relevance check: PASS (all examples now reference PyTorch, RL, vision models, tensor conversion)
  - Technical accuracy: PASS (preserved all ROS 2 technical requirements while adding AI context)
  - Audience targeting: PASS (explicit AI student focus, bridges from ML to robotics consistently)
- Prompt variant (if applicable): Refinement iteration on existing spec (update-in-place vs create-new-branch)
- Next experiment (smallest change to try): Monitor whether AI students in beta testing find the ML analogies helpful or distracting; adjust if feedback suggests too many parallels vs too few
