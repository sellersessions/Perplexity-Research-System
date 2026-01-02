# PDP Parser Research Workflows

**Created:** 2025-10-27 08:50 GMT

**Purpose:** Document all available methods for capturing and organizing Perplexity research

---

## Overview: Three Research Workflows

<table width="100%">
<tr>
<td width="33%" valign="top">

**Method 1: Perplexity VS Code Panel**

**Best for:** Real-time research during development

**Tools:** Perplexity Pro AI Chat extension

**Output:** Copy/paste to markdown files

**Guide:** [PERPLEXITY-VSCODE-WORKFLOW-GUIDE.md](PERPLEXITY-VSCODE-WORKFLOW-GUIDE.md)

</td>
<td width="33%" valign="top">

**Method 2: Wiki Builder (RTF)**

**Best for:** Q&A format conversations

**Tools:** perplexity_wiki_builder.py

**Output:** Structured wiki with navigation

**Guide:** See below - Wiki Builder section

</td>
<td width="33%" valign="top">

**Method 3: Direct Markdown**

**Best for:** Long-form research with citations

**Tools:** Copy/paste from Perplexity web

**Output:** Clean markdown with inline citations

**Guide:** See below - Direct Markdown section

</td>
</tr>
</table>

---

## Method 1: Perplexity VS Code Panel (Recommended for Active Development)

**Setup:** Already configured in your VS Code

**Location:** Right panel labeled "PERPLEXITY CHAT"

### Quick Start

1. **Select model:** `sonar-research` (deep research) or `sonar-pro` (fast queries)
2. **Select mode:** `Chat` (exploratory) or `Agent` (task-oriented)
3. **Ask question** with context
4. **Copy response** (Cmd+A, Cmd+C in panel)
5. **Paste to markdown file** in research folder

### Example Query

```
Model: sonar-research
Mode: Agent

"How does Amazon's Browse Node system determine which Item Type Keywords
are valid for a product? I'm building a PDP parser that recommends ITKs.

Include:
- Browse Node to ITK mapping rules
- What happens when no direct mapping exists
- Recent deprecations affecting ITK selection

Format as markdown with citations."
```

### File Naming

```
research/perplexity-[topic]-YYYY-MM-DD.md
```

**Examples:**
- `perplexity-browse-node-mapping-2025-10-27.md`
- `perplexity-itk-ranking-algorithm-2025-10-27.md`

### Benefits

✅ No context switching (stay in VS Code)
✅ Research + code side-by-side
✅ Git tracked research files
✅ Citations preserved
✅ Immediate action on findings

**Full guide:** [PERPLEXITY-VSCODE-WORKFLOW-GUIDE.md](PERPLEXITY-VSCODE-WORKFLOW-GUIDE.md)

---

## Method 2: Wiki Builder for Q&A Format (RTF)

**When to use:** You have a Perplexity conversation saved as RTF with Q: A: format

**Script location:** `scripts/perplexity_wiki_builder.py`

### How It Works

**Input:** RTF file with Q&A pairs
```
Q: What is Amazon's Browse Path system?

A: Amazon's Browse Path system is...

Sources:
https://example.com/source1
https://example.com/source2

Q: How does Product Type relate to Browse Path?

A: Product Type and Browse Path...
```

**Output:** Structured wiki
```
perplexity-wiki/
├── INDEX.md              # Navigation hub
├── articles/             # Individual Q&A pages
│   ├── 001-what-is-amazon-browse-path-system.md
│   ├── 002-how-does-product-type-relate-to-browse-path.md
│   └── ...
├── SOURCES.md            # All citations organized by domain
└── stats.json            # Statistics summary
```

### Usage

**Basic command:**
```bash
python3 scripts/perplexity_wiki_builder.py input.rtf
```

**With custom output directory:**
```bash
python3 scripts/perplexity_wiki_builder.py research.rtf ./research/my-wiki
```

**Example with actual file:**
```bash
python3 scripts/perplexity_wiki_builder.py \
  "/path/to/PERPLEXITY-THREAD.rtf" \
  "./research/amazon-taxonomy-wiki"
```

### What It Generates

**INDEX.md** - Main navigation:
- Total articles count
- Number of source domains
- Links to all Q&A pairs
- Links to sources and stats

**articles/** - Individual markdown files:
- One file per Q&A pair
- Clean formatting
- Navigation links

**SOURCES.md** - Source index:
- Organized by domain
- Reference count per domain
- All URLs listed

**stats.json** - Statistics:
```json
{
  "articles": 17,
  "sources": 286,
  "domains": 124,
  "top_domains": [
    {"domain": "sellercentral.amazon.com", "count": 44},
    {"domain": "developer-docs.amazon.com", "count": 6}
  ]
}
```

### Creating RTF Input

**From Perplexity web UI:**
1. Have conversation with Q&A format
2. Copy each exchange (Cmd+A, Cmd+C)
3. Paste into TextEdit or similar
4. Save as RTF file
5. Run wiki builder script

**Note:** RTF format preserves formatting but may include codes. Clean markdown (Method 3) often better for flowing content.

### Test Results

**Your file:** PEPLEXITY-THREAD-CUT-PASTE-IN-ORDER.rtf (644KB)

**Extraction:**
- 17 Q&A pairs extracted
- 286 unique sources indexed
- 124 domains cataloged
- 301,478 characters processed

**Top sources:**
- sellercentral.amazon.com (44 citations)
- youtube.com (20 citations)
- developer-docs.amazon.com (6 citations)

---

## Method 3: Direct Markdown Copy (Best for Comprehensive Research)

**When to use:** Long Perplexity conversations with flowing answers and inline citations

**Current example:** `perplexity-amazon-complete-research.md` (3,458 lines, 219KB)

### How It Works

**From Perplexity web UI:**
1. Complete your research conversation
2. Select all content (Cmd+A or drag-select)
3. Copy (Cmd+C)
4. Paste into text editor
5. Save as `.md` file

**Why this works better than RTF:**
- Preserves inline citations: `[source+1](url)`
- No formatting codes
- Clean markdown structure
- Ready to use immediately
- Source lists after each section

### Format Example

```markdown
Amazon's catalog system deprecation refers to the systematic
removal of **variation themes**...[myamazonguy+1](https://example.com)

**What Deprecation Actually Means**

When Amazon "deprecates" part of the catalog system...[developer-docs.amazon+2](https://example.com)

The removal affects between 65,000 to 74,000 variation themes...[bebolddigital+1](https://example.com)

1. https://myamazonguy.com/news/deprecated-amazon-variation-themes/
2. https://www.bebolddigital.com/blog/amazon-deprecates-variation-themes
3. https://developer-docs.amazon.com/sp-api/docs/sp-api-deprecations
```

### File Organization

**Save location:**
```
research/perplexity-[topic]-complete-research.md
```

**For comprehensive conversations:**
```
research/perplexity-amazon-complete-research.md       # Full conversation
research/perplexity-taxonomy-deep-dive.md            # Specific topic
```

### Benefits

✅ **Cleanest output** - No RTF codes
✅ **Inline citations** - Click to visit source
✅ **Markdown native** - No conversion needed
✅ **Searchable** - Cmd+F works perfectly
✅ **Git friendly** - Text-based, version controlled

### Your Current File

**File:** `research/perplexity-amazon-complete-research.md`

**Stats:**
- 3,458 lines
- 219KB
- Covers Amazon catalog deprecation, taxonomy, listing optimization
- Inline citations with clickable links
- Comprehensive research ready for reference

**Topics covered:**
- Amazon catalog system deprecation
- Variation themes (65k-74k being removed)
- Category Listing Reports (CLRs)
- Browse Path + Product Type + ITK relationships
- Listing optimization strategies
- Attribute requirements
- Compliance and suppression issues

---

## Comparison: When to Use Each Method

<table width="100%">
<tr>
<td width="33%" valign="top">

**VS Code Panel**

**Use when:**
- Researching during development
- Need quick answers
- Want split-pane workflow
- Real-time implementation

**Output:**
- Individual markdown files
- One per research session
- Citations in response

**Time:** 2-5 min per query

</td>
<td width="33%" valign="top">

**Wiki Builder (RTF)**

**Use when:**
- Have Q&A format conversation
- Want navigable wiki structure
- Need source index by domain
- Multiple discrete questions

**Output:**
- Wiki with INDEX
- Individual article pages
- SOURCES.md by domain
- stats.json

**Time:** 30 sec to run script

</td>
<td width="33%" valign="top">

**Direct Markdown**

**Use when:**
- Long comprehensive research
- Flowing answers (not Q&A)
- Want inline citations
- Ready-to-use format

**Output:**
- Single markdown file
- Inline `[source](url)` citations
- Clean, readable
- Immediately usable

**Time:** 1 min copy/paste

</td>
</tr>
</table>

---

## Workflow Recommendations

### For PDP Parser Development

**Daily research pattern:**
```mermaid
%%{init: {'theme':'dark', 'themeVariables': {
  'primaryColor': 'transparent',
  'primaryTextColor': '#ffffff',
  'primaryBorderColor': '#ffffff',
  'lineColor': '#ffffff',
  'secondaryColor': 'transparent',
  'tertiaryColor': 'transparent',
  'background': '#000000',
  'mainBkg': 'transparent',
  'secondBkg': 'transparent',
  'tertiaryBkg': 'transparent',
  'fontSize': '14px'
}}}%%

flowchart LR
    A["💭 Question<br/>During Coding<br/>Need Answer"] --> B["🔍 VS Code Panel<br/>sonar-research<br/>Quick Query"]
    B --> C["💾 Save<br/>research/topic.md<br/>With Citations"]
    C --> D["🤖 Claude<br/>Implement<br/>Based on Research"]

    classDef default fill:transparent,stroke:#ffffff,stroke-width:2px,color:#ffffff,padding:15px

    class A,B,C,D default
```

**For comprehensive research:**
```mermaid
%%{init: {'theme':'dark', 'themeVariables': {
  'primaryColor': 'transparent',
  'primaryTextColor': '#ffffff',
  'primaryBorderColor': '#ffffff',
  'lineColor': '#ffffff',
  'secondaryColor': 'transparent',
  'tertiaryColor': 'transparent',
  'background': '#000000',
  'mainBkg': 'transparent',
  'secondBkg': 'transparent',
  'tertiaryBkg': 'transparent',
  'fontSize': '14px'
}}}%%

flowchart LR
    A["📚 Deep Dive<br/>Perplexity Web<br/>Long Thread"] --> B["📋 Copy All<br/>Cmd+A<br/>Cmd+C"]
    B --> C["💾 Save .md<br/>Clean Format<br/>Inline Citations"]
    C --> D["🔖 Reference<br/>During Dev<br/>Citation Links"]

    classDef default fill:transparent,stroke:#ffffff,stroke-width:2px,color:#ffffff,padding:15px

    class A,B,C,D default
```

---

## File Structure

**Research folder organization:**

```
research/
├── README-RESEARCH-WORKFLOWS.md              # This file
├── PERPLEXITY-VSCODE-WORKFLOW-GUIDE.md      # VS Code panel guide
├── PERPLEXITY-MCP-API-INTEGRATION-GUIDE.md  # Future API automation
│
├── perplexity-amazon-complete-research.md   # Comprehensive research (Method 3)
├── perplexity-amazon-catalog-taxonomy-analysis.md  # Early partial extract
│
├── perplexity-amazon-research-wiki/         # Wiki builder output (Method 2)
│   ├── INDEX.md
│   ├── articles/
│   ├── SOURCES.md
│   └── stats.json
│
└── daily-queries/                            # VS Code panel research (Method 1)
    ├── perplexity-browse-node-mapping-2025-10-27.md
    ├── perplexity-itk-validation-2025-10-27.md
    └── ...
```

---

## Best Practices

### Citation Management

**Inline citations (Method 3 - Direct Markdown):**
```markdown
Amazon's algorithm weights taxonomy at 50%[myamazonguy+1](https://example.com)
```

**Reference style (Methods 1 & 2):**
```markdown
Content here...

Sources:
1. https://example.com/source1
2. https://example.com/source2
```

### File Naming

**Topic-based:**
```
perplexity-[topic]-[YYYY-MM-DD].md
```

**Examples:**
- `perplexity-browse-path-deep-dive-2025-10-27.md`
- `perplexity-itk-ranking-factors-2025-10-27.md`
- `perplexity-amazon-complete-research.md` (comprehensive)

### Git Tracking

All research files tracked in version control:
```bash
git add research/
git commit -m "Add Perplexity research on Amazon taxonomy"
```

**Benefits:**
- Research versioned with code
- Changes tracked over time
- Team collaboration possible
- Rollback if needed

---

## Summary: Your Research Arsenal

**Available now:**

1. **VS Code Perplexity Panel** - Real-time research, 2-5 min/query
2. **Wiki Builder Script** - Convert RTF Q&A to structured wiki
3. **Direct Markdown Copy** - Cleanest format for comprehensive research

**Complete research captured:**
- ✅ 3,458 lines of Amazon catalog/taxonomy research
- ✅ 286 source citations
- ✅ 124 authoritative domains
- ✅ Inline clickable citations
- ✅ Ready for implementation

**Next steps:**
- Use VS Code panel for daily development questions
- Reference complete research during implementation
- Apply findings to PDP Parser improvements

---

**Created:** 2025-10-27 08:50 GMT

**Related files:**
- [PERPLEXITY-VSCODE-WORKFLOW-GUIDE.md](PERPLEXITY-VSCODE-WORKFLOW-GUIDE.md)
- [PERPLEXITY-MCP-API-INTEGRATION-GUIDE.md](PERPLEXITY-MCP-API-INTEGRATION-GUIDE.md)
- [perplexity-amazon-complete-research.md](perplexity-amazon-complete-research.md)
