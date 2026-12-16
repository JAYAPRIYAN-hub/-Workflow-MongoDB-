# Product Catalogue Description Writer – Test Log

**Project:** Product Catalogue Description Writer  
**Model:** Groq API – GPT-OSS 20B

## Test Cases

| Test No. | Product ID | Title ≤70 Characters | Description 60–90 Words | Exactly 5 Keywords | Unsupported Claims | Result |
|---|---|---|---|---|---|---|
| 1 | P001 | | | | | |
| 2 | P002 | | | | | |
| 3 | P003 | | | | | |
| 4 | P004 | | | | | |
| 5 | P005 | | | | | |
| 6 | P006 | | | | | |
| 7 | P007 | | | | | |
| 8 | P008 | | | | | |
| 9 | P009 | | | | | |
| 10 | P010 | | | | | |

## Edge Case Testing

1. Product with only two available attributes.
2. Product with a very long brand name.
3. Product with missing features.
4. Product with an unusually high price.
5. Product with empty CSV records.

## Testing Conclusion

Record the actual test results, errors found, and improvements made.
## Prompt Improvement

Original prompt: Basic product description instructions.

Improved prompt: Added instructions for natural language,
less repetition, consistent tone and avoiding unsupported claims.

Retesting: Tested the same 10 products before and after the change.

Result: Record whether the new prompt improved the output.