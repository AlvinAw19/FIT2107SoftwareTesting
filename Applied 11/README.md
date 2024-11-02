I learned about the importance of mindset in code reviews. The week emphasized how the same code could be interpreted differently depending on whether the reviewer adopts a critical or supportive approach. I found it intriguing how this dynamic impacts team morale and overall productivity. This week also highlighted the need for clear, actionable feedback in reviews, focusing on both identifying issues and offering constructive guidance. I gained insight into the balance required in developing a review process that is both detailed and usable, enabling effective feedback without overwhelming the reviewers.

I attended the consultation session for Assignment 2, which provided valuable insights and clarifications on the assignment requirements.

and also there are guest speaker giving out speech this week, gain a lot of valuble insights


Code Review Process
This document outlines the steps for conducting a code review to ensure high-quality, maintainable code. Follow this process whether you are a reviewer or a reviewee, ensuring that both roles are clearly defined and responsibilities are met at each step.

Instructions for Reviewees
Before Requesting a Review
Self-Check:

Run all tests and ensure they pass.
Perform static analysis using tools (e.g., pylint, flake8) to catch any common coding errors or inconsistencies.
Make sure the code is formatted correctly, following the project’s coding conventions.
Document the Code:

Add relevant comments for complex sections.
Update any documentation impacted by your code changes, such as README files, inline comments, and function/method docstrings.
Prepare the Review Request:

Create a pull request (PR) or merge request (MR) in the project’s repository.
In the PR/MR description, include the following information:
Summary: Briefly describe the purpose of the code and major changes.
Testing Information: Describe how the code was tested and include any specific test cases added.
Checklist: List any remaining issues, known bugs, or edge cases to watch out for.
Notify the assigned reviewer(s) about the request.
During the Review
Be available to answer questions or clarify issues as they arise.
Take notes on any feedback received and ask for clarification if needed.
After the Review
Address Feedback:
Make necessary changes based on the reviewer's suggestions.
If you disagree with any feedback, discuss it constructively with the reviewer.
Request a Follow-Up Review:
Once changes are made, request a follow-up review if needed to ensure all issues have been addressed.
Instructions for Reviewers
Before the Review
Prepare Your Environment:
Pull the latest code and set up any dependencies.
Review the PR/MR description to understand the purpose and key details of the code.
During the Review
Review Goals:

Functionality: Confirm the code behaves as expected, covers necessary edge cases, and fulfills requirements.
Readability: Ensure the code is easy to read, follows consistent conventions, and includes helpful comments where needed.
Efficiency: Identify any inefficiencies and suggest ways to improve the code if possible.
Error Handling: Check for proper error handling and validation where appropriate.
Collect Metrics:

Run static analysis tools (e.g., pylint, flake8) to identify any style or quality issues.
Verify code coverage by checking test coverage reports.
Run performance benchmarks if required.
Provide Structured Feedback:

Use clear section headings like “Functionality,” “Readability,” and “Error Handling.”
Be specific with your feedback, providing examples when possible.
Use constructive language. Avoid language that might seem overly critical; instead, focus on improvement suggestions.
After the Review
Submit Feedback:

Post your feedback in the PR/MR comments.
If additional changes are needed, specify each area that requires updates.
Follow Up:

Once the reviewee has made changes, recheck the code if necessary to ensure all issues were addressed.
Approve the request if all feedback is satisfactorily implemented.
Feedback Guidelines
Be Constructive: Offer suggestions for improvement, not just pointing out issues.
Use Specific Examples: When possible, illustrate your points with code snippets or specific examples.
Stay Professional: Use respectful language and focus on the code, not the coder.