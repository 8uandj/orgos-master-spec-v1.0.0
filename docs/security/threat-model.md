# Threat model
Threats: prompt injection, memory poisoning, credential leakage, workspace escape, approval bypass, duplicate external effects, provider limit evasion. Controls: deny by default, OS/provider sandbox, scoped retrieval, secret redaction, exact approval binding, idempotency and human review. Concrete sandbox/backend unverified; block live execution until validated.
