# ML Assessment - Question 1

## Question

In KeaBuilder, we may want to match similar user inputs such as leads or prompts.
Create a small system that:

- Takes 3-5 sample inputs (text or dummy vectors)
- Finds the most similar input to a given query

Requirements:

- Use simple similarity logic such as cosine similarity
- Return the top match
- Keep it minimal, a script or small API is enough

## Answer

I implemented a minimal Python script that:

- stores 5 sample text inputs
- tokenizes each input
- converts them into simple term-frequency vectors
- computes cosine similarity between the query and each candidate
- returns the top match plus all scores

This is enough for lightweight use cases like matching similar leads, prompts, or user requests inside KeaBuilder.

### Example

Query:

```text
I want a funnel to collect webinar signups
```

Top match:

```json
{
  "input": "Looking for an automated funnel for webinar leads",
  "score": 0.3086
}
```

### Files

- Implementation: [ml_similarity_demo.py](./ml_similarity_demo.py)
- Sample output: [ml_sample_output.json](./ml_sample_output.json)

### Run

```powershell
python assessment/ml_similarity_demo.py
```
