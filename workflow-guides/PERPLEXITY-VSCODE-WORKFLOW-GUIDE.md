# Perplexity Pro AI Chat in VS Code - Research Workflow Guide

**Created:** 2025-10-27 08:15 GMT

**Purpose:** Integrate Perplexity research directly into PDP Parser development workflow using VS Code extension

---

## Current Setup

**Extension:** Perplexity Pro AI Chat (installed in VS Code)

**Configuration:**
- API key configured ✅
- Available models: `sonar-research`, `sonar-pro`
- Available modes: Chat mode, Agent mode

**Location in VS Code:**
- Right panel labeled "PERPLEXITY CHAT"
- Dropdown selectors for model and mode
- Send button for queries

---

## Model Selection Guide

### sonar-research (Recommended for Deep Research)

**Best for:**
- Amazon catalog research
- Taxonomy documentation
- Algorithm analysis
- Policy changes and updates
- Multi-source verification

**Characteristics:**
- More thorough source analysis
- Longer, more detailed responses
- Multiple citation sources
- Better for complex queries
- Slower but more comprehensive

**Use when:**
- Researching Amazon ranking algorithms
- Understanding catalog deprecation details
- Finding authoritative sources on taxonomy
- Need citations for client reports
- Investigating complex PDP parsing issues

### sonar-pro (Fast General Queries)

**Best for:**
- Quick fact-checking
- Simple definitions
- Fast lookups
- General knowledge questions

**Characteristics:**
- Faster responses
- Shorter, more concise answers
- Fewer citations
- Good for straightforward queries

**Use when:**
- Quick verification needed
- Simple yes/no questions
- Fast fact lookups during coding

---

## Mode Selection Guide

### Chat Mode

**What it does:**
- Conversational back-and-forth
- Maintains context across questions
- Can ask follow-up questions
- Similar to web UI experience

**Best for:**
- Exploratory research sessions
- When you don't know exactly what you're looking for
- Building understanding incrementally
- Refining queries based on responses

**Example workflow:**
```
You: "What is Amazon's ITK system?"
Perplexity: [Explains ITK basics]
You: "How does Browse Path interact with ITK?"
Perplexity: [Explains relationship, building on previous context]
You: "Show me real examples of ITK choices affecting ranking"
Perplexity: [Provides case studies, still using context]
```

### Agent Mode

**What it does:**
- Task-oriented research
- More structured output
- Can break down complex queries
- Better for specific deliverables

**Best for:**
- Specific research tasks
- Generating structured reports
- Completing defined objectives
- When you know exactly what you need

**Example workflow:**
```
You: "Create a comprehensive analysis of Amazon's Browse Path system including:
     1. How Browse Paths map to categories
     2. Relationship to Product Type
     3. Impact on search eligibility
     4. Recent changes or deprecations
     Provide citations for each section."

Perplexity: [Delivers structured report with all sections]
```

---

## Research Workflow Integration

### Recommended Setup for PDP Parser Research

**Step 1: Choose Your Mode**

**For exploratory research:**
- Model: `sonar-research`
- Mode: Chat
- Use when: Investigating Amazon system changes, understanding new concepts

**For targeted research:**
- Model: `sonar-research`
- Mode: Agent
- Use when: Need specific information formatted for reports or documentation

**Step 2: Structure Your Query**

**Good query structure:**
```
Context: "I'm building a PDP parser that recommends Item Type Keywords"

Question: "How does Amazon's Browse Path system determine which ITKs
are valid for a product? Include information about:
- Browse Node to ITK mapping
- Product Type constraints
- Recent deprecations affecting ITK selection"

Output format: "Structure as markdown with citations"
```

**Why this works:**
- Provides context (PDP parser project)
- Specific sub-questions (Browse Path, Product Type, deprecations)
- Requested format (markdown with citations)

**Step 3: Capture Research Output**

**Method 1: Direct Copy to Markdown**
1. Ask Perplexity your research question
2. Review the response
3. Copy entire response (Cmd+A, Cmd+C in chat window)
4. Create new markdown file in research folder
5. Paste content (Cmd+V)
6. Add header with query, date, source info

**Method 2: Iterative Q&A**
1. Start chat mode conversation
2. Ask initial question
3. Follow up based on response
4. When complete, copy entire conversation
5. Save as research document
6. Extract key insights for project docs

**Step 4: Reference in Development**

Since research happens in VS Code, you can:
- Split panes: Perplexity chat + code file
- Copy findings directly into code comments
- Update documentation immediately
- Reference research while implementing features

---

## Practical Examples for PDP Parser

### Example 1: Investigating ITK Scoring

**Query:**
```
Model: sonar-research
Mode: Agent

"I need to understand Amazon's ranking algorithm weights for:
1. Taxonomy (Browse Path + Product Type + ITK)
2. Keywords (title, bullets, backend search terms)
3. Performance metrics (CVR, velocity, reviews)

Provide specific percentages if available, cite sources, and explain
how these weights interact. Format as markdown with sections."
```

**Expected output:**
- Structured breakdown of ranking factors
- Percentage weights (50% taxonomy, 20% keywords, 30% performance)
- Citations from Amazon documentation or expert sources
- Directly usable for confidence scoring logic

### Example 2: Browse Node Research

**Query:**
```
Model: sonar-research
Mode: Chat

"How do Amazon Browse Nodes map to Item Type Keywords?
I have a Browse Node ID and need to find valid ITKs."
```

**Follow-up after response:**
```
"Are there Browse Nodes without direct ITK mappings?
What should sellers do in those cases?"
```

**Follow-up after that:**
```
"Show me examples of Browse Node deprecations and how
that affects ITK selection."
```

**Result:** Complete understanding built incrementally through conversation

### Example 3: Category Listing Report Analysis

**Query:**
```
Model: sonar-research
Mode: Agent

"Explain Amazon's Category Listing Report (CLR):
- What data it contains
- How to identify deprecated variation themes
- File format and structure
- How sellers should interpret error flags

Provide examples if possible."
```

**Output:** Actionable guide for implementing CLR parsing in PDP Parser

---

## Workflow Patterns

### Pattern 1: Morning Research Session

**Use case:** Start day by researching Amazon updates

**Steps:**
1. Open VS Code
2. Open Perplexity chat panel
3. Set: `sonar-research` + Chat mode
4. Query: "What Amazon catalog or taxonomy changes were announced in the last 30 days?"
5. Review findings
6. Ask follow-ups for anything relevant to PDP Parser
7. Copy entire conversation to dated research file
8. Update project docs with new findings

**Time:** 15-20 minutes
**Output:** Current knowledge, no outdated assumptions

### Pattern 2: Feature Development Research

**Use case:** Need specific information to implement feature

**Steps:**
1. Identify knowledge gap (e.g., "How do Product Types constrain ITK choices?")
2. Set: `sonar-research` + Agent mode
3. Query with specific deliverable request
4. Get structured response
5. Copy directly into code comment or documentation
6. Implement feature using research

**Time:** 5-10 minutes per query
**Output:** Targeted information, immediately actionable

### Pattern 3: Validation Research

**Use case:** Verify parser logic against Amazon's actual behavior

**Steps:**
1. Identify assumption to verify (e.g., "Does Browse Path always map to one category?")
2. Set: `sonar-research` + Chat mode
3. Ask verification question
4. If answer contradicts assumption, dig deeper with follow-ups
5. Update parser logic based on findings
6. Document in code comments with citation

**Time:** 10-15 minutes
**Output:** Confidence in parser accuracy

### Pattern 4: Client Report Research

**Use case:** Need cited information for client deliverable

**Steps:**
1. Set: `sonar-research` + Agent mode
2. Query: "Create a report on [topic] with citations. Format for client presentation."
3. Get structured output with sources
4. Copy to report template
5. Format as CURV-branded HTML report
6. Citations become clickable references

**Time:** 20-30 minutes
**Output:** Professional cited report

---

## Capturing and Organizing Research

### File Naming Convention

**Research files:**
```
research/perplexity-[topic]-YYYY-MM-DD.md
```

**Examples:**
- `perplexity-browse-node-mapping-2025-10-27.md`
- `perplexity-itk-ranking-algorithm-2025-10-27.md`
- `perplexity-clr-error-codes-2025-10-27.md`

### Research File Template

```markdown
# [Research Topic]

**Source:** Perplexity Pro AI Chat (sonar-research)
**Date:** YYYY-MM-DD HH:MM GMT
**Mode:** Chat / Agent
**Context:** [Why this research was needed]

---

## Query

[Your original question to Perplexity]

---

## Response

[Full Perplexity response with citations]

---

## Key Takeaways

- [Extract 3-5 critical insights]
- [Actionable items for PDP Parser]

---

## Action Items

- [ ] Update [specific file/function] based on findings
- [ ] Add validation for [discovered constraint]
- [ ] Document [new understanding] in README

---

## Citations

[List sources provided by Perplexity for reference]
```

---

## Comparison: VS Code vs Web UI

<table width="100%">
<tr>
<td width="50%" valign="top">

**VS Code Perplexity Chat (What You Have)**

**Advantages:**
- Research in development environment
- Copy to files instantly
- Reference code while researching
- Split panes: research + implementation
- Version control research files
- No context switching
- Part of git repository

**Best for:**
- Active development research
- Implementing features
- Validating logic
- Quick fact-checking
- Documentation updates

</td>
<td width="50%" valign="top">

**Perplexity Web UI**

**Advantages:**
- Larger screen space for reading
- Better for long reading sessions
- Share links to conversations
- Export individual Q&A exchanges
- Visual browsing of sources

**Best for:**
- Deep exploratory research
- Learning new concepts
- Sharing findings with team
- Long-form reading

**When to use:** Initial learning, sharing with non-technical stakeholders

</td>
</tr>
</table>

---

## Integration with Claude Code

### Workflow: Perplexity Research → Claude Implementation

**Step 1: Research with Perplexity**
```
Perplexity: "How does Amazon's Browse Path system work?"
↓
[Detailed response with citations]
```

**Step 2: Save Research**
```bash
# Copy Perplexity response to file
research/perplexity-browse-path-system-2025-10-27.md
```

**Step 3: Discuss with Claude**
```
You to Claude: "Review the research in
perplexity-browse-path-system-2025-10-27.md and update
the Browse Path validation logic in comprehensive_pdp_parser.py"

Claude: [Reads research file, implements changes]
```

**Benefits:**
- Perplexity = Authoritative research with citations
- Claude = Code implementation and analysis
- Both in same VS Code environment
- Research files tracked in git

---

## Recommended Query Templates

### Template 1: System Understanding

```
"Explain Amazon's [SYSTEM_NAME] including:
- Purpose and function
- Key components
- How it interacts with [RELATED_SYSTEM]
- Recent changes or deprecations
- Impact on sellers

Provide citations and format as markdown."
```

### Template 2: Validation Research

```
"Is it true that [ASSUMPTION]?

If yes, provide examples and citations.
If no, explain what actually happens and provide correct information.

I'm building a parser that relies on this assumption."
```

### Template 3: Technical Specification

```
"I need technical details about [FEATURE]:
- Data format or structure
- Valid values or constraints
- Edge cases or exceptions
- API endpoints or file locations (if applicable)

Cite Amazon documentation where possible."
```

### Template 4: Comparison Research

```
"Compare [OPTION_A] vs [OPTION_B] for Amazon sellers:
- Use cases for each
- Advantages and disadvantages
- Performance implications
- Amazon's recommendations

Format as comparison table if possible."
```

### Template 5: Recent Changes

```
"What changed with Amazon's [FEATURE] in [TIME_PERIOD]?
- What was deprecated or removed
- What was added or updated
- Timeline and deadlines
- Required seller actions

Focus on impacts to [YOUR_USE_CASE]."
```

---

## Tips for Better Results

### Do's

✅ **Provide context:** "I'm building a PDP parser for Amazon listings..."
✅ **Be specific:** "Show Browse Node to ITK mapping rules" vs "How do Browse Nodes work?"
✅ **Request format:** "Format as markdown with sections" or "Create a comparison table"
✅ **Ask for citations:** "Cite sources from Amazon documentation"
✅ **Iterate in Chat mode:** Ask follow-ups to dig deeper
✅ **Use Agent mode for deliverables:** When you need structured output

### Don'ts

❌ **Don't be vague:** "Tell me about Amazon" - too broad
❌ **Don't assume context:** Perplexity doesn't know your project unless you explain
❌ **Don't skip follow-ups:** If answer unclear, ask for clarification
❌ **Don't ignore citations:** Sources validate research quality
❌ **Don't forget to save:** Copy research to files immediately

---

## Measuring Research Quality

**Good research output has:**

1. **Citations from authoritative sources**
   - Amazon documentation (developer-docs.amazon.com)
   - Amazon expert blogs (myamazonguy.com, etc.)
   - Official Amazon announcements

2. **Specific details**
   - Numbers, percentages, dates
   - Examples and case studies
   - Technical specifications

3. **Actionable insights**
   - Clear explanations
   - Practical implications
   - Next steps or recommendations

4. **Structured format**
   - Headers and sections
   - Lists and tables
   - Easy to scan and reference

**If research lacks these, refine your query or ask follow-ups**

---

## Next Steps for Your Workflow

### Immediate Actions

1. **Test the setup:**
   - Ask a simple question to verify it works
   - Try both Chat and Agent modes
   - Compare sonar-research vs sonar-pro output

2. **Create research folder structure:**
   ```
   research/
   ├── perplexity-queries/
   │   ├── taxonomy-research/
   │   ├── ranking-algorithms/
   │   ├── api-documentation/
   │   └── policy-updates/
   ```

3. **Bookmark common queries:**
   - Keep list of frequent research questions
   - Refine queries based on results
   - Build query template library

### Integration Workflow

**Daily Development Pattern:**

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
    A["🤔 Question<br/>During Dev<br/>Need Info"] --> B["🔍 Perplexity<br/>Research<br/>VS Code Panel"]
    B --> C["💾 Save<br/>Research MD<br/>With Citations"]
    C --> D["🤖 Claude<br/>Implement<br/>Based on Research"]
    D --> E["✅ Validate<br/>Against Sources<br/>Update Docs"]

    classDef default fill:transparent,stroke:#ffffff,stroke-width:2px,color:#ffffff,padding:15px

    class A,B,C,D,E default
```

**Benefits:**
- No context switching (stay in VS Code)
- Research preserved in git
- Citations traceable
- Implementation informed by authoritative sources

---

## Troubleshooting

### Issue: No response from Perplexity

**Check:**
- API key configured correctly
- Internet connection active
- Model selected (sonar-research or sonar-pro)
- Query not empty

### Issue: Response too generic

**Fix:**
- Add more context to query
- Be more specific about what you need
- Request examples or case studies
- Ask for citations

### Issue: Missing citations

**Fix:**
- Explicitly ask: "Provide citations for all claims"
- Use sonar-research model (more thorough)
- Verify sources in response

### Issue: Response too long for panel

**Fix:**
- Copy to markdown file for full reading
- Use split panes for better viewing
- Scroll through response in chat panel

---

## Summary: Your New Research Workflow

**Before (Web UI):**
1. Open Perplexity.ai in browser
2. Research in web interface
3. Try to copy/paste (fails for long conversations)
4. Struggle with extraction scripts
5. Manually format in VS Code
6. Hope citations preserved

**Now (VS Code Integration):**
1. Open Perplexity panel in VS Code
2. Research while developing
3. Copy response directly to markdown file
4. Citations preserved automatically
5. Reference research in same window as code
6. Version control research with git

**Time savings:** 30-60 min → 2-5 min per research session

**Quality improvement:**
- Authoritative citations
- Structured output
- Immediately actionable
- Integrated with development workflow

---

**Ready to use!** Try your first query in the Perplexity panel and save the output to a research file.
