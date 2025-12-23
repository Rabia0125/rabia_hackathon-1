# Quickstart: Setting Up Docusaurus for Module-1

**Date**: 2025-12-23
**Feature**: 001-ros2-nervous-system
**Phase**: 1 (Design & Contracts - Implementation Guide)

## Purpose

This quickstart guide provides step-by-step instructions for initializing a Docusaurus documentation site and implementing Module-1: The Robotic Nervous System (ROS 2) according to the planning specifications.

---

## Prerequisites

Before beginning, ensure you have:
- **Node.js 18+ and npm** installed ([download](https://nodejs.org/))
- **Git** installed and repository cloned
- **Python 3.10+** for code examples
- **ROS 2 Humble** installed (for testing code examples) - [installation guide](https://docs.ros.org/en/humble/Installation.html)
- **Text editor/IDE** (VS Code recommended with Markdown extensions)

---

## Step 1: Initialize Docusaurus

### 1.1 Create Docusaurus Project

From the repository root:

```bash
# Initialize Docusaurus with classic preset
npx create-docusaurus@latest . classic

# When prompted:
# - Site name: "AI-Driven Technical Book: Humanoid Robotics"
# - Template: "classic"
# - TypeScript: No (use JavaScript for simplicity)
```

### 1.2 Configure Docusaurus

Edit `docusaurus.config.js`:

```javascript
module.exports = {
  title: 'Humanoid Robotics for AI Developers',
  tagline: 'From AI Models to Physical Embodiment',
  url: 'https://YOUR_USERNAME.github.io',
  baseUrl: '/YOUR_REPO_NAME/',
  onBrokenLinks: 'throw',
  onBrokenMarkdownLinks: 'warn',
  favicon: 'img/favicon.ico',

  // GitHub Pages deployment config
  organizationName: 'YOUR_USERNAME',
  projectName: 'YOUR_REPO_NAME',
  deploymentBranch: 'gh-pages',

  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  presets: [
    [
      'classic',
      {
        docs: {
          sidebarPath: require.resolve('./sidebars.js'),
          editUrl: 'https://github.com/YOUR_USERNAME/YOUR_REPO_NAME/tree/main/',
        },
        theme: {
          customCss: require.resolve('./src/css/custom.css'),
        },
      },
    ],
  ],

  themeConfig: {
    navbar: {
      title: 'Humanoid Robotics',
      logo: {
        alt: 'Book Logo',
        src: 'img/logo.svg',
      },
      items: [
        {
          type: 'doc',
          docId: 'intro',
          position: 'left',
          label: 'Book',
        },
        {
          href: 'https://github.com/YOUR_USERNAME/YOUR_REPO_NAME',
          label: 'GitHub',
          position: 'right',
        },
      ],
    },
    footer: {
      style: 'dark',
      copyright: `Copyright © ${new Date().getFullYear()} Your Name. Built with Docusaurus.`,
    },
    prism: {
      theme: require('prism-react-renderer/themes/github'),
      darkTheme: require('prism-react-renderer/themes/dracula'),
      additionalLanguages: ['python', 'bash', 'xml'],
    },
  },
};
```

### 1.3 Configure Sidebar

Edit `sidebars.js`:

```javascript
module.exports = {
  tutorialSidebar: [
    {
      type: 'doc',
      id: 'intro',
      label: 'Introduction',
    },
    {
      type: 'category',
      label: 'Module 1: ROS 2 Nervous System',
      items: [
        'module-1/index',
        'module-1/chapter-1-foundations',
        'module-1/chapter-2-python-bridge',
        'module-1/chapter-3-urdf',
      ],
    },
    // Future modules will be added here
  ],
};
```

---

## Step 2: Create Directory Structure

### 2.1 Create Main Documentation Directories

```bash
# From repository root
mkdir -p docs/module-1
mkdir -p docs/assets/module-1/source
mkdir -p docs/code-examples/module-1/chapter1
mkdir -p docs/code-examples/module-1/chapter2
mkdir -p docs/code-examples/module-1/chapter3
```

### 2.2 Create Testing Directories

```bash
mkdir -p tests/code-examples
mkdir -p tests/markdown-lint
mkdir -p tests/link-checker
```

---

## Step 3: Create Initial Content Files

### 3.1 Create Introduction Page

Create `docs/intro.md`:

```markdown
---
title: Introduction
sidebar_position: 1
---

# Humanoid Robotics for AI Developers

Welcome to this comprehensive guide on building and deploying AI for humanoid robots. This book bridges the gap between AI/ML development and physical robotics, targeting AI students and developers entering the field of embodied AI.

## What You'll Learn

- **ROS 2 as the Nervous System**: Understand how ROS 2 connects AI brains to robot bodies
- **Python AI Integration**: Deploy PyTorch/TensorFlow models on physical robots
- **Humanoid Robot Structure**: Work with URDF descriptions and kinematic systems

## Who This Is For

- AI students and ML engineers with Python experience
- Developers familiar with model training but new to robotics
- Anyone interested in physical AI and embodied agents

## Prerequisites

- Python programming (functions, classes, basic libraries)
- Familiarity with ML frameworks (PyTorch or TensorFlow)
- Command-line comfort
- No robotics background required!

## How to Use This Book

Each module contains 3-4 chapters with:
- **Conceptual explanations** with AI analogies
- **Runnable code examples** (copy-paste ready)
- **Hands-on exercises** to reinforce learning
- **Visual diagrams** illustrating concepts

Start with Module 1 and progress sequentially for best results.

Let's begin! →
```

### 3.2 Create Module-1 Index

Create `docs/module-1/index.md`:

```markdown
---
title: "Module 1: The Robotic Nervous System (ROS 2)"
sidebar_position: 1
---

# Module 1: The Robotic Nervous System (ROS 2)

## Overview

This module teaches ROS 2 as the middleware nervous system for physical AI. Just as biological nervous systems connect brains to muscles, ROS 2 connects AI models to robot actuators.

**Target Audience**: AI students and developers with Python/ML experience, no robotics background required

**Estimated Time**: 6.5 hours

**Difficulty**: Beginner to Intermediate

## Learning Outcomes

By the end of this module, you will:

1. Understand how ROS 2 functions as the nervous system for physical AI
2. Design node graphs mapping AI components to ROS 2 architecture
3. Deploy Python AI models on robots using rclpy
4. Interpret and modify humanoid robot URDF descriptions

## Chapters

### Chapter 1: ROS 2 Foundations
Learn nodes, topics, services, and DDS middleware—the building blocks of the robotic nervous system.

**Time**: 90 minutes | **Difficulty**: Beginner

### Chapter 2: Python ↔ ROS Bridge
Connect your PyTorch/TensorFlow models to ROS 2 using rclpy for sensor-to-AI-to-actuator data flow.

**Time**: 120 minutes | **Difficulty**: Intermediate

### Chapter 3: Humanoid URDF
Understand robot structure definitions and how they relate to action/observation spaces for AI policies.

**Time**: 100 minutes | **Difficulty**: Intermediate

## Prerequisites

- Python basics (functions, classes)
- Familiarity with ML frameworks (PyTorch or TensorFlow)
- Command-line comfort
- ROS 2 Humble installed ([installation guide](https://docs.ros.org/en/humble/Installation.html))

Ready to start? Proceed to [Chapter 1: ROS 2 Foundations](./chapter-1-foundations.md) →
```

---

## Step 4: Set Up Testing Framework

### 4.1 Install Testing Dependencies

Create `requirements-dev.txt`:

```txt
# Testing
pytest>=7.4.0
pytest-cov>=4.1.0
pytest-ros2>=0.1.0

# Linting
markdownlint-cli2>=0.8.0
pylint>=2.17.0
black>=23.7.0

# Code examples
rclpy>=3.3.0  # ROS 2 Humble
numpy>=1.24.0
torch>=2.0.0
```

Install:

```bash
pip install -r requirements-dev.txt
```

### 4.2 Create pytest Configuration

Create `pytest.ini`:

```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --cov=docs/code-examples --cov-report=term-missing
```

### 4.3 Create Sample Test

Create `tests/code-examples/test_setup.py`:

```python
"""Test that testing framework is configured correctly."""

def test_pytest_works():
    """Verify pytest is functional."""
    assert True

def test_can_import_rclpy():
    """Verify ROS 2 Python client library is available."""
    try:
        import rclpy
        assert True
    except ImportError:
        pytest.skip("rclpy not installed (requires ROS 2)")
```

---

## Step 5: Set Up CI/CD

### 5.1 Create GitHub Actions Workflow

Create `.github/workflows/build-and-test.yml`:

```yaml
name: Build and Test

on:
  push:
    branches: [main, master]
  pull_request:
    branches: [main, master]

jobs:
  build-docs:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: 18
      - name: Install dependencies
        run: npm install
      - name: Build Docusaurus site
        run: npm run build
      - name: Upload build artifacts
        uses: actions/upload-artifact@v3
        with:
          name: docs-build
          path: build/

  test-examples:
    runs-on: ubuntu-22.04
    steps:
      - uses: actions/checkout@v3
      - name: Setup ROS 2 Humble
        uses: ros-tooling/setup-ros@v0.6
        with:
          required-ros-distributions: humble
      - name: Install Python dependencies
        run: pip install -r requirements-dev.txt
      - name: Run pytest
        run: pytest tests/ -v

  lint-markdown:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Lint Markdown files
        run: npx markdownlint-cli2 "docs/**/*.md"
```

---

## Step 6: Local Development

### 6.1 Start Development Server

```bash
npm start
```

This opens `http://localhost:3000` with live reload.

### 6.2 Build for Production

```bash
npm run build
```

Outputs to `build/` directory (ready for deployment).

### 6.3 Test Code Examples

```bash
pytest tests/code-examples/ -v
```

---

## Step 7: Implementation Order

### Phase 1: Chapter 1 (Foundations)
1. Create `docs/module-1/chapter-1-foundations.md` following `contracts/chapter1-ros2-foundations.md`
2. Create 3 bash code examples in `docs/code-examples/module-1/chapter1/`
3. Create 3 diagrams in `docs/assets/module-1/` (SVG format with alt text)
4. Write 3 practice exercises with solutions
5. Test markdown builds without errors: `npm run build`

### Phase 2: Chapter 2 (Python Bridge)
1. Create `docs/module-1/chapter-2-python-bridge.md` following `contracts/chapter2-python-ros-bridge.md`
2. Create 6 Python code examples in `docs/code-examples/module-1/chapter2/`
3. Create pytest tests for all 6 examples in `tests/code-examples/`
4. Run tests to verify all examples work: `pytest tests/ -v`
5. Create 3 diagrams for AI integration patterns

### Phase 3: Chapter 3 (URDF)
1. Create `docs/module-1/chapter-3-urdf.md` following `contracts/chapter3-humanoid-urdf.md`
2. Create 2 URDF files + 2 Python utilities in `docs/code-examples/module-1/chapter3/`
3. Validate URDF files parse correctly with ROS 2 tools
4. Create 3 diagrams showing kinematic trees and action spaces

### Phase 4: Final Validation
1. Run full test suite: `pytest tests/ -v`
2. Build Docusaurus: `npm run build`
3. Check all links: `npm run check-links` (if configured)
4. Review all 3 chapters for consistency and constitution compliance
5. Commit and push to trigger CI/CD

---

## Step 8: Deployment to GitHub Pages

### 8.1 Configure GitHub Repository

1. Go to repository Settings → Pages
2. Source: Deploy from a branch
3. Branch: `gh-pages` / `root`

### 8.2 Deploy

```bash
# Ensure docusaurus.config.js has correct organizationName and projectName
npm run deploy
```

This builds the site and pushes to `gh-pages` branch.

### 8.3 Verify Deployment

Visit `https://YOUR_USERNAME.github.io/YOUR_REPO_NAME/`

---

## Troubleshooting

### Issue: npm install fails
**Solution**: Ensure Node.js 18+ is installed. Run `node --version` to check.

### Issue: ROS 2 examples fail to import rclpy
**Solution**: Ensure ROS 2 Humble is installed and sourced:
```bash
source /opt/ros/humble/setup.bash
```

### Issue: Docusaurus build fails with "broken links"
**Solution**: Check all internal links use relative paths (`./chapter-2.md` not `/chapter-2.md`). Fix or set `onBrokenLinks: 'warn'` temporarily.

### Issue: Tests fail with "Module not found"
**Solution**: Install test dependencies: `pip install -r requirements-dev.txt`

---

## Next Steps

1. **Start implementing Chapter 1** using `contracts/chapter1-ros2-foundations.md` as specification
2. **Follow constitution principles**: All code examples must be runnable and tested
3. **Iterate**: Write section → Test → Review → Refine
4. **After Module-1 complete**: Run `/sp.tasks 001-ros2-nervous-system` to generate implementation task list

---

## Resources

- **Docusaurus Docs**: https://docusaurus.io/docs
- **ROS 2 Humble Docs**: https://docs.ros.org/en/humble/
- **Markdown Guide**: https://www.markdownguide.org/
- **Project Constitution**: `.specify/memory/constitution.md`
- **Planning Artifacts**: `specs/001-ros2-nervous-system/`

**Ready to build!** Follow the implementation order and refer to contracts for detailed requirements.
