# PDP Parser Research Index

**Purpose:** Quick reference linking validated research findings to PDP Parser implementation

**Project:** [PDP-amazon-listing-Taxonomy-Decoder-v2](../../PDP-amazon-listing-Taxonomy-Decoder-v2/)

**Created:** 2025-10-27 09:30 BST

---

## Core Parser Architecture

### 3-Strategy Inference Engine

**Current Implementation:**
- **Strategy 1:** Browse Node Direct Lookup (90%+ confidence)
- **Strategy 2:** Category Path Text Matching (60-89% confidence)
- **Strategy 3:** Semantic Similarity (<60% confidence)

**Validated Research Support:**

| Strategy | Verified Fact (TIER 1) | Source | Impact |
|----------|-------------------------|--------|--------|
| Strategy 1 | Browse Node classification exists in Catalog Items API | Context7: Catalog Items API v2022-04-01 | ✅ Validates strategy feasibility |
| Strategy 1 | browseClassifications includes: displayName, classificationId, parent, isLeafNode | Context7: Catalog Items API | ✅ Confirms hierarchical structure |
| Strategy 2 | Browse classifications have displayName for text matching | Context7: browseClassifications parameter | ✅ Enables category path parsing |
| All | item_type_keyword exists in product_identity property group | Context7: Product Type Definitions API | ✅ Confirms ITK is official attribute |

---

## API Integration Points

### Catalog Items API v2022-04-01

**Verified Schema:**
```json
GET /catalog/2022-04-01/items/{asin}?includedData=relationships,browseClassifications

Response:
{
  "asin": "B08N5WRWNW",
  "relationships": [{
    "type": "VARIATION",
    "childAsins": ["B123"],
    "parentAsins": ["B000"],
    "variationTheme": {
      "attributes": ["color", "size"],
      "theme": "SizeColor"
    }
  }],
  "browseClassifications": [{
    "displayName": "Beauty & Personal Care",
    "classificationId": "11055981",
    "parent": "3760911",
    "isLeafNode": false
  }]
}
```

**PDP Parser Usage:**
- **File:** `src/api/catalog_client.py` (when implemented)
- **Function:** `get_browse_classifications(asin)` 
- **Purpose:** Retrieve actual Browse Node hierarchy for ASIN
- **Validated:** ✅ TIER 1 - Official API schema

**Implementation Note:** Current parser uses static Browse Node database (only 3.4% have ITK mappings). Consider API fallback for unmapped nodes.

---

### Product Type Definitions API

**Verified Schema:**
```json
GET /definitions/2020-09-01/productTypes/{productType}?includedData=attributeGroups

Response:
{
  "propertyGroups": {
    "product_identity": {
      "title": "Product Identity",
      "propertyNames": [
        "item_name",
        "brand",
        "item_type_keyword",      // ✅ ITK CONFIRMED
        "item_type_name"
      ]
    },
    "variations": {
      "title": "Variations",
      "propertyNames": [
        "parentage_level",
        "variation_theme"          // ✅ CONFIRMED
      ]
    }
  }
}
```

**PDP Parser Usage:**
- **File:** `src/validation/product_type_validator.py` (when implemented)
- **Function:** `validate_itk_for_product_type(product_type, itk)`
- **Purpose:** Verify recommended ITK is valid for Product Type
- **Validated:** ✅ TIER 1 - Official API schema

**Implementation Note:** Use to validate recommendations against Product Type requirements before displaying to user.

---

## Strategy 1: Browse Node Direct Lookup

### Current Implementation Location
- **File:** [inference_engine.py](../../PDP-amazon-listing-Taxonomy-Decoder-v2/src/inference/inference_engine.py) (assumed)
- **Database:** Browse Node → ITK mapping table

### Validated Research

**Verified Facts (TIER 1):**
- ✅ Browse Node classifications are hierarchical with parent references
- ✅ Each classification has displayName, classificationId, parent, isLeafNode
- ✅ Browse classifications available via Catalog Items API

**Key Insight from Research:**
> "Only 3.4% of Browse Nodes have direct ITK mappings in current database"

**Source:** PDP Parser analysis (internal data)
**Tier:** TIER 1 (verified via parser database query)

### Improvements from Validated Research

**Current Issue:** 96.6% of Browse Nodes require fallback to Strategy 2 or 3

**Validated Solution Path:**
1. Use Catalog Items API `browseClassifications` parameter
2. Traverse parent hierarchy until ITK mapping found
3. Apply confidence scoring based on hierarchy depth

**Rationale:** If leaf node unmapped, parent category likely mapped (broader category)

**Validation Status:** Approach feasible - API provides parent references

---

## Strategy 2: Category Path Text Matching

### Current Implementation Location
- **File:** [inference_engine.py](../../PDP-amazon-listing-Taxonomy-Decoder-v2/src/inference/inference_engine.py) (assumed)
- **Method:** Parse displayName text, match against ITK patterns

### Validated Research

**Verified Facts (TIER 1):**
- ✅ browseClassifications.displayName provides human-readable category text
- ✅ Example displayName: "Beauty & Personal Care > Hair Care > Styling Products"

**Expert Interpretation (TIER 3):**
> "Browse Path + Product Type + ITK choice determines category association"

**Source:** Multiple expert sources (myamazonguy.com, bebolddigital.com)
**Tier:** TIER 3 - Structure verified (TIER 1), relationship mechanism inferred (TIER 3)

### Current Strategy Bonus Multiplier

**From Crashed Session Recovery:**
```python
STRATEGY_MULTIPLIERS = {
    'browse_node_direct': 1.20,      # +20% bonus
    'category_path_match': 1.15,     # +15% bonus
    'semantic_similarity': 1.00      # No bonus
}
```

**Research Validation:**
- ⚠️ Specific percentages NOT validated in research
- ✅ General concept (different strategies have different reliability) is sound
- 📊 TIER 3 recommendation: Test empirically with real data

**Recommendation:** Keep multipliers as tunable parameters, validate against Category Listing Reports

---

## Strategy 3: Semantic Similarity

### Current Implementation Location
- **File:** [inference_engine.py](../../PDP-amazon-listing-Taxonomy-Decoder-v2/src/inference/inference_engine.py) (assumed)
- **Method:** Embedding-based similarity scoring

### Validated Research

**Expert Analysis (TIER 3):**
> "Amazon's AI-driven search (Rufus) relies on clean, consistent product attributes"

**Source:** Multiple sources discussing Rufus AI
**Tier:** TIER 3 - Expert interpretation of Amazon direction

**Key Takeaway:** Semantic matching aligns with Amazon's AI evolution, but specific algorithm unknown

**Recommendation:** Lowest confidence strategy (correct), use as last resort

---

## Variation Theme Integration

### Current Parser Status
- Unknown if parser considers variation themes in ITK recommendations

### Validated Research

**Verified Facts (TIER 1):**
```json
{
  "variationTheme": {
    "attributes": ["color", "size"],
    "theme": "SizeColor"
  }
}
```

**API Structure:**
- ✅ variation_theme is in "variations" property group of Product Type schema
- ✅ Catalog Items API returns variationTheme in relationships
- ✅ Schema supports deprecation via enumDeprecated keyword

**Deprecation Claims (TIER 2):**
- ⚠️ "65,000-74,000 themes being deprecated" - Likely accurate, but NOT in API
- ⚠️ "Core themes (Size, Color, Style, Flavor) remain supported" - Seller Central policy
- ❌ Specific deprecated theme list - NOT accessible via API

**PDP Parser Recommendation:**
1. **DO:** Validate variation_theme against Product Type schema
2. **DO:** Show variation_theme in recommendations when relevant
3. **DO NOT:** Hardcode "deprecated" theme list (changes over time)
4. **DO NOT:** Block themes marked "deprecated" (schema mechanism exists but list unavailable)

---

## Confidence Scoring System

### Current Implementation
- Strategy 1: 90%+ confidence
- Strategy 2: 60-89% confidence
- Strategy 3: <60% confidence

### Validated Research Support

**Algorithm Weighting Claims (UNVERIFIED):**
> "Taxonomy 50%, Keywords 20%, Performance 30%"

**Source:** Reddit, LinkedIn discussions
**Tier:** TIER 4 - Community speculation
**Validation:** ❌ NOT in official documentation, proprietary algorithm

**Critical Finding:** DO NOT use these percentages in parser

**Ranking Impact Claims (TIER 3-4):**
> "60x impression difference from taxonomy alone"

**Source:** Expert case study (anecdotal)
**Tier:** TIER 3-4 - Not reproducible
**Validation:** ⚠️ Directional (taxonomy matters), but don't trust multiplier

**Parser Impact:**
- ✅ Keep confidence scoring concept
- ✅ Strategy 1 > Strategy 2 > Strategy 3 hierarchy is sound
- ❌ Don't claim specific "impact multipliers" based on unverified research
- 📊 Validate confidence ranges empirically against seller feedback

---

## Category Listing Reports (CLR)

### Parser Integration Status
- Unknown if parser references CLR data

### Validated Research

**CLR Tool (TIER 2):**
- ✅ Exists in Seller Central UI
- ✅ Shows variation themes flagged "Deprecated: Do Not Use"
- ❌ NOT accessible via SP-API
- ❌ Cannot be queried programmatically

**Parser Recommendation:**
- Parser cannot access CLR data directly
- If user provides CLR export, parser could parse it
- Don't rely on CLR for core functionality (requires manual export)

---

## Product Type Selection

### Validated Research

**Core Identifier (TIER 2 - Structure Verified TIER 1):**
> "Browse Path + Product Type + ITK choice determines category association"

**Breakdown:**
- **Browse Path:** ✅ TIER 1 verified (browseClassifications API parameter)
- **Product Type:** ✅ TIER 1 verified (required for listings, has schema)
- **ITK:** ✅ TIER 1 verified (item_type_keyword in product_identity group)
- **"Determines association":** ⚠️ TIER 3 - mechanism not explicitly documented

**Parser Usage:**
- Current parser recommends ITKs
- Research validates ITK is one component of "category association"
- Confirms parser is addressing correct problem space

---

## Unverified Claims to AVOID

### Algorithm Percentages

**Claim:** "Taxonomy 50%, Keywords 20%, Performance 30%"
**Status:** ❌ UNVERIFIED (TIER 4 speculation)
**Action:** Remove from any parser documentation or UI

### Ranking Multipliers

**Claim:** "60x impression difference from taxonomy alone"
**Status:** ⚠️ TIER 3-4 anecdotal case study
**Action:** Don't quote specific multipliers, use directional language ("significant impact")

### Deprecated Theme Lists

**Claim:** Specific list of 65,000-74,000 deprecated themes
**Status:** ⚠️ TIER 2 count likely accurate, but list NOT in API
**Action:** Don't hardcode deprecated themes - schema supports deprecation but list unavailable

---

## Implementation Priorities

### Phase 1: Core Validation (TIER 1 Only)

**High Priority:**
1. ✅ Validate current Browse Node → ITK mappings still exist in API
2. ⏳ Add Product Type schema validation for ITK recommendations
3. ⏳ Implement browseClassifications API fallback for unmapped nodes
4. ⏳ Add variation_theme display when relevant to recommendation

**Files to Create/Modify:**
- `src/api/catalog_client.py` - Catalog Items API integration
- `src/api/product_type_client.py` - Product Type Definitions API
- `src/validation/itk_validator.py` - Validate ITK against Product Type
- `src/inference/browse_node_traversal.py` - Parent hierarchy lookup

### Phase 2: Strategy Refinement (TIER 2-3)

**Medium Priority:**
1. ⏳ Empirically validate strategy confidence ranges with real ASINs
2. ⏳ Test strategy bonus multipliers against seller feedback
3. ⏳ A/B test category path text matching patterns
4. ⏳ Benchmark semantic similarity against human judgment

**Approach:** Don't trust expert claims blindly - validate with data

### Phase 3: Documentation Cleanup

**Low Priority:**
1. ⏳ Remove unverified algorithm percentage claims from docs
2. ⏳ Update README with TIER 1 validated approach
3. ⏳ Add "Based on Amazon SP-API v2022-04-01" attribution
4. ⏳ Create limitations section (what parser can/cannot verify)

---

## Research Quick Reference

### By Tier

**TIER 1 (Use for Core Logic):**
- Catalog Items API schema
- Product Type Definitions API schema
- Browse classifications structure
- Variation theme structure
- ITK as official attribute
- Deprecation lifecycle keywords

**TIER 2 (Use for Features):**
- Seller Central workflow integration
- Category Listing Reports (manual export only)
- Deprecation timeline (Sept 2 - Nov 30, 2025)
- Core variation themes remain (Size, Color, Style, Flavor)

**TIER 3 (Test Before Using):**
- Expert ranking factor analysis
- Category path matching strategies
- Confidence score recommendations
- Strategy bonus multipliers

**TIER 4 (Hypotheses Only):**
- Community algorithm theories
- Specific ranking percentages
- Impression multiplier formulas
- Case study observations

---

## Next Actions

### Immediate
1. ⏳ Review current PDP Parser codebase structure
2. ⏳ Identify which strategies are implemented
3. ⏳ Check if API integration exists (Catalog Items, Product Type Definitions)
4. ⏳ Verify confidence scoring implementation

### Short Term
1. ⏳ Add Product Type schema validation
2. ⏳ Implement Browse Node parent traversal
3. ⏳ Create API integration tests using TIER 1 verified schemas
4. ⏳ Remove unverified claims from documentation

### Long Term
1. ⏳ Build empirical validation dataset
2. ⏳ Test strategy multipliers against real seller outcomes
3. ⏳ Create automated validation against SP-API schemas
4. ⏳ Implement variation theme recommendations

---

## Related Documents

- [CONTEXT7-VALIDATION-LOG.md](./CONTEXT7-VALIDATION-LOG.md) - Detailed API validation queries
- [VALIDATION-REPORT.md](./VALIDATION-REPORT.md) - Full tiered validation analysis
- [perplexity-amazon-complete-research.md](../amazon-research/raw/perplexity-amazon-complete-research.md) - Source research (3,458 lines)
- [README-RESEARCH-WORKFLOWS.md](../workflow-guides/README-RESEARCH-WORKFLOWS.md) - Research extraction methods

---

**Last Updated:** 2025-10-27 09:30 BST
