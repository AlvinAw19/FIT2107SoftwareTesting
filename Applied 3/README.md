This folder contains files related to work in Applied 3.

1. Shopee, Malaysia's #1 shopping platform, offering a dynamic marketplace that bridges buyers and seller. I like about its functionality, as it has attractive page, variety of products, and always having promotion. The thing I dislike is it has too many function, making it confusing for first time user. 

2.
    1. Security:
        Explanation: protecting user data, ensuring secure transactions, preventing unauthorized access, and complying with privacy regulations. Without robust security, user trust and the platform’s reputation are at risk.
    2. Reliability:
        Explanation: performs its intended functions without unexpected failures. Users rely on the platform for buying and selling, so any disruptions or errors can lead to dissatisfaction and loss of business.
    3. Scalability:
        Explanation: Shopee’s user base grows. The platform must handle increased traffic, orders, and concurrent users during peak shopping times. Scalability directly impacts user experience and revenue.
    4. Performance:
        Explanation: Performance encompasses response time, throughput, and resource utilization. Shopee needs to provide a smooth shopping experience, quick page loads, and efficient search results. Slow performance frustrates users and affects conversion rates.
    5. Availability:
        Explanation: High availability ensures that Shopee is accessible to users whenever they need it. Downtime or service interruptions can lead to lost sales and dissatisfied customers.
    6. Maintainability:
        Explanation: Maintainability relates to how easily Shopee can be updated, fixed, or enhanced. Clean code, good documentation, and modular architecture facilitate ongoing maintenance and improvements.
    7. Testability:
        Explanation: Ensure Shopee can be easily tested to identify defects and verify that it meets its requirements.
    8. Usability:
        Explanation: Usability affects user satisfaction. Shopee’s interface should be intuitive, easy to navigate, and efficient. Clear product listings, straightforward checkout, and personalized recommendations enhance usability.
    9. Flexibility:
        Explanation: Flexibility allows Shopee to adapt to changing business needs, market trends, and technological advancements. A flexible platform can quickly incorporate new features or adjust to regulatory changes.
    10. Reusability:
        Explanation: Reusable components and well-structured code improve development efficiency. Shopee should avoid reinventing the wheel and leverage existing solutions where possible.
    11. Portability:
        Explanation: Portability ensures that Shopee works seamlessly across different devices (web, mobile app) and operating systems. Users expect consistent experiences regardless of their chosen platform.
    12. Interoperability:
        Explanation: Interoperability enables Shopee to integrate with external systems (e.g., payment gateways, logistics providers). APIs and standard protocols facilitate smooth interactions.


Notes:

Black box: dunno anything about it (help to check defined function)
White box: know everything about it (find unexpected extras)
Normally is grey approach, black first then white	

General principles for writing tests are
Test for success
Test for failure
Test edge cases
Minimise tests but maximise coverage 
Make sure each test is atomic (related)
Separate setup/teardown (separate to part by part)
Test specifics (Test whether meet the goal, make cake not ice cream)

Doctest import
Doctest.testmod() – execute to verify the work is worked
when testing, unit test
separate 
src __init__.py, calculations.py
and 
tests __init__.py, test_calculations.py
just create init so that know is python file
 
in test_calculations.py:
import unittest
from src.calculations import Calculator
class TestCalculations(unittest.TestCase):
	def test_basic_add(self):
		calc = Calculator()
		expected = 7
		actual = calc.add(3,4)
		self.assertEqual(expected, actual, “3+4 not adding”)
terminal: python3 -m unittest
m means module
if want more details, info
python3 -m unittest -v

match the structure of test to main project
File1 = testFile1


Reflection:
Test Early and Often: Integrate testing into the development process to catch issues early.
Comprehensive Coverage: Ensure all functionalities are tested, including success, failure, and edge cases.
Structured Approach: Maintain a clear and organized structure for source and test code to facilitate maintainability and scalability.



 



