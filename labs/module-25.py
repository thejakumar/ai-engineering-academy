# Academy module 25: Prompt engineering
# A bookstore assistant writing consistent inventory answers
template='Answer using only evidence. Return unknown when evidence is missing. Evidence: {evidence}. Question: {question}'
cases=[('Stock is 5.','How many in stock?','5'),('No stock evidence.','How many in stock?','unknown')]
def local_fixture(evidence):
    return '5' if evidence=='Stock is 5.' else 'unknown'
for evidence,question,expected in cases:
    prompt=template.format(evidence=evidence,question=question)
    answer=local_fixture(evidence)
    assert answer==expected
    print({'prompt_version':'v1','prompt':prompt,'answer':answer})
# This fixture tests contracts; replace it with a model to evaluate prompting behavior.
