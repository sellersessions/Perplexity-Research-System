# Perplexity MCP & API Integration Guide

**Purpose:** Replace manual conversation extraction with direct API integration for research workflows

**Source:** https://www.perplexity.ai/help-center/en/articles/11502712-local-and-remote-mcps-for-perplexity

**Created:** 2025-10-27 08:04 GMT

---

## Why This Matters

**Current Problem:**
- Manual copy/paste from Perplexity conversations
- Browser scripts fail due to authentication and JavaScript rendering
- Token-heavy Playwright automation
- Time-consuming extraction of 15-20k word research threads

**Solution:**
- Direct API integration with citations and sources
- MCP server orchestration
- Custom UI for Q&A workflows
- Combine Perplexity research with Claude analysis

---

## Available APIs

### 1. pplx-api (Official REST API)

**What it does:**
- Access to Perplexity LLM completions
- Compatible models: Mistral, Llama, Code Llama
- OpenAI-compatible endpoints

**Authentication:**
- Long-lived API key from account settings
- Send as bearer token with each request

**Endpoint:**
```
https://api.perplexity.ai
```

**OpenAI client compatibility:**
- Existing Azure/OpenAI code can be re-routed to Perplexity
- Quick setup for existing integrations

**Documentation:**
https://www.perplexity.ai/hub/blog/introducing-pplx-api

---

### 2. Sonar Pro API (Web Search with Citations)

**What it does:**
- Purpose-built for web-wide generative search
- **Returns answers WITH citations**
- Metadata for each cited source
- Customizable source selection

**Response Format:**
```json
{
  "answer": "Detailed response...",
  "sources": [
    {
      "url": "https://example.com",
      "title": "Source Title",
      "snippet": "Relevant excerpt..."
    }
  ]
}
```

**Use case:**
- Factual, cited, web-driven research
- Citation-rich research flows
- Source traceability

**Documentation:**
https://www.perplexity.ai/hub/blog/introducing-the-sonar-pro-api

---

## MCP Integration

### Model Context Protocol Support

**Perplexity supports:**
- Local MCP connections
- Remote MCP connections
- Multi-agent, multi-model workflows

**Orchestration workflow:**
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
    A["🙋 User<br/>Question<br/>Custom UI"] --> B["🔍 Perplexity<br/>Search API<br/>Get Answer + Citations"]
    B --> C["🤖 Claude<br/>Analysis<br/>Synthesis"]
    C --> D["📊 UI<br/>Display<br/>Answer + Sources"]

    classDef default fill:transparent,stroke:#ffffff,stroke-width:2px,color:#ffffff,padding:15px

    class A,B,C,D default
```

**Benefits:**
- Plug in external APIs (Perplexity + Claude)
- Run multi-agent workflows in custom UI
- Combine research and reasoning in single interface

---

## Implementation Workflow

### Basic Q&A Flow

**Step 1: User asks question**
- Question entered in custom UI
- Sent to Perplexity API endpoint

**Step 2: Perplexity responds**
- Returns answer object with citations
- Includes source URLs, titles, snippets

**Step 3: Render in UI**
- Display answer text
- Show clickable citation/resource cards
- Similar to Perplexity web app experience

**Step 4: Optional Claude chaining**
- Pass answer and citations to Claude agent
- Further synthesis, re-ranking, analysis
- Combined output in UI

---

## Use Cases for Our Projects

### 1. PDP Parser Research

**Current workflow:**
- Manual Perplexity search
- Copy/paste into text file
- Clean and format
- Feed to Claude for analysis

**New workflow:**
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
    A["📝 Research<br/>Question<br/>ITK Analysis"] --> B["🔍 Perplexity<br/>API Call<br/>Auto-Research"]
    B --> C["💾 Save<br/>Markdown<br/>With Citations"]
    C --> D["🤖 Claude<br/>Parse & Apply<br/>To Project"]

    classDef default fill:transparent,stroke:#ffffff,stroke-width:2px,color:#ffffff,padding:15px

    class A,B,C,D default
```

**Benefits:**
- Automated research capture
- Citations preserved automatically
- Direct integration with analysis pipeline

### 2. Notion Research Workflow

**Integration points:**
- Perplexity API → Research content
- Agent-11 → Sync to Notion
- Citations become database entries
- Searchable research repository

### 3. Amazon Intelligence

**Use case:**
- Query Amazon catalog changes
- Get cited sources (Amazon docs, seller forums)
- Auto-update knowledge base
- Feed into PDP recommendations

---

## Setup Requirements

### API Access

**What you need:**
1. Perplexity account with API access
2. Generate API key from account settings
3. Note subscription tier (affects rate limits and pricing)

**Pricing considerations:**
- Check API docs for tier limits
- Sonar Pro API optimized for search + citations

### MCP Configuration

**Current MCPs in Claude Code:**
- filesystem
- fetch
- playwright
- notionApi
- context7
- github
- And 6 others (12 total)

**Add Perplexity MCP:**
- Configure in `.mcp.json`
- Set API key as environment variable
- Test connection

---

## Implementation Notes

### Single Q&A vs Conversation

**Current limitation:**
- API does single Q&A per call
- No native multi-turn conversation support

**Workaround:**
- Build conversation state management in custom UI
- Store previous Q&A pairs
- Pass context in subsequent calls

### Custom UI Options

**Option 1: Notion Integration**
- Build Notion-like research interface
- Store Q&A as database entries
- Citations as linked references

**Option 2: Markdown Pipeline**
- API response → Markdown format
- Save to research folder
- Claude processes for analysis

**Option 3: Direct Claude Code Integration**
- Pipe responses into active project
- Real-time research during development
- Context-aware Q&A

---

## Next Steps

### Phase 1: Setup & Testing
- [ ] Create Perplexity API account
- [ ] Generate API key
- [ ] Configure MCP server
- [ ] Test basic Q&A call
- [ ] Verify citation extraction

### Phase 2: Integration
- [ ] Build API wrapper script
- [ ] Create markdown formatter for responses
- [ ] Test with PDP research queries
- [ ] Compare quality vs manual extraction

### Phase 3: Automation
- [ ] Create research workflow templates
- [ ] Integrate with Notion sync (Agent-11)
- [ ] Build citation database
- [ ] Set up scheduled research queries

### Phase 4: Advanced Features
- [ ] Multi-turn conversation state
- [ ] Custom UI prototype
- [ ] Claude analysis chaining
- [ ] Research repository search

---

## Potential Workflow Integrations

<table width="100%">
<tr>
<td width="33%" valign="top">

**Research Automation**

- Scheduled queries on Amazon updates
- Auto-save to research folder
- Citation tracking
- Weekly digest

</td>
<td width="33%" valign="top">

**PDP Enhancement**

- Real-time catalog research
- ITK recommendation validation
- Taxonomy change alerts
- Confidence score backing

</td>
<td width="33%" valign="top">

**Knowledge Base**

- Searchable citation library
- Research history
- Topic clustering
- Notion integration

</td>
</tr>
</table>

---

## Resources

**Documentation:**
- pplx-api: https://www.perplexity.ai/hub/blog/introducing-pplx-api
- Sonar Pro API: https://www.perplexity.ai/hub/blog/introducing-the-sonar-pro-api
- MCP Integration: https://www.perplexity.ai/help-center/en/articles/11502712-local-and-remote-mcps-for-perplexity
- Slack Connector: https://www.perplexity.ai/help-center/en/articles/12167980-slack-connector-for-enterprise-pro
- API Terms: https://www.perplexity.ai/hub/legal/perplexity-api-terms-of-service

**Current Manual Method:**
- See: [PERPLEXITY-CONSOLE-METHOD.md](PERPLEXITY-CONSOLE-METHOD.md)
- See: [perplexity-extractor-v2.js](../scripts/perplexity-extractor-v2.js)
- Manual workflow still works as fallback

---

## Impact Assessment

**Time savings:**
- Current: 30-60 min per research thread (manual extraction + cleanup)
- With API: <2 min (automated call + formatting)

**Quality improvements:**
- Preserved citations automatically
- No manual transcription errors
- Structured data from start
- Easier to update/refresh

**Token efficiency:**
- Current: Playwright DOM traversal = high token usage
- With API: Direct JSON response = minimal tokens
- Citations stored separately, not in main content

**Project applications:**
1. **PDP Parser** - Real-time Amazon catalog research
2. **Amazon Intelligence** - Automated knowledge base updates
3. **Seller Sessions** - Content research automation
4. **CURV Tools** - Market intelligence gathering

---

**Status:** Documentation complete, awaiting setup walkthrough

**Next Action:** User to confirm API access level, then proceed with MCP configuration
