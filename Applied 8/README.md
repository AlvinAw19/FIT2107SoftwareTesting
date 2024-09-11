This folder contains files related to work in Applied 8.

What I have learnt:

Mocking
- Oxford Dictionary:
 	- not authentic or real, but without the intention to deceive.

Why we use mocking?
- To isolate the behaviour of the object you want to replace the other objects by mocks that simulate the behaviour of the real objects.

- An object under test may have dependencies on other (complex) objects. E.g.
	- Database calls
	- Webservices

- This is useful if the real objects are impractical to incorporate into the unit test.


How we use mocking?

We create a mock object. Once it has been created, we give it to the class that normally uses the
concrete implementation of the mocked object. This class is now using the mocked object while the tests are executed.

At first, the mock does not know how to do anything. So, before running the tests, we have to tell it exactly what to do when a certain method is called. We trigger the action on the class/method under test. During its execution,
note that the mock replaces the external component. We make assertions on the mock object, often related to its execution.

Terms in mocking:
- Fakes: is anything you add just to facilitate testing
- Stubs: gives a canned response no matter what
- Mocks: has a behaviour

Additional notes:
- As a programmer, we only test the code success and failure scenarios.
- Sometimes, our code might also change the state or produce an unintended result/error - these are what we call side effects
- For example, writing data on the hard disk.
- Raise exception or log an error.

Applied 
1. Analogies to Explain Mocking
Mocking involves simulating certain parts of a program during testing to isolate specific components. Here are a few analogies:

Stand-in actor: In movies, a stunt double (mock) stands in for the real actor (actual code) during dangerous scenes so that the production can continue smoothly.
Crash-test dummy: A dummy is used in car crash tests (mock object) instead of a real person (actual object) to test the car's safety features without harming anyone.
Fake ingredients in a recipe: When testing a cake recipe, you could use a non-edible prop (mock) to represent the real ingredients so that the focus is on the oven's temperature (system) instead of the actual taste (result).
Training wheels on a bike: When learning to ride (testing code), training wheels (mock) take the place of actual balance, allowing you to focus on pedaling (functionality).
Ridiculous analogy: Imagine testing a space shuttle's flight system using paper planes (mock), as they simulate the flight process without risking the shuttle itself.
2. Software Examples and Use of Mocking
For each software, identify how mocking might be used:

Mobile Banking App: Mocking the response from the server for balance inquiries or transactions to test the user interface without needing an actual connection to the bank’s system.
E-commerce Website: Mocking the payment gateway to verify order placement functionality without making real payments.
Weather App: Mocking weather API responses to test the app's ability to display forecasts without needing to wait for real-time data from the API.
Gaming Platform: Mocking an online multiplayer server to test the game locally without needing a live server for every test.
Email Service: Mocking email delivery services to test email generation logic without actually sending emails.
Ride-sharing App: Mocking GPS data to simulate driver locations and test routing algorithms without relying on actual GPS signals.
3. When Not to Use Mocking
Situations where mocking might not be appropriate:

Performance Testing: Mocking isn’t useful for performance tests since mocks don’t replicate the real-world conditions of a system, such as network latency or database performance.
Testing Complex Real-time Interactions: In cases like testing a multiplayer game or a real-time financial trading platform, mocks may oversimplify the system, leading to inaccurate results.
Security Testing: Mocking doesn’t help when testing real security vulnerabilities since it won’t reveal how attackers might exploit the actual system.
4. Risks of Using Mocking
Risks to be aware of when using mocking:

Over-reliance on Mocks: If tests rely too much on mocks, they might give a false sense of security, as the real system interactions are never tested.
Mocks Becoming Outdated: If the system’s API or external services change and the mocks are not updated, tests can become misleading, showing false positives or missing real issues.
Incorrect Behavior Simulation: Poorly designed mocks might simulate behavior inaccurately, leading to tests that pass even when the real system would fail.
Limited Scope: Since mocks isolate parts of the system, they might miss bugs that occur due to real-world integration issues between different components or systems.