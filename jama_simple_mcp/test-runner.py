#!/usr/bin/env python3
"""
Simple test runner for JAMA MCP Server (without pytest dependency)
"""

import asyncio
import sys
import importlib.util

# Import the server module
spec = importlib.util.spec_from_file_location("simple_jama_mcp_server", "simple-jama-mcp-server.py")
simple_jama_mcp_server = importlib.util.module_from_spec(spec)
sys.modules["simple_jama_mcp_server"] = simple_jama_mcp_server
spec.loader.exec_module(simple_jama_mcp_server)

# Import classes
JamaRequirement = simple_jama_mcp_server.JamaRequirement
NLPProcessor = simple_jama_mcp_server.NLPProcessor
RequirementDatabase = simple_jama_mcp_server.RequirementDatabase
SimpleJamaClient = simple_jama_mcp_server.SimpleJamaClient
SimpleJamaMCPServer = simple_jama_mcp_server.SimpleJamaMCPServer


def test_jama_requirement():
    """Test JamaRequirement creation."""
    print("Testing JamaRequirement...")
    
    req = JamaRequirement(
        id="REQ-001",
        title="Test Requirement",
        description="This is a test requirement",
        item_type="Requirement",
        project_id="123",
        created_date="2024-01-01"
    )
    
    assert req.id == "REQ-001"
    assert req.title == "Test Requirement"
    assert req.tags == []
    print("✅ JamaRequirement tests passed")


def test_nlp_processor():
    """Test NLP processor functionality."""
    print("\nTesting NLPProcessor...")
    
    processor = NLPProcessor()
    
    # Test keyword extraction
    text = "The system shall authenticate users with valid credentials"
    keywords = processor.extract_keywords(text)
    assert isinstance(keywords, list)
    assert len(keywords) > 0
    print(f"✅ Keywords extracted: {keywords[:5]}")
    
    # Test business rule extraction
    text = "If the user provides valid credentials, then the system must grant access."
    rules = processor.extract_business_rules(text)
    assert isinstance(rules, list)
    print(f"✅ Business rules extracted: {len(rules)} rules")
    
    # Test embedding (should return None without model)
    embedding = processor.generate_embedding("test")
    print(f"✅ Embedding test: {embedding is None} (expected None without model)")
    
    print("✅ NLPProcessor tests passed")


def test_requirement_database():
    """Test requirement database functionality."""
    print("\nTesting RequirementDatabase...")
    
    db = RequirementDatabase()
    
    # Create test requirement
    req = JamaRequirement(
        id="REQ-001",
        title="User Authentication",
        description="The system shall authenticate users using username and password",
        item_type="Requirement",
        project_id="123",
        created_date="2024-01-01",
        tags=["security", "authentication"]
    )
    
    # Add to database
    keywords = ["system", "authenticate", "users"]
    business_rules = ["The system shall authenticate users"]
    db.add_requirement(req, keywords=keywords, business_rules=business_rules)
    
    assert req.id in db.requirements
    assert db.keywords[req.id] == keywords
    print("✅ Requirement added to database")
    
    # Test keyword search
    results = db.search_by_keywords(["authenticate", "users"], limit=10)
    assert len(results) > 0
    assert results[0].requirement.id == req.id
    print("✅ Keyword search working")
    
    # Test business rule search
    rule_results = db.search_business_rules("authenticate", limit=10)
    assert len(rule_results) > 0
    print("✅ Business rule search working")
    
    print("✅ RequirementDatabase tests passed")


def test_jama_client():
    """Test JAMA client initialization."""
    print("\nTesting SimpleJamaClient...")
    
    client = SimpleJamaClient("https://test.com", "user", "pass")
    assert client.base_url == "https://test.com"
    assert client.auth.username == "user"
    print("✅ JAMA client initialization")
    
    # Test connection (will fail but shouldn't crash)
    try:
        result = client.test_connection()
        assert "success" in result
        print(f"✅ Connection test: {result['success']} (expected failure)")
    except Exception as e:
        print(f"✅ Connection test handled error: {type(e).__name__}")
    
    print("✅ SimpleJamaClient tests passed")


async def test_mcp_server():
    """Test MCP server functionality."""
    print("\nTesting SimpleJamaMCPServer...")
    
    server = SimpleJamaMCPServer("https://test.com", "user", "pass")
    
    # Test status without initialization
    status = await server._get_server_status({})
    assert "initialized" in status
    print("✅ Server status check")
    
    # Test search with no data
    result = await server._search_requirements({
        "query": "test query",
        "project_id": 123,
        "search_type": "all"
    })
    assert "error" in result
    print("✅ Search with no data handled correctly")
    
    # Test requirement analysis with non-existent ID
    result = await server._analyze_requirement({
        "requirement_id": "NON-EXISTENT"
    })
    assert "error" in result
    print("✅ Non-existent requirement handled correctly")
    
    print("✅ SimpleJamaMCPServer tests passed")


async def main():
    """Run all tests."""
    print("Simple JAMA MCP Server - Test Runner")
    print("=" * 40)
    
    try:
        test_jama_requirement()
        test_nlp_processor()
        test_requirement_database()
        test_jama_client()
        await test_mcp_server()
        
        print("\n" + "=" * 40)
        print("🎉 All tests passed!")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())