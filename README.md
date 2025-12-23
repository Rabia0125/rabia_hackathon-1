# Humanoid Robotics for AI Developers

An AI-driven technical book teaching AI students and developers how to deploy their models on physical humanoid robots using ROS 2 as the middleware nervous system.

## About This Book

This book bridges the gap between AI/ML development and physical robotics. If you're comfortable with Python, PyTorch, and training models, but unsure how to deploy them on physical robots—this book is for you.

**Core Concept**: ROS 2 as the nervous system connecting AI brains (your models) to robot bodies (sensors and actuators).

**Target Audience**: AI students and developers with Python/ML experience, no robotics background required.

## What's Inside

### Module 1: The Robotic Nervous System (ROS 2)

Learn how ROS 2 functions as the middleware nervous system for physical AI.

**Chapters**:
1. **ROS 2 Foundations** - Nodes, topics, services, and the nervous system metaphor
2. **Python ↔ ROS Bridge** - Deploy AI models using rclpy
3. **Humanoid URDF** - Understand robot structure and kinematic constraints

**Time**: ~6.5 hours | **Difficulty**: Beginner to Intermediate

## Quick Start

### Prerequisites

- **Node.js 18+** and npm ([download](https://nodejs.org/))
- **ROS 2 Humble** ([installation guide](https://docs.ros.org/en/humble/Installation.html))
- **Python 3.10+** with pip
- **Git** for version control

### Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/rabia_hackathon-1.git
cd rabia_hackathon-1

# Install Docusaurus dependencies
npm install

# Install Python development dependencies (for code examples)
pip install -r requirements-dev.txt

# Start the development server
npm start
```

The site will open at `http://localhost:3000` with live reload.

### Building for Production

```bash
# Build static site
npm run build

# Serve locally to test
npm run serve
```

### Deployment

Deploy to GitHub Pages:

```bash
# Configure your GitHub username in docusaurus.config.js first
npm run deploy
```

## Development

### Project Structure

```
rabia_hackathon-1/
├── docs/                        # Book content (Markdown)
│   ├── intro.md                 # Introduction
│   ├── module-1/                # Module 1: ROS 2
│   │   ├── index.md             # Module overview
│   │   ├── chapter-1-foundations.md
│   │   ├── chapter-2-python-bridge.md
│   │   └── chapter-3-urdf.md
│   ├── assets/module-1/         # Diagrams and images
│   └── code-examples/module-1/  # Runnable code examples
│
├── specs/001-ros2-nervous-system/  # Design documents
│   ├── spec.md                  # Feature specification
│   ├── plan.md                  # Implementation plan
│   ├── tasks.md                 # Task breakdown
│   ├── contracts/               # Chapter requirements
│   └── quickstart.md            # Setup guide
│
├── docusaurus.config.js         # Site configuration
├── sidebars.js                  # Navigation
└── package.json                 # Dependencies
```

### Available Scripts

- `npm start` - Start development server
- `npm run build` - Build for production
- `npm run serve` - Serve built site locally
- `npm run lint-md` - Lint Markdown files
- `pytest tests/` - Run code example tests

## Content Authoring

Each chapter follows a detailed specification contract:

1. **Chapter 1**: See `specs/001-ros2-nervous-system/contracts/chapter1-ros2-foundations.md`
2. **Chapter 2**: See `specs/001-ros2-nervous-system/contracts/chapter2-python-ros-bridge.md`
3. **Chapter 3**: See `specs/001-ros2-nervous-system/contracts/chapter3-humanoid-urdf.md`

All content must follow the **constitution principles** at `.specify/memory/constitution.md`:
- Spec-first content development
- Code examples must be runnable and tested
- Beginner-to-intermediate accessibility
- Clear AI-to-robotics concept bridging

## Testing

### Test Code Examples

```bash
# Run pytest on all code examples
pytest tests/code-examples/ -v

# Test specific chapter
pytest tests/code-examples/test_chapter2.py -v
```

### Validate Build

```bash
# Ensure Docusaurus builds without errors
npm run build

# Check for broken links
npm run lint-md
```

## Contributing

This book follows **Spec-Driven Development (SDD)** methodology:

1. All features start with specification (`/sp.specify`)
2. Planning phase designs implementation (`/sp.plan`)
3. Tasks generated from contracts (`/sp.tasks`)
4. Implementation follows task order (`/sp.implement`)

See `.specify/memory/constitution.md` for full governance model.

## License

[To be determined]

## Contact

**Author**: Rabia Mashkoor
**Repository**: https://github.com/YOUR_USERNAME/rabia_hackathon-1

---

**Ready to learn?** Visit the deployed site or run `npm start` to begin!
