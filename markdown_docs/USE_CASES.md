# MCP Gateway - Use Cases & Workflows

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                     AI Assistant (Claude/Copilot)               │
│  "Extract text from this PDF and create a project issue"       │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                    MCP Gateway (Port 8080)                      │
│              Routes requests to appropriate services            │
└─────────────────────────────────────────────────────────────────┘
         ↓                    ↓                        ↓
    /mcp/pdf/*          /mcp/plane/*           /mcp/bookstack/*
         ↓                    ↓                        ↓
┌──────────────┐    ┌──────────────────┐    ┌──────────────────┐
│ PDF MCP      │    │  Plane MCP       │    │ BookStack MCP    │
│ (Port 9001)  │    │  (Port 9002)     │    │ (Port 9003)      │
│              │    │                  │    │                  │
│ • Extract    │    │ • Issues         │    │ • Pages          │
│ • OCR        │    │ • Projects       │    │ • Books          │
│ • Batch      │    │ • Comments       │    │ • Search         │
│ • Images     │    │ • Workflows      │    │ • Export         │
└──────────────┘    └──────────────────┘    └──────────────────┘
```

---

## Use Case 1: AI Agent Team Coordination

### Scenario: Meeting Minutes Processing
**Goal**: Extract action items from meeting PDF and create trackable tasks

```
┌─────────────────────────────────────────────────────────────────┐
│ Step 1: AI receives meeting_notes.pdf                          │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│ Step 2: AI calls Gateway → PDF MCP Server                      │
│ POST /mcp/pdf/upload                                            │
│ Result: Extracted text with action items                       │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│ Step 3: AI analyzes text, identifies 5 action items            │
│ "Fix login bug", "Update API docs", "Review PR #123"...        │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│ Step 4: AI calls Gateway → Plane MCP Server (loop 5x)          │
│ POST /mcp/plane/issues/create                                   │
│ Result: 5 issues created with proper priority & assignees      │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│ Step 5: AI calls Gateway → BookStack MCP Server                │
│ POST /mcp/bookstack/pages/create                                │
│ Result: Meeting minutes page with links to all issues          │
└─────────────────────────────────────────────────────────────────┘
```

**Benefit**: Human uploads PDF → AI coordinates 3 services → Complete workflow automation

---

## Use Case 2: Document Processing Pipeline

### Scenario: Contract Review & Knowledge Base
**Goal**: Extract contract terms and create searchable documentation

```
                    ┌─────────────────────┐
                    │  Legal Contract PDF │
                    │  (50 pages, scanned)│
                    └──────────┬──────────┘
                               ↓
                    ┌──────────────────────┐
                    │  PDF MCP Server      │
                    │  • OCR extraction    │
                    │  • Image extraction  │
                    │  • Metadata parsing  │
                    └──────────┬───────────┘
                               ↓
         ┌─────────────────────┴─────────────────────┐
         ↓                                           ↓
┌────────────────────┐                    ┌────────────────────┐
│ Plane MCP Server   │                    │ BookStack MCP      │
│                    │                    │                    │
│ Create Issues:     │                    │ Create Pages:      │
│ • Contract renewal │                    │ • Contract summary │
│ • Payment terms    │                    │ • Key clauses      │
│ • Compliance       │                    │ • Risk analysis    │
│   review needed    │                    │ • Term definitions │
└────────────────────┘                    └────────────────────┘
         ↓                                           ↓
    Track Actions                            Searchable KB
```

**Workflow**:
1. Upload contract PDF → OCR extraction (handles scanned docs)
2. AI analyzes terms → Creates compliance tasks in Plane
3. AI summarizes → Creates documentation in BookStack
4. Cross-reference: BookStack page links to Plane issues

**Benefit**: 50-page contract → Automated extraction, task creation, knowledge base in minutes

---

## Use Case 3: Knowledge Management System

### Scenario: Technical Documentation Consolidation
**Goal**: Build searchable wiki from scattered PDF reports

```
┌─────────────────────────────────────────────────────────────────┐
│  Input: Multiple PDF Reports (quarterly, technical, research)   │
│  • Q1_Report.pdf   • Architecture.pdf   • Research_2025.pdf     │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│  PDF MCP Server: Batch Processing                               │
│  POST /mcp/pdf/batch                                             │
│  • Extract text from all PDFs                                   │
│  • Preserve structure (headings, lists)                         │
│  • Extract diagrams/images                                      │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│  AI Processing: Structure Analysis                              │
│  • Identify document types                                      │
│  • Extract key sections                                         │
│  • Generate cross-references                                    │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│  BookStack MCP Server: Wiki Creation                            │
│  1. Create "Quarterly Reports" book                             │
│  2. Create chapters for Q1, Q2, Q3, Q4                          │
│  3. Create pages from each PDF                                  │
│  4. Add cross-reference links                                   │
│  5. Tag pages for search                                        │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│  Result: Searchable Wiki                                        │
│  • Full-text search across all reports                          │
│  • Organized by topic/timeline                                  │
│  • Clickable cross-references                                   │
│  • Export back to PDF/Markdown                                  │
└─────────────────────────────────────────────────────────────────┘
```

**Features**:
- Batch process 10+ PDFs at once
- Automatic organization (books → chapters → pages)
- Searchable content
- Bi-directional export (PDF ↔ Markdown)

---

## Use Case 4: Project Management Automation

### Scenario: Sprint Planning from Product Requirements
**Goal**: Convert PRD document into actionable sprint tasks

```
                    ┌─────────────────────┐
                    │  Product_PRD.pdf    │
                    │  • 15 features      │
                    │  • 40 user stories  │
                    │  • Mockups included │
                    └──────────┬──────────┘
                               ↓
                    ┌──────────────────────┐
                    │  PDF MCP Server      │
                    │  • Extract features  │
                    │  • Extract stories   │
                    │  • Extract images    │
                    └──────────┬───────────┘
                               ↓
                    ┌──────────────────────┐
                    │  AI Analysis         │
                    │  • Categorize by     │
                    │    complexity        │
                    │  • Identify deps     │
                    │  • Suggest priority  │
                    └──────────┬───────────┘
                               ↓
         ┌─────────────────────┴─────────────────────┐
         ↓                                           ↓
┌────────────────────┐                    ┌────────────────────┐
│ Plane MCP Server   │                    │ BookStack MCP      │
│                    │                    │                    │
│ Create Sprint:     │                    │ Document Sprint:   │
│ • 15 issues        │                    │ • Sprint goals     │
│ • Priority set     │                    │ • Feature specs    │
│ • Assignees        │                    │ • Architecture     │
│ • Story points     │                    │ • Mockups embedded │
│ • Dependencies     │                    │ • Links to issues  │
│ • Labels           │                    │                    │
└────────────────────┘                    └────────────────────┘
         ↓                                           ↓
    Track Progress                          Reference Docs
```

**AI-Driven Workflow**:
1. Extract: PDF → structured data (features, stories, images)
2. Analyze: AI categorizes by complexity, suggests priorities
3. Create: Auto-generate 15 issues in Plane with:
   - Proper titles and descriptions
   - Priority labels (high/medium/low)
   - Story point estimates
   - Dependency links
4. Document: Create sprint documentation in BookStack
5. Link: Cross-reference between issues and docs

**Time Saved**: 2 hours of manual data entry → 2 minutes automated

---

## Use Case 5: Cross-Service Search & Retrieval

### Scenario: Finding Information Across Systems
**Goal**: Search for "authentication bug" across all systems

```
┌─────────────────────────────────────────────────────────────────┐
│  AI Query: "Find all information about authentication bug"      │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│  Gateway orchestrates parallel searches across 3 services:      │
└─────────────────────────────────────────────────────────────────┘
         ↓                    ↓                        ↓
         ↓                    ↓                        ↓
┌──────────────┐    ┌──────────────────┐    ┌──────────────────┐
│ BookStack    │    │  Plane           │    │ PDF Archive      │
│ Search       │    │  Search          │    │ Search           │
│              │    │                  │    │                  │
│ Found:       │    │ Found:           │    │ Found:           │
│ • 3 pages    │    │ • 5 open issues  │    │ • 2 reports      │
│ • 2 in       │    │ • 3 closed       │    │ • 1 audit doc    │
│   "Security" │    │ • 2 in sprint    │    │                  │
│   book       │    │                  │    │                  │
└──────────────┘    └──────────────────┘    └──────────────────┘
         ↓                    ↓                        ↓
         └────────────────────┴────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│  AI consolidates results:                                       │
│  • Timeline: Bug first mentioned in Q3_Audit.pdf (July 2025)   │
│  • Documentation: 3 wiki pages describe the issue              │
│  • Active work: 5 open issues, 2 in current sprint            │
│  • Resolution: 3 issues closed with fix details               │
│  • Related: 1 security audit mentions it                       │
└─────────────────────────────────────────────────────────────────┘
```

**Benefit**: Single query → comprehensive cross-system search → unified results

---

## Use Case 6: Compliance & Audit Trail

### Scenario: Regulatory Compliance Documentation
**Goal**: Track all compliance-related activities

```
┌─────────────────────────────────────────────────────────────────┐
│  Monthly Compliance Report Generation                           │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│  Step 1: Gather Data                                            │
│  • Plane: List all compliance issues (closed this month)       │
│  • BookStack: Get compliance documentation pages               │
│  • PDF Archive: Reference audit reports                        │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│  Step 2: AI Analysis                                            │
│  • Verify all issues have resolution docs                      │
│  • Check documentation completeness                            │
│  • Identify gaps                                               │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│  Step 3: Generate Report                                        │
│  • BookStack: Create "January 2026 Compliance Report" page     │
│  • Include: Issue list, resolutions, documentation links       │
│  • Export as PDF for audit trail                               │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│  Result: Audit-Ready Report                                     │
│  • All compliance items tracked                                │
│  • Full documentation trail                                    │
│  • Exportable PDF for regulators                               │
└─────────────────────────────────────────────────────────────────┘
```

**Compliance Features**:
- ✅ Immutable audit trail (all changes tracked)
- ✅ Cross-referenced documentation
- ✅ Exportable reports (PDF format)
- ✅ Gap analysis (missing docs/resolutions)

---

## Use Case 7: Onboarding Automation

### Scenario: New Developer Onboarding
**Goal**: Create comprehensive onboarding plan from documentation

```
┌─────────────────────────────────────────────────────────────────┐
│  Input: Developer_Handbook.pdf + Architecture_Guide.pdf         │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│  PDF MCP: Extract onboarding tasks                              │
│  • Setup environment                                            │
│  • Read architecture docs                                       │
│  • Complete tutorials                                           │
│  • Review codebase sections                                     │
└─────────────────────────────────────────────────────────────────┘
                              ↓
         ┌────────────────────┴────────────────────┐
         ↓                                         ↓
┌────────────────────┐                  ┌────────────────────┐
│ Plane: Create      │                  │ BookStack: Create  │
│ Onboarding Project │                  │ Onboarding Wiki    │
│                    │                  │                    │
│ Day 1-2:           │                  │ • Welcome page     │
│ • Setup issues     │                  │ • Team directory   │
│ • Access requests  │                  │ • Process guides   │
│                    │                  │ • FAQ              │
│ Week 1:            │                  │ • Code standards   │
│ • Training tasks   │                  │ • Tools guide      │
│ • Code reviews     │                  │                    │
│                    │                  │ Each page links to │
│ Week 2-4:          │                  │ relevant Plane     │
│ • Feature tasks    │                  │ issues             │
│ • Pair programming │                  │                    │
└────────────────────┘                  └────────────────────┘
```

**Automation Benefits**:
- Consistent onboarding experience
- No manual checklist creation
- Progress tracking in Plane
- Documentation always up-to-date

---

## Use Case 8: Multi-Source Report Generation

### Scenario: Executive Dashboard Report
**Goal**: Weekly status report combining all data sources

```
                    ┌─────────────────────┐
                    │  Friday 5pm trigger │
                    └──────────┬──────────┘
                               ↓
        ┌──────────────────────┴──────────────────────┐
        ↓                      ↓                      ↓
┌───────────────┐    ┌──────────────────┐    ┌──────────────┐
│ Plane API     │    │ BookStack API    │    │ PDF Archive  │
│               │    │                  │    │              │
│ Get:          │    │ Get:             │    │ Get:         │
│ • Sprint      │    │ • New docs this  │    │ • Weekly     │
│   progress    │    │   week           │    │   reports    │
│ • Issues      │    │ • Page views     │    │              │
│   closed      │    │ • Updates made   │    │              │
│ • Blockers    │    │                  │    │              │
└───────────────┘    └──────────────────┘    └──────────────┘
        ↓                      ↓                      ↓
        └──────────────────────┴──────────────────────┘
                               ↓
                    ┌──────────────────────┐
                    │  AI Consolidation    │
                    │  • Analyze trends    │
                    │  • Identify risks    │
                    │  • Generate insights │
                    └──────────┬───────────┘
                               ↓
                    ┌──────────────────────┐
                    │  BookStack: Create   │
                    │  "Week 2 Status"     │
                    │  • Progress charts   │
                    │  • Issue summary     │
                    │  • Risk callouts     │
                    │  • Action items      │
                    └──────────┬───────────┘
                               ↓
                    ┌──────────────────────┐
                    │  Export as PDF       │
                    │  Email to execs      │
                    └──────────────────────┘
```

**Automated Weekly Report**:
- Pull data from all sources
- AI-generated insights
- Professional formatting
- One-click PDF export

---

## Architecture Patterns Demonstrated

### Pattern 1: Fan-Out (One-to-Many)
```
AI Request
    ↓
  Gateway
    ↓
    ├──→ PDF MCP
    ├──→ Plane MCP
    └──→ BookStack MCP
```
**Use**: Broadcast search, parallel processing

### Pattern 2: Pipeline (Sequential)
```
AI → Gateway → PDF → Gateway → Plane → Gateway → BookStack
```
**Use**: Multi-step workflows (extract → analyze → document)

### Pattern 3: Aggregation (Many-to-One)
```
PDF MCP ──┐
Plane ────┤──→ Gateway ──→ AI (consolidates)
BookStack ┘
```
**Use**: Cross-system search, reporting

### Pattern 4: Round-Trip (Bidirectional)
```
AI ←→ Gateway ←→ BookStack (create page, get link, update page)
```
**Use**: Iterative refinement, updates

---

## Real-World Benefits

### Time Savings
| Task | Manual Time | With MCP Gateway | Savings |
|------|-------------|------------------|---------|
| Meeting minutes → Issues | 30 min | 2 min | 93% |
| Contract analysis | 2 hours | 5 min | 96% |
| Weekly status report | 1 hour | 5 min | 92% |
| Onboarding setup | 4 hours | 10 min | 96% |
| Documentation search | 15 min | 30 sec | 97% |

### Quality Improvements
- ✅ Consistency: AI follows same process every time
- ✅ Completeness: No missed steps
- ✅ Cross-referencing: Automatic linking between systems
- ✅ Accuracy: No manual transcription errors
- ✅ Audit trail: Everything tracked and timestamped

### Scalability
- ✅ 1 PDF or 100 PDFs: Same effort
- ✅ 1 issue or 1000 issues: Automated
- ✅ 1 team or 50 teams: Consistent process
- ✅ 1 project or multiple projects: Scales linearly

---

## Future Use Cases (Roadmap)

### With GitHub MCP Server
```
Code → GitHub → MCP Gateway → {
  Plane: Create issues from TODOs
  BookStack: Generate API docs
  PDF: Export code review reports
}
```

### With Slack MCP Server
```
Slack message → MCP Gateway → {
  Plane: Create urgent issue
  BookStack: Log decision
  Team: Notify via Slack
}
```

### With Database MCP Server
```
Query analytics → MCP Gateway → {
  Generate PDF reports
  Create BookStack dashboards
  Update Plane metrics
}
```

---

## Conclusion

The MCP Gateway + Services ecosystem enables:
- **AI-driven automation**: Complex multi-step workflows
- **Cross-system coordination**: Data flows between services
- **Knowledge management**: Centralized, searchable information
- **Process automation**: Consistent, error-free execution
- **Scalability**: Handle increasing workload without additional effort

The architecture is designed for extensibility, allowing new use cases to be implemented by simply:
1. Adding new MCP servers
2. Registering them in `config.json`
3. Letting AI orchestrate the workflows

**Current Status**: 3 services, 8+ use cases, production-ready
**Next Phase**: Add more services (GitHub, Slack, CI/CD), expand use cases
