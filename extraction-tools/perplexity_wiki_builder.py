#!/usr/bin/env python3
"""
PERPLEXITY RESEARCH WIKI BUILDER
Converts Perplexity Q&A threads into structured wiki documentation

Usage: python3 perplexity_wiki_builder.py input.rtf [output_dir]
"""

import re
import json
import sys
from pathlib import Path
from urllib.parse import urlparse
from collections import defaultdict

def rtf_to_text_simple(rtf_content):
    """Simple RTF to text converter - no external dependencies"""
    
    # Remove RTF header
    text = re.sub(r'{\\rtf1.*?}', '', rtf_content, count=1)
    
    # Convert RTF paragraph marks to newlines first
    text = text.replace('\\par', '\n')
    text = text.replace('\\line', '\n')
    
    # Remove RTF commands but keep content
    text = re.sub(r'\\[a-z]+[0-9]*\s*', ' ', text)
    
    # Remove hex codes  
    text = re.sub(r'\\\'[0-9a-f]{2}', '', text)
    
    # Remove curly braces
    text = text.replace('{', '').replace('}', '')
    
    # Clean Unicode
    text = text.replace('\u201c', '"').replace('\u201d', '"')
    text = text.replace('\u2018', "'").replace('\u2019', "'")
    text = text.replace('\u2013', '-').replace('\u2014', '--')
    
    # Clean whitespace but preserve line breaks
    text = re.sub(r'[ \t]+', ' ', text)  # Multiple spaces to single
    text = re.sub(r'\n\s+', '\n', text)  # Remove spaces after newlines
    text = re.sub(r'\n{3,}', '\n\n', text)  # Max 2 newlines
    
    return text.strip()


def clean_rtf_text(file_path):
    """Extract and clean text from RTF file"""
    print(f"📄 Reading RTF file: {file_path}")
    
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        rtf_content = f.read()
    
    # Convert RTF to plain text (built-in parser)
    text = rtf_to_text_simple(rtf_content)
    
    # Additional cleaning
    text = re.sub(r'\n\s*\n\s*\n+', '\n\n', text)  # Multiple newlines to double
    text = text.strip()
    
    print(f"✅ Extracted {len(text):,} characters")
    return text


def extract_qa_pairs(text):
    """Extract Q&A pairs from Perplexity text"""
    print("🔍 Extracting Q&A pairs...")
    
    qa_pairs = []
    
    # Primary pattern for "Q: ... A: ..." format  
    # Updated to better handle paragraph breaks
    pattern = r'(?:^|\n)\s*Q:\s*(.+?)\s*\n+\s*A:\s*(.+?)(?=\n\s*Q:|\n\s*Sources?:|\Z)'
    
    matches = re.findall(pattern, text, re.MULTILINE | re.DOTALL | re.IGNORECASE)
    
    if matches:
        print(f"  Found {len(matches)} Q&A pairs with Perplexity format")
        for q, a in matches:
            q = q.strip()
            a = a.strip()
            
            # Remove "Sources:" section from answer if present
            a = re.split(r'\n\s*Sources?:', a)[0].strip()
            
            if len(q) > 10 and len(a) > 20:
                qa_pairs.append({
                    'question': q,
                    'answer': a
                })
    
    # Fallback: Try numbered format "1. ... Answer: ..."
    if not qa_pairs:
        print("  Trying numbered format...")
        pattern2 = r'(?:^|\n)\s*\d+\.\s*(.+?)\s*\n+(.+?)(?=\n\s*\d+\.|\Z)'
        matches2 = re.findall(pattern2, text, re.MULTILINE | re.DOTALL)
        
        for q, a in matches2:
            q = q.strip()
            a = a.strip()
            if len(q) > 10 and len(a) > 20:
                qa_pairs.append({'question': q, 'answer': a})
    
    # Deduplicate by question
    seen = set()
    unique_qa = []
    for qa in qa_pairs:
        q_key = qa['question'].lower()[:100]
        if q_key not in seen:
            seen.add(q_key)
            unique_qa.append(qa)
    
    print(f"✅ Extracted {len(unique_qa)} Q&A pairs")
    return unique_qa


def extract_sources(text):
    """Extract all URLs from text"""
    print("🔗 Extracting sources...")
    
    # URL pattern
    url_pattern = r'https?://[^\s\)\]\>\"\']+'
    urls = re.findall(url_pattern, text)
    
    # Clean and deduplicate
    sources = []
    seen = set()
    
    for url in urls:
        # Clean trailing punctuation
        url = re.sub(r'[.,;:]+$', '', url)
        
        if url not in seen and len(url) > 15:
            seen.add(url)
            
            try:
                parsed = urlparse(url)
                domain = parsed.netloc.replace('www.', '')
                
                sources.append({
                    'url': url,
                    'domain': domain
                })
            except:
                continue
    
    print(f"✅ Found {len(sources)} unique sources")
    return sources


def build_wiki_structure(qa_pairs, sources, output_dir):
    """Build complete wiki directory structure"""
    print(f"\n🏗️  Building wiki at: {output_dir}")
    
    output_path = Path(output_dir)
    articles_path = output_path / 'articles'
    
    # Create directories
    output_path.mkdir(parents=True, exist_ok=True)
    articles_path.mkdir(exist_ok=True)
    
    # Group sources by domain
    sources_by_domain = defaultdict(list)
    for source in sources:
        sources_by_domain[source['domain']].append(source['url'])
    
    # 1. Create INDEX.md
    print("📑 Creating INDEX.md...")
    index_content = f"""# Research Wiki

**{len(qa_pairs)} Articles** | **{len(sources_by_domain)} Source Domains** | **{len(sources)} Total Citations**

## Questions & Answers

"""
    
    for i, qa in enumerate(qa_pairs, 1):
        slug = create_slug(qa['question'])
        index_content += f"{i}. [{qa['question']}](./articles/{i:03d}-{slug}.md)\n"
    
    index_content += f"\n---\n\n[📚 View All Sources](./SOURCES.md) | [📊 Statistics](./stats.json)\n"
    
    (output_path / 'INDEX.md').write_text(index_content, encoding='utf-8')
    
    # 2. Create individual articles
    print(f"📝 Creating {len(qa_pairs)} article files...")
    for i, qa in enumerate(qa_pairs, 1):
        slug = create_slug(qa['question'])
        
        article_content = f"""# {qa['question']}

{qa['answer']}

---

**Navigation:** [← Back to Index](../INDEX.md) | Article {i}/{len(qa_pairs)}
"""
        
        article_file = articles_path / f"{i:03d}-{slug}.md"
        article_file.write_text(article_content, encoding='utf-8')
    
    # 3. Create SOURCES.md
    print("📚 Creating SOURCES.md...")
    sources_content = f"""# Source Index

**{len(sources_by_domain)} domains** | **{len(sources)} total URLs**

"""
    
    # Sort by frequency
    for domain, urls in sorted(sources_by_domain.items(), key=lambda x: len(x[1]), reverse=True):
        sources_content += f"\n## {domain} ({len(urls)} references)\n\n"
        
        # Show first 20 URLs per domain
        for url in sorted(set(urls))[:20]:
            sources_content += f"- {url}\n"
        
        if len(urls) > 20:
            sources_content += f"\n*... and {len(urls) - 20} more*\n"
    
    (output_path / 'SOURCES.md').write_text(sources_content, encoding='utf-8')
    
    # 4. Create stats.json
    print("📊 Creating stats.json...")
    stats = {
        'articles': len(qa_pairs),
        'sources': len(sources),
        'domains': len(sources_by_domain),
        'top_domains': [
            {'domain': d, 'count': len(u)} 
            for d, u in sorted(sources_by_domain.items(), key=lambda x: len(x[1]), reverse=True)[:10]
        ]
    }
    
    (output_path / 'stats.json').write_text(json.dumps(stats, indent=2), encoding='utf-8')
    
    return stats


def create_slug(text):
    """Create URL-friendly slug from text"""
    slug = text.lower()
    slug = re.sub(r'[^\w\s-]', '', slug)
    slug = re.sub(r'[\s_]+', '-', slug)
    slug = slug[:60]  # Limit length
    return slug.strip('-')


def main():
    """Main execution"""
    print("="*70)
    print("PERPLEXITY RESEARCH WIKI BUILDER".center(70))
    print("="*70 + "\n")
    
    # Parse arguments
    if len(sys.argv) < 2:
        print("❌ ERROR: No input file specified")
        print("\nUsage: python3 perplexity_wiki_builder.py input.rtf [output_dir]\n")
        print("Example:")
        print("  python3 perplexity_wiki_builder.py research.rtf")
        print("  python3 perplexity_wiki_builder.py research.rtf ./my-wiki\n")
        sys.exit(1)
    
    input_file = Path(sys.argv[1])
    output_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else Path('perplexity-wiki')
    
    # Validate input
    if not input_file.exists():
        print(f"❌ ERROR: File not found: {input_file}")
        sys.exit(1)
    
    try:
        # Process
        text = clean_rtf_text(input_file)
        qa_pairs = extract_qa_pairs(text)
        sources = extract_sources(text)
        
        if not qa_pairs:
            print("\n⚠️  WARNING: No Q&A pairs found!")
            print("    The RTF file may not contain Perplexity-style Q&A format")
            sys.exit(1)
        
        stats = build_wiki_structure(qa_pairs, sources, output_dir)
        
        # Success summary
        print("\n" + "="*70)
        print("✅ WIKI GENERATION COMPLETE".center(70))
        print("="*70 + "\n")
        
        print(f"📊 Statistics:")
        print(f"   Articles Created: {stats['articles']}")
        print(f"   Sources Indexed: {stats['sources']}")
        print(f"   Domains Covered: {stats['domains']}")
        
        print(f"\n📂 Output Location:")
        print(f"   {output_dir.absolute()}")
        
        print(f"\n🚀 Get Started:")
        print(f"   open {output_dir / 'INDEX.md'}")
        print()
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
