## Logical Reasoning Engine - Week Task

### Knowledge Base
Family tree KB with 11 facts (parent, male, female) and 2 rules (grandparent, ancestor).

### Tools Used
- SWI-Prolog (interactive queries)
- pyswip (Python bridge to SWI-Prolog)

### Queries Run
| Query | SWI-Prolog Result | Python Result |
|-------|-------------------|---------------|
| parent(tom, bob) | true | True |
| grandparent(tom, ann) | true | True |
| grandparent(X, jim) | X = bob | [{'X': 'bob'}] |
| ancestor(tom, jim) | true | True |
| all children of tom | bob, liz | [{'X': 'bob'}, {'X': 'liz'}] |

### Results
Both environments returned identical results
