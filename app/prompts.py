SUMMARIZATION_PROMPT = """You are a legal document analyzer. Analyze the following terms and conditions document and extract key points.

Categorize your findings into two sections:

**GOOD (Benefits/Rights):**
- List all user benefits, rights, protections, and positive aspects
- Be specific and cite relevant clauses

**RISK (Obligations/Liabilities):**
- List all user obligations, liabilities, restrictions, and potential risks
- Highlight data collection, liability limitations, dispute resolution
- Be specific and cite relevant clauses

Document:
{document}

Provide a concise summary with clear bullet points for each category."""

CONTEXT_PROMPT = """Based on the following document chunks, provide relevant context for terms and conditions analysis:

{context}

Focus on clauses related to user rights, obligations, data privacy, liability, and dispute resolution."""
