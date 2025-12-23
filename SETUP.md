# Setup Instructions for Humanoid Robotics Book

This guide helps you complete the Docusaurus initialization and begin content authoring.

## Current Status

✅ **Completed Setup Tasks**:
- Directory structure created
- Configuration files generated (docusaurus.config.js, sidebars.js, package.json)
- Development dependencies defined (requirements-dev.txt, pytest.ini)
- .gitignore configured
- CI/CD workflow created (.github/workflows/build-and-test.yml)
- Foundational content created (intro.md, module-1/index.md)
- Chapter placeholder files created (3 chapters with structure)
- README files for code example directories

⚠️ **Manual Steps Required**:
You need to complete T001 manually since interactive npm commands cannot be run by the AI agent.

## Step 1: Install Docusaurus Dependencies

Run this command from the repository root:

```bash
npm install
```

This will install Docusaurus 3.x and all dependencies listed in package.json.

## Step 2: Verify Installation

Test that Docusaurus works:

```bash
# Start development server
npm start
```

This should open `http://localhost:3000` showing your book site with:
- Introduction page
- Module 1 overview
- 3 chapter placeholders

Press `Ctrl+C` to stop the server.

## Step 3: Build and Test

Verify the site builds correctly:

```bash
# Build for production
npm run build

# Should complete without errors and create build/ directory
```

## Next Steps: Content Authoring

Now that the technical foundation is ready, you can begin authoring content:

### Option A: Write Content Manually

Follow the detailed contracts for each chapter:

1. **Chapter 1**: `specs/001-ros2-nervous-system/contracts/chapter1-ros2-foundations.md`
   - 11 required sections with word counts
   - 3 diagrams to create (SVG with alt text)
   - 3 bash code examples

2. **Chapter 2**: `specs/001-ros2-nervous-system/contracts/chapter2-python-ros-bridge.md`
   - 13 required sections
   - 6 Python code examples (3 AI-focused)
   - 3 diagrams

3. **Chapter 3**: `specs/001-ros2-nervous-system/contracts/chapter3-humanoid-urdf.md`
   - 13 required sections
   - 2 URDF files + 2 Python utilities
   - 3 diagrams

### Option B: Continue with AI-Assisted Implementation

You can continue using `/sp.implement` for specific tasks or chapters. For example:

- Implement just Chapter 1 first (MVP)
- Generate code examples with AI assistance
- Create diagram specifications for manual design

### Implementation Order (Recommended)

Follow tasks.md sequentially:

1. **Chapter 1 (T012-T030)**: ROS 2 Foundations
   - Teach nervous system concepts
   - Create 3 bash CLI examples
   - Design 3 diagrams

2. **Chapter 2 (T031-T056)**: Python ↔ ROS Bridge
   - Write Python integration content
   - Implement 6 code examples
   - Create 3 AI integration diagrams

3. **Chapter 3 (T057-T079)**: Humanoid URDF
   - Write URDF structure content
   - Create 2 URDF files + 2 utilities
   - Design 3 kinematic diagrams

4. **Polish (T080-T094)**: Final validation
   - Cross-chapter consistency
   - Markdown linting
   - Build verification

## Testing as You Go

### Test Docusaurus Build

After adding/modifying content:
```bash
npm run build
```

### Test Code Examples

After creating Python examples:
```bash
pytest tests/code-examples/ -v
```

### Lint Markdown

```bash
npm run lint-md
```

## Deployment

When ready to publish:

1. Update `docusaurus.config.js` with your GitHub username
2. Deploy to GitHub Pages:
   ```bash
   npm run deploy
   ```

## Getting Help

- **Docusaurus Docs**: https://docusaurus.io/docs
- **ROS 2 Humble Docs**: https://docs.ros.org/en/humble/
- **Specification Contracts**: `specs/001-ros2-nervous-system/contracts/`
- **Task Breakdown**: `specs/001-ros2-nervous-system/tasks.md`

## Current File Structure

```
rabia_hackathon-1/
├── docs/
│   ├── intro.md ✅
│   ├── module-1/
│   │   ├── index.md ✅
│   │   ├── chapter-1-foundations.md ✅ (placeholder)
│   │   ├── chapter-2-python-bridge.md ✅ (placeholder)
│   │   └── chapter-3-urdf.md ✅ (placeholder)
│   ├── assets/module-1/ ✅ (empty, awaiting diagrams)
│   └── code-examples/module-1/ ✅ (awaiting implementation)
│
├── tests/code-examples/
│   └── test_setup.py ✅
│
├── .github/workflows/
│   └── build-and-test.yml ✅
│
├── docusaurus.config.js ✅
├── sidebars.js ✅
├── package.json ✅
├── requirements-dev.txt ✅
├── pytest.ini ✅
├── .gitignore ✅
└── README.md ✅
```

---

**Status**: MVP Setup Complete! Run `npm install` to finalize Docusaurus installation, then begin content authoring.
