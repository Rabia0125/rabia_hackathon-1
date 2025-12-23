# Chapter 3 Contract: Humanoid URDF - Understanding the Physical Body

**Chapter ID**: `chapter-3-urdf`
**File Path**: `docs/module-1/chapter-3-urdf.md`
**Estimated Reading Time**: 100 minutes
**Difficulty**: Intermediate
**Prerequisites**: Chapter 1, Chapter 2, basic XML understanding

---

## Learning Objectives (FR-023)

1. **Read and interpret** URDF files defining humanoid robot structure from an AI deployment perspective
2. **Identify** action space dimensions (DOFs) and observation sources (sensors) from URDF kinematic trees
3. **Extract** joint limits and kinematic constraints that affect AI policy feasibility
4. **Modify** URDF to add sensors (changing observation space) or effectors (changing action space)
5. **Relate** URDF structure to RL/control concepts (action spaces, forward/inverse kinematics, physics simulation)

---

## Required Sections

1. **Introduction** (200-300 words): URDF as blueprint of physical body that AI controls
2. **URDF Structure Overview** (400-500 words, FR-012): XML format, main elements (robot, link, joint), hierarchy
3. **Links: Body Segments** (350-450 words, FR-013): Link definition from AI perspective (rigid body segments AI indirectly controls)
4. **Joints: Degrees of Freedom** (500-600 words, FR-013): Joint types (revolute, prismatic, fixed), how joints map to action dimensions for RL policies
5. **Kinematic Trees for Physical AI** (450-550 words, FR-015): Parent-child hierarchy, forward kinematics (joint angles→end-effector pose), inverse kinematics (desired pose→joint angles)
6. **Annotated Humanoid Example** (600-700 words, FR-014): Complete biped/humanoid URDF with inline comments explaining AI relevance of each section
7. **Joint Limits and Policy Constraints** (400-500 words, FR-014): How joint limits constrain RL action outputs, importance for policy training
8. **Visual vs Collision Geometry** (350-450 words, FR-017): Visual meshes (what vision models see), collision meshes (physics for RL rewards/safety)
9. **Modifying URDF for AI Deployment** (500-600 words, FR-016): Add camera sensor (new observation source), add gripper (new action dimensions), adjust joint limits
10. **Parsing URDF Programmatically** (400-500 words): Python script to extract DOFs, joint limits, sensor locations for action/observation space design
11. **Summary** (200-250 words)
12. **Practice Exercises** (200-250 words): Analyze URDF for action space, modify URDF to add sensor, design observation space
13. **Further Reading** (100-150 words)

---

## Required Code Examples (FR-012 to FR-017)

| Example ID | File Path | Description | AI-Related |
|------------|-----------|-------------|------------|
| `simple-humanoid.urdf` | `chapter3/simple_humanoid.urdf` | Minimal biped URDF (torso + limbs) | No |
| `annotated-humanoid.urdf` | `chapter3/annotated_humanoid.urdf` | Same URDF with AI-focused comments | Yes |
| `urdf-parser.py` | `chapter3/urdf_parser.py` | Parse URDF and print structure | Yes |
| `action-space-extractor.py` | `chapter3/action_space_extractor.py` | Extract DOFs and joint limits for RL | Yes |

**All URDF files must**:
- Be valid XML (parseable by ROS 2 tools)
- Include at least torso + 2 legs + 2 arms (minimal humanoid)
- Inline comments explaining AI relevance (FR-014)
- Specify joint limits for all actuated joints

---

## Required Diagrams (FR-003, FR-015, FR-020)

1. **Humanoid Kinematic Tree**: Tree structure showing parent-child links with joint types and DOF counts annotated
2. **Action Space Mapping**: URDF joints → RL action vector dimensions (visual mapping)
3. **Visual vs Collision Meshes**: Side-by-side comparison showing difference and relevance to vision models vs physics

---

## Validation Checklist

- [ ] All 13 required sections present
- [ ] 5 learning objectives in frontmatter
- [ ] 2 URDF files (simple + annotated) valid and parseable (FR-014)
- [ ] 2 Python utilities for URDF analysis (FR-016)
- [ ] 3 diagrams with alt text (FR-015, FR-017, FR-020)
- [ ] Joint limits documented and explained (FR-014)
- [ ] Total word count: 3800-4800 words
- [ ] Estimated reading time: 100 minutes

---

## Success Criteria (SC-003)

**After completing this chapter, readers should be able to**:
- Analyze a humanoid URDF and correctly identify action space dimensions, observation sources, and kinematic constraints relevant to policy design with 85% accuracy
