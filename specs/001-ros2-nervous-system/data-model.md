# Data Model: Module-1 Structure

**Date**: 2025-12-23
**Feature**: 001-ros2-nervous-system
**Phase**: 1 (Design & Contracts)

## Purpose

Define the content structure, entities, and relationships for Module-1: The Robotic Nervous System (ROS 2). This data model describes how educational content is organized, chunked, and interrelated for effective learning and future RAG integration.

---

## Entity 1: Module

A module is a thematic collection of chapters focused on a specific aspect of humanoid robotics and physical AI.

### Attributes

| Attribute | Type | Required | Description | Example |
|-----------|------|----------|-------------|---------|
| `id` | string | Yes | Unique identifier | `module-1` |
| `number` | integer | Yes | Module sequence number | `1` |
| `title` | string | Yes | Full module title | `The Robotic Nervous System (ROS 2)` |
| `short_title` | string | Yes | Abbreviated title for navigation | `ROS 2 Nervous System` |
| `description` | string | Yes | 1-2 sentence overview | `Learn how ROS 2 functions as the middleware nervous system...` |
| `target_audience` | string[] | Yes | Primary audience tags | `["ai-students", "ml-engineers", "python-developers"]` |
| `prerequisites` | string[] | Yes | Required prior knowledge | `["python-basics", "command-line", "ml-fundamentals"]` |
| `difficulty` | enum | Yes | Learning level | `beginner | intermediate | advanced` |
| `estimated_hours` | float | Yes | Total time to complete | `6.5` |
| `chapters` | Chapter[] | Yes | Ordered list of chapters | `[Chapter 1, Chapter 2, Chapter 3]` |
| `learning_outcomes` | string[] | Yes | Module-level skills gained | `["Understand ROS 2 architecture", "Deploy AI models on robots"]` |
| `keywords` | string[] | Yes | SEO and RAG search terms | `["ros2", "physical-ai", "humanoid", "middleware"]` |

### Relationships

- **HAS MANY Chapters** (ordered sequence)
- **BELONGS TO Book** (Module-1 is part of larger book structure)
- **REFERENCED BY** RAG Index (future: module-level metadata for chatbot)

### Validation Rules

- `number` must be unique within book
- `chapters` must have at least 1 chapter
- `estimated_hours` = sum of chapter estimated times
- `difficulty` must be consistent with chapter difficulties (no beginner module with all advanced chapters)

---

## Entity 2: Chapter

A chapter is a self-contained learning unit covering one major concept or skill within a module.

### Attributes

| Attribute | Type | Required | Description | Example |
|-----------|------|----------|-------------|---------|
| `id` | string | Yes | Unique identifier | `chapter-1-foundations` |
| `number` | integer | Yes | Chapter sequence within module | `1` |
| `title` | string | Yes | Full chapter title | `ROS 2 Foundations: The Nervous System for Physical AI` |
| `short_title` | string | Yes | Navigation/TOC title | `ROS 2 Foundations` |
| `description` | string | Yes | What the chapter covers | `Understand ROS 2 nodes, topics, and services as neural pathways...` |
| `file_path` | string | Yes | Relative path to Markdown file | `docs/module-1/chapter-1-foundations.md` |
| `estimated_minutes` | integer | Yes | Reading + exercises time | `90` |
| `difficulty` | enum | Yes | Learning level | `beginner` |
| `prerequisites` | string[] | Yes | Required prior chapters/knowledge | `[]` (Chapter 1 has no prereqs) |
| `learning_objectives` | string[] | Yes | Specific outcomes (3-5 items) | `["Explain ROS 2 node architecture", "Design topic-based data flow"]` |
| `keywords` | string[] | Yes | Search and RAG terms | `["nodes", "topics", "services", "dds", "middleware"]` |
| `sections` | Section[] | Yes | Ordered content sections | `[Intro, Nodes, Topics, Services, Summary]` |
| `code_examples` | CodeExample[] | No | Runnable examples in chapter | `[{id: "cli-basics", path: "..."}, ...]` |
| `diagrams` | Diagram[] | No | Visualizations in chapter | `[{id: "node-graph", path: "...", alt: "..."}]` |
| `practice_exercises` | Exercise[] | No | Hands-on activities | `[{id: "design-node-graph", type: "design"}]` |

### Relationships

- **BELONGS TO Module** (parent module)
- **HAS MANY Sections** (ordered content blocks)
- **REFERENCES CodeExamples** (embedded runnable code)
- **REFERENCES Diagrams** (embedded visualizations)
- **HAS MANY Exercises** (practice activities)
- **DEPENDS ON** previous Chapters (prerequisite chain)

### Validation Rules

- `number` must be unique within module
- `file_path` must exist and be valid Markdown
- `learning_objectives` must have 3-5 items (FR-023 requirement)
- `sections` must include at least: Introduction, Summary
- Total word count: 1500-2500 words per chapter (maintain consistent depth)

---

## Entity 3: Section

A section is a semantic chunk within a chapter, corresponding to a single major topic or subtopic.

### Attributes

| Attribute | Type | Required | Description | Example |
|-----------|------|----------|-------------|---------|
| `id` | string | Yes | Anchor ID in HTML | `nodes-as-computational-units` |
| `heading_level` | integer | Yes | Markdown heading (H2=2, H3=3) | `2` |
| `title` | string | Yes | Section heading text | `Nodes as Computational Units` |
| `content_start_line` | integer | Yes | Line number in Markdown file | `45` |
| `content_end_line` | integer | Yes | Line number in Markdown file | `120` |
| `word_count` | integer | Yes | Approximate word count | `350` |
| `chunk_for_rag` | boolean | Yes | Include in RAG embeddings? | `true` |
| `code_examples` | string[] | No | IDs of code examples in section | `["ros2-cli-basics"]` |
| `diagrams` | string[] | No | IDs of diagrams in section | `["node-graph-diagram"]` |
| `related_sections` | string[] | No | Cross-references to other sections | `["chapter-2/rclpy-nodes"]` |

### Relationships

- **BELONGS TO Chapter** (parent chapter)
- **CONTAINS CodeExamples** (inline code blocks)
- **CONTAINS Diagrams** (inline images)
- **REFERENCES** other Sections (cross-links)

### Validation Rules

- `heading_level` = 2 for main sections, 3 for subsections (H2/H3 only for RAG chunking)
- `word_count` between 200-800 words (optimal RAG chunk size)
- `chunk_for_rag` = true unless summary/navigation sections
- `id` must be URL-safe (lowercase, hyphens, no spaces)

---

## Entity 4: CodeExample

A runnable code example demonstrating a specific concept or technique.

### Attributes

| Attribute | Type | Required | Description | Example |
|-----------|------|----------|-------------|---------|
| `id` | string | Yes | Unique identifier | `minimal-publisher` |
| `title` | string | Yes | Display name | `Minimal ROS 2 Publisher Node` |
| `file_path` | string | Yes | Path to code file | `docs/code-examples/module-1/chapter2/01_minimal_publisher.py` |
| `language` | enum | Yes | Programming language | `python | bash | xml | yaml` |
| `category` | enum | Yes | Example type | `cli | python-basics | ai-integration | urdf` |
| `difficulty` | enum | Yes | Complexity level | `beginner | intermediate | advanced` |
| `description` | string | Yes | What the example demonstrates | `Creates a basic ROS 2 node that publishes string messages...` |
| `dependencies` | string[] | Yes | Required packages | `["rclpy", "std_msgs"]` |
| `estimated_runtime_seconds` | integer | No | How long example runs | `10` |
| `ai_related` | boolean | Yes | Demonstrates AI integration? | `false` (basic example) |
| `test_file_path` | string | No | Path to pytest test | `tests/code-examples/test_minimal_publisher.py` |
| `related_concepts` | string[] | Yes | Keywords for discoverability | `["publishers", "topics", "rclpy-basics"]` |

### Relationships

- **REFERENCED BY Chapters** (embedded in chapter content)
- **REFERENCED BY Sections** (embedded in specific sections)
- **HAS ONE Test** (pytest validation file)
- **DEPENDS ON** other CodeExamples (learning progression)

### Validation Rules

- `file_path` must exist and be syntactically valid code
- `test_file_path` must exist and pass (Constitution Principle III - NON-NEGOTIABLE)
- Python examples must have docstrings explaining purpose
- `ai_related` = true if uses PyTorch, TensorFlow, NumPy for AI tasks
- All examples in Chapter 2+ must have corresponding tests

---

## Entity 5: Diagram

A visual representation of a concept, architecture, or data flow.

### Attributes

| Attribute | Type | Required | Description | Example |
|-----------|------|----------|-------------|---------|
| `id` | string | Yes | Unique identifier | `ros2-node-graph` |
| `title` | string | Yes | Display name | `ROS 2 Node Graph for Physical AI Pipeline` |
| `file_path` | string | Yes | Path to image file | `docs/assets/module-1/ros2-node-graph.svg` |
| `format` | enum | Yes | File format | `svg | png | jpg | mermaid` |
| `alt_text` | string | Yes | Accessibility description | `Data flow diagram showing camera node publishing...` |
| `caption` | string | No | Extended description | `Figure 1.2: This diagram illustrates...` |
| `source_file_path` | string | No | Editable source (optional) | `docs/assets/module-1/source/node-graph.drawio` |
| `tool` | enum | No | Creation tool | `drawio | excalidraw | mermaid | figma` |
| `width_px` | integer | No | Display width | `800` |
| `related_concepts` | string[] | Yes | Keywords | `["nodes", "topics", "data-flow", "ai-pipeline"]` |

### Relationships

- **REFERENCED BY Chapters** (embedded in chapter content)
- **REFERENCED BY Sections** (embedded in specific sections)
- **HAS ONE SourceFile** (editable original, optional)

### Validation Rules

- `alt_text` is REQUIRED (FR-020, accessibility)
- `alt_text` must describe content, not just "diagram" (e.g., BAD: "A diagram", GOOD: "Node graph showing...")
- `format` = svg preferred (scalable, accessible, version-control friendly)
- `file_path` must exist and render correctly
- File size < 500KB (performance constraint)

---

## Entity 6: Exercise

A practice activity for learners to apply concepts from the chapter.

### Attributes

| Attribute | Type | Required | Description | Example |
|-----------|------|----------|-------------|---------|
| `id` | string | Yes | Unique identifier | `design-physical-ai-node-graph` |
| `title` | string | Yes | Exercise name | `Design a Physical AI Node Graph` |
| `type` | enum | Yes | Activity type | `design | code | analyze | quiz` |
| `difficulty` | enum | Yes | Complexity level | `beginner | intermediate | advanced` |
| `description` | string | Yes | Instructions | `Given a humanoid robot with camera and arms, design...` |
| `estimated_minutes` | integer | Yes | Time to complete | `20` |
| `hints` | string[] | No | Guidance for learners | `["Start by identifying sensor nodes", "Consider..."]` |
| `solution_provided` | boolean | Yes | Is solution included? | `true` |
| `solution_file_path` | string | No | Path to solution (if provided) | `docs/exercises/module-1/solutions/exercise-1.md` |
| `ai_focused` | boolean | Yes | Requires AI knowledge? | `true` |

### Relationships

- **BELONGS TO Chapter** (practice activities within chapter)
- **HAS ONE Solution** (optional reference solution)

### Validation Rules

- At least 1 exercise per chapter (engagement requirement)
- `estimated_minutes` should total 20-40% of `chapter.estimated_minutes`
- `solution_provided` = true only if `solution_file_path` exists
- `type` = "quiz" should have 5-10 questions, other types more open-ended

---

## Content Hierarchy Visualization

```
Book: AI-Driven Technical Book on Humanoid Robotics
│
└── Module-1: The Robotic Nervous System (ROS 2)
    ├── Properties:
    │   ├── id: "module-1"
    │   ├── title: "The Robotic Nervous System (ROS 2)"
    │   ├── difficulty: intermediate
    │   ├── estimated_hours: 6.5
    │   └── target_audience: ["ai-students", "ml-engineers"]
    │
    ├── Chapter 1: ROS 2 Foundations
    │   ├── Properties:
    │   │   ├── id: "chapter-1-foundations"
    │   │   ├── file_path: "docs/module-1/chapter-1-foundations.md"
    │   │   ├── estimated_minutes: 90
    │   │   └── learning_objectives: [5 items]
    │   │
    │   ├── Sections:
    │   │   ├── Introduction (H2)
    │   │   ├── Nodes as Computational Units (H2)
    │   │   ├── Topics: Continuous Data Streams (H2)
    │   │   ├── Services: Request-Response Patterns (H2)
    │   │   └── Summary (H2)
    │   │
    │   ├── Code Examples:
    │   │   ├── ros2-cli-basics (bash)
    │   │   └── node-inspection (bash)
    │   │
    │   ├── Diagrams:
    │   │   ├── ros2-node-graph.svg
    │   │   └── ai-nervous-system-metaphor.svg
    │   │
    │   └── Exercises:
    │       └── design-node-graph (design task)
    │
    ├── Chapter 2: Python ↔ ROS Bridge
    │   ├── Properties: [...]
    │   ├── Sections: [6-8 sections]
    │   ├── Code Examples:
    │   │   ├── minimal-publisher (python, beginner)
    │   │   ├── minimal-subscriber (python, beginner)
    │   │   ├── vision-model-node (python, intermediate, AI)
    │   │   ├── policy-network-node (python, intermediate, AI)
    │   │   └── sensor-to-tensor (python, intermediate, AI)
    │   ├── Diagrams: [rclpy-architecture.svg, ...]
    │   └── Exercises: [3-4 exercises]
    │
    └── Chapter 3: Humanoid URDF
        ├── Properties: [...]
        ├── Sections: [5-7 sections]
        ├── Code Examples:
        │   ├── simple-humanoid.urdf (xml)
        │   ├── annotated-humanoid.urdf (xml)
        │   ├── urdf-parser (python)
        │   └── action-space-extractor (python, AI)
        ├── Diagrams: [humanoid-urdf-tree.svg, ...]
        └── Exercises: [2-3 exercises]
```

---

## Metadata for RAG Integration (Future)

### Embedding Strategy

Each **Section** (H2/H3 level) will be embedded as a separate vector for RAG retrieval:

```json
{
  "chunk_id": "module-1/chapter-1/nodes-as-computational-units",
  "chunk_type": "section",
  "module_id": "module-1",
  "chapter_id": "chapter-1-foundations",
  "section_id": "nodes-as-computational-units",
  "title": "Nodes as Computational Units",
  "content": "[section text content]",
  "word_count": 350,
  "keywords": ["nodes", "ros2", "ai-pipeline", "computational-units"],
  "related_chunks": ["chapter-2/rclpy-nodes", "chapter-1/topics"],
  "code_examples": ["ros2-cli-basics"],
  "diagrams": ["ros2-node-graph"],
  "target_audience": ["ai-students"],
  "difficulty": "beginner"
}
```

### Code Example Embeddings

Each **CodeExample** embedded separately for "show me code" queries:

```json
{
  "chunk_id": "code-example/minimal-publisher",
  "chunk_type": "code_example",
  "title": "Minimal ROS 2 Publisher Node",
  "language": "python",
  "category": "python-basics",
  "code": "[full code with comments]",
  "description": "Creates a basic ROS 2 node that publishes string messages...",
  "related_concepts": ["publishers", "topics", "rclpy-basics"],
  "difficulty": "beginner",
  "ai_related": false,
  "file_path": "docs/code-examples/module-1/chapter2/01_minimal_publisher.py"
}
```

---

## Summary

This data model defines 6 core entities for Module-1 educational content:

1. **Module**: Thematic collection of chapters
2. **Chapter**: Self-contained learning units
3. **Section**: Semantic chunks within chapters (RAG-ready)
4. **CodeExample**: Runnable demonstrations (tested, constitution-compliant)
5. **Diagram**: Visual explanations (accessible, version-controlled)
6. **Exercise**: Practice activities for learners

**Relationships** ensure content coherence, navigation, and future RAG integration. All entities include validation rules ensuring constitution compliance (testable code, accessible diagrams, progressive difficulty).

**Next Step**: Generate contracts specifying exact content requirements for each of the 3 chapters.
