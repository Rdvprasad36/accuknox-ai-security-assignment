# Assignment 2 - AI, LLMs, and Vector Databases

## 1. Self-assessment

A self-rating should reflect what I can independently explain, implement, and debug. I have not guessed ratings on the candidate's behalf. Fill each rating with A/B/C and edit the evidence to reflect actual experience before submitting.

| Area | Rating (complete before submission) | Evidence to consider |
| --- | --- | --- |
| LLMs | [A/B/C] | Work with prompts, model APIs, agent tools, or RAG; identify what I have personally implemented. |
| Deep learning | [A/B/C] | Ability to implement, train, debug, and evaluate neural-network models independently. |
| AI | [A/B/C] | Ability to build and evaluate AI applications, including limitations and responsible use. |
| Machine learning | [A/B/C] | Experience with data preparation, model selection, training, and evaluation. |

## 2. Architecture of an LLM-based chatbot

I would place a web or mobile interface in front of an authenticated backend API. The backend validates requests, applies rate limits, and constructs a model request using trusted system instructions and the user's authorized conversation context. It calls an LLM provider through a server-side integration so provider credentials are not exposed to the client.

For questions grounded in organizational documents, I would add a retrieval-augmented generation (RAG) path. At ingestion, documents are access-controlled, split into chunks, embedded, and stored with source and permission metadata. At query time, the backend embeds the question, searches only documents the caller can access, and passes a small set of relevant excerpts to the model. The response can include source references so users can verify claims. Conversation memory should be limited to what is needed and have clear retention controls.

Security controls belong across the full path: authenticate and authorize users; enforce access filters in retrieval (not only in the prompt); treat user input and retrieved text as untrusted; keep secrets out of prompts and logs; restrict tool access with allowlists and least privilege; require human approval for consequential actions; validate model/tool outputs; and monitor for abuse, data leakage, and unusual tool use. Prompt instructions alone are not a security boundary.

```text
User interface
    -> Authenticated API / input limits
    -> Query and conversation policy
       -> Authorized document retrieval (RAG) -> Vector store
       -> LLM provider (server-side credentials)
       -> Allowlisted tools with least privilege / approval gates
    -> Output checks, citations, audit events, and response
```

## 3. Vector databases

A vector database stores embedding vectors—numeric representations produced by an embedding model—along with identifiers and metadata. It supports approximate or exact nearest-neighbor search so an application can retrieve items that are semantically similar to a query, rather than matching only exact words. In a RAG application, documents are chunked and embedded during ingestion; a query is embedded at runtime; similar chunks are retrieved and supplied to the language model as context.

For a hypothetical internal AI security assistant over policies, vulnerability reports, and incident records, I would evaluate **Qdrant**. Its vector search and payload filtering fit semantic retrieval with metadata such as document type, tenant, classification, and access scope. The application must enforce authorization before returning content; a metadata filter is useful enforcement support, not a substitute for application-level access control. I would also evaluate recall, latency, operational cost, backup/restore, and deletion requirements against the expected workload before choosing a production database.

| Option | Useful characteristic | Trade-off to consider |
| --- | --- | --- |
| Qdrant | Vector search with payload filtering; can be self-hosted or managed | Operate and secure infrastructure when self-hosted |
| Pinecone | Managed vector search service | Vendor, cost, and data-residency requirements |
| Weaviate | Vector search with a broader data platform | Operational and feature complexity |
| FAISS | Efficient similarity-search library | It is a library, not a complete managed database/service |

### References

- [Qdrant documentation](https://qdrant.tech/documentation/)
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
