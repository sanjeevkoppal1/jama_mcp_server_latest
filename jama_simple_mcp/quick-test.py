#!/usr/bin/env python3
"""Quick functionality test for JAMA MCP Server"""

import importlib.util
import sys

# Import the server module
spec = importlib.util.spec_from_file_location("simple_jama_mcp_server", "simple-jama-mcp-server.py")
simple_jama_mcp_server = importlib.util.module_from_spec(spec)
sys.modules["simple_jama_mcp_server"] = simple_jama_mcp_server
spec.loader.exec_module(simple_jama_mcp_server)

def main():
    print("🧪 Quick JAMA MCP Server Test")
    print("=" * 35)
    
    # Test 1: Basic classes
    print("\n1. Testing basic classes...")
    req = simple_jama_mcp_server.JamaRequirement(
        id="REQ-001",
        title="Test",
        description="Test requirement",
        item_type="Requirement",
        project_id="123",
        created_date="2024-01-01"
    )
    print(f"✅ JamaRequirement: {req.id}")
    
    # Test 2: NLP Processor (without model loading)
    print("\n2. Testing NLP processor...")
    processor = simple_jama_mcp_server.NLPProcessor()
    
    # Test keyword extraction (works without spaCy)
    keywords = processor.extract_keywords("The system shall authenticate users")
    print(f"✅ Keywords: {keywords[:3]}")
    
    # Test business rule extraction
    rules = processor.extract_business_rules("If user is valid, then grant access")
    print(f"✅ Business rules: {len(rules)} found")
    
    # Test 3: Database
    print("\n3. Testing database...")
    db = simple_jama_mcp_server.RequirementDatabase()
    db.add_requirement(req, keywords=keywords, business_rules=rules)
    print(f"✅ Database: {len(db.requirements)} requirements stored")
    
    # Test 4: JAMA Client
    print("\n4. Testing JAMA client...")
    client = simple_jama_mcp_server.SimpleJamaClient("https://test.com", "user", "pass")
    print(f"✅ Client: {client.base_url}")
    
    # Test 5: MCP Server
    print("\n5. Testing MCP server...")
    server = simple_jama_mcp_server.SimpleJamaMCPServer("https://test.com", "user", "pass")
    print(f"✅ Server: {server.server.name}")
    
    print("\n" + "=" * 35)
    print("🎉 All basic tests passed!")
    print("\nNote: Full functionality requires:")
    print("- Valid JAMA credentials")
    print("- spaCy model: python -m spacy download en_core_web_sm")
    print("- sentence-transformers: pip install sentence-transformers")

if __name__ == "__main__":
    main()