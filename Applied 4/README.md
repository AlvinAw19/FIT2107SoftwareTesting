Notes for what we learnt 




Random testing:

pros:
 - Easy to understand
 - Easy to implement
 - Completely unbiased
 - Good if you don’t understand
the spec or have incomplete
information

cons:
 - Can require a lot of tests to
find a bug
 - Might never find bugs
 - Inefficient use of time and
resources

decision tables we map out all possible decisions

pros:
Easy to understand
 - Easy to implement
 - Exhaustive
 - Helps spot gaps in
requirements
 - Good for testing interactions
between conditions

cons:
 - Could result in a ridiculous
number of test cases
 - Not efficient to run
 - Time consuming to implement
 - Not always feasible to map an
input to a decision


Category partition testing checks categories of inputs

pros:
 - Easy to understand
 - Great coverage
 - Handles inputs with discrete
options well

cons:
 - Relies on appropriate
categorisation of inputs
 - Not possible with every kind of
input
 - Number of test cases can
explode exponentially

Equivalence partitioning helps us narrow down cases

pros:
 - Easy to understand
 - Can significantly reduce your
total number of test cases
 - Fairly good effort to value ratio

cons:
 - Relies on selecting reasonable
partitions
 - Could miss something
important
 - Can still result in a lot of test
cases

Boundary value analysis helps cover edge cases

pros:
 - Checks high risk inputs
 - Small number of high value
tests

cons:
 - Only checks boundary values
 - Relies on good identification of
boundaries

"Black box testing techniques are trade-offs between coverage and feasibility"