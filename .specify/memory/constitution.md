<!--
Sync Impact Report:
- Version change: N/A (initial ratification) → 1.0.0
- Modified principles: N/A (initial creation)
- Added sections: All sections (initial constitution)
- Removed sections: N/A
- Templates requiring updates:
  ✅ plan-template.md (Constitution Check section aligns with principles)
  ✅ spec-template.md (User Stories and Requirements align with documentation-first approach)
  ✅ tasks-template.md (Task structure supports modular implementation)
- Follow-up TODOs: None
-->

# AI-Driven Technical Book with RAG Chatbot Constitution

## Core Principles

### I. Spec-First Content Development

All book content and features MUST be specified before implementation. Every chapter, section, and code example begins as a specification document that defines:
- Learning objectives and target audience understanding level
- Required technical accuracy and consistency checks
- Code examples that must be runnable and tested
- Integration points between book content and RAG chatbot

**Rationale**: Documentation-driven development ensures content accuracy, consistency across chapters, and prevents scope creep. Specifications serve as contracts between content creators and technical implementation.

### II. Documentation Framework Standards

The project MUST use Docusaurus as the primary documentation framework. All content MUST be written in Markdown (.md) files following these constraints:
- Standard Markdown syntax with Docusaurus-specific extensions only when necessary
- Code blocks MUST specify language for syntax highlighting
- Architecture diagrams MUST include alt text and be version-controlled
- All cross-references MUST use relative paths for portability

**Rationale**: Docusaurus provides a proven, maintainable documentation platform with excellent GitHub Pages integration. Markdown ensures content portability and version control compatibility.

### III. Code Example Quality (NON-NEGOTIABLE)

Every code example in the book MUST be:
- Runnable without modification (copy-paste ready)
- Accompanied by clear explanation of what it does and why
- Tested automatically in CI/CD pipeline
- Properly scoped (minimal, focused examples over complex multi-file demonstrations)

**Rationale**: Technical books lose credibility when code examples fail to run. Automated testing of examples ensures long-term maintainability as dependencies evolve.

### IV. RAG Chatbot Accuracy Guarantee

The RAG chatbot MUST:
- Answer questions ONLY from indexed book content or user-selected text
- Return "I don't have information about this in the current book content" when queries fall outside the knowledge base
- Never hallucinate or infer information not present in source material
- Support both full-context queries and selection-based queries (highlighted text)

**Rationale**: RAG systems that hallucinate undermine user trust. Strict source attribution and clear scope boundaries are essential for educational content.

### V. Beginner-to-Intermediate Accessibility

All content MUST be written for developers with:
- Basic programming knowledge (variables, functions, control flow)
- Familiarity with command-line interfaces
- No assumed prior knowledge of AI/ML concepts
- Progressive complexity (fundamentals before advanced topics)

Technical jargon MUST be defined on first use. Complex concepts MUST be introduced with analogies before formal definitions.

**Rationale**: Educational content fails when it assumes knowledge the audience doesn't have. Clear progression and accessible explanations maximize learning outcomes.

### VI. Architecture and Implementation Transparency

Every technical decision (architecture, technology choice, implementation pattern) MUST be documented with:
- Options considered and trade-offs evaluated
- Rationale for selected approach
- Constraints and limitations
- When to use alternatives

**Rationale**: Teaching "how" without teaching "why" creates developers who can copy patterns but not adapt them. Decision transparency builds critical thinking skills.

## Technology Constraints

### Deployment and Infrastructure

- **Hosting**: GitHub Pages (static site generation)
- **Backend**: FastAPI for RAG API endpoints
- **AI SDKs**: OpenAI Agents SDK and ChatKit for agent orchestration
- **Databases**:
  - Neon Serverless Postgres (document metadata, user sessions, query logs)
  - Qdrant Cloud Free Tier (vector embeddings for RAG)
- **CI/CD**: GitHub Actions for automated testing and deployment

### Free Tier and Cost Constraints

All infrastructure MUST operate within free tier limits:
- Qdrant Cloud: 1GB storage, 100k vectors
- Neon Serverless Postgres: 0.5GB storage, 3GB data transfer
- GitHub Pages: Public repositories only
- OpenAI API: Usage must be optimized (caching, efficient embeddings)

Cost monitoring and usage alerts MUST be configured to prevent accidental overages.

**Rationale**: Educational projects must be reproducible by learners without financial barriers. Free tier constraints teach resource-conscious engineering.

## Development Workflow

### Content Development Lifecycle

1. **Specification Phase** (`/sp.specify`):
   - Define learning objectives and target audience
   - Outline chapter structure and key concepts
   - Identify required code examples and their test criteria

2. **Planning Phase** (`/sp.plan`):
   - Design content structure and information architecture
   - Plan RAG integration points (which sections should be queryable)
   - Define acceptance criteria for content quality

3. **Implementation Phase** (`/sp.implement`):
   - Write content following specification
   - Implement and test code examples
   - Generate embeddings for RAG system

4. **Validation Phase**:
   - Run automated tests on all code examples
   - Build Docusaurus site locally and verify rendering
   - Test RAG queries against new content
   - Peer review for technical accuracy

### Quality Gates

Every content commit MUST pass:
- ✅ Markdown linting (no broken links, valid syntax)
- ✅ Code example execution tests (all examples run successfully)
- ✅ Build verification (Docusaurus builds without errors)
- ✅ RAG indexing validation (new content successfully embedded)

### Testing Requirements

- **Unit tests**: Code examples in isolation
- **Integration tests**: RAG queries return correct content excerpts
- **End-to-end tests**: Full user journey from reading content to asking questions

## Governance

### Amendment Process

Constitution changes require:
1. Proposed amendment documented with rationale
2. Impact assessment on existing content and infrastructure
3. Approval from project maintainer
4. Migration plan for existing content if breaking changes introduced
5. Version bump following semantic versioning

### Compliance Verification

All pull requests MUST verify:
- Content follows accessibility principles (beginner-to-intermediate level)
- Code examples include tests
- RAG responses sourced from book content only
- Deployment constraints respected (free tier limits)

### Complexity Budget

Unjustified complexity violations MUST be challenged:
- Introducing new dependencies requires documented justification
- Architectural changes require ADR (Architecture Decision Record)
- Deviation from templates requires explicit rationale

**Version**: 1.0.0 | **Ratified**: 2025-12-23 | **Last Amended**: 2025-12-23
