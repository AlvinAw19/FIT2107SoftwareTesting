What I have learnt:
Strategies for white box testing

Statement coverage 
pros:
- Every line of code has been executed
- Easy to measure
- Easy to understand
- Easy to improve

cons: 
 - The same line of code can be executed in multiple ways (e.g., conditions, loops)
 - Can lead to overconfidence
 - Risk focusing too much on getting to 100%

Branch/decision coverage
pros:
More meaningful than pure
statement coverage
- Easy to measure
- Easy to understand
- Easy to improve

cons:
- Doesn’t consider the elements of a decision
- Can lead to overconfidence
- Risk focusing too much on getting to 100%
- Doesn’t work if there aren’t any branches

Condition coverage 
pros:
- More meaningful than decision coverage
- Easy to measure
- Easy to improve

cons:
- Can result in some redundant tests given the overall functionality
- Can lead to overconfidence
- Risk focusing too much on getting to 100%
- Doesn’t work if there aren’t any branches

Condition/decision coverage 
pros:
- More meaningful than either on its own
- Easy to measure
- Easy to improve

cons:
- Can result in some redundant tests given the overall functionality
- Can lead to overconfidence
- Risk focusing too much on getting to 100%
- Doesn’t work if there aren’t any branches



Applied
statement coverage, basically all the lines even if else no run, the return False also need to consider
branch/decision = if, else, if else not written also need to be counted
condition coverage = how many variable, and then basically every variable has a if and a else, so x2
total coverage = statement + branch + condition / statement + branch + condition
