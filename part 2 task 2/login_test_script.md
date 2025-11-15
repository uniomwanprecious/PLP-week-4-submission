## AI Automated Testing: Task 2 Deliverables

### 1. Analysis: How AI Improves Test Coverage Compared to Manual Tesxting

AI significantly improves test coverage by fundamentally shifting testing from a reactive, brittle process to a proactive, resilient one. Traditional manual testing and older scripted frameworks are limited by human cognitive bias, often failing to explore complex edge cases or new code paths. AI algorithms overcome this by analyzing application structure and user behavior data to proactively generate new test scenarios, thereby achieving deeper functional coverage.

Crucially, AI-powered tools like Testim leverage machine learning for self-healing tests. When developers introduce minor UI changes—such as updating an element's ID or its location—AI automatically re-locates the element and updates the test script. This drastically reduces maintenance overhead, ensuring that test scripts remain current and valid. This high resilience prevents tests from being decommissioned due to frequent failures, consistently maintaining superior test coverage across continuous integration/continuous deployment (CI/CD) pipelines.

---

### 2. Test Script: Valid Login Test Case

| Step | Action Type | Element Target | Data/Assertion | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Navigate | Base URL | https://academy.powerlearnprojectafrica.org/login | Start on the login page. |
| 2 | Type | Email Input Field | invalid@test.com | Enter invalid username. |
| 3 | Type | Password Input Field | wrong_password | Enter invalid password. |
| 4 | Click | Sign In Button | N/A | Submit the form. |
| 5 | **Validation** | Error Message Element | Assert Text = 'Invalid credentials' | **Confirm correct error message is displayed.** |

---

### 3. Test Script: Invalid Login Test Case

| Step | Action Type | Element Target | Data/Assertion | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Navigate | Base URL | https://academy.powerlearnprojectafrica.org/login | Start on the login page. |
| 2 | Type | Email Input Field | invalid@test.com | Enter invalid username. |
| 3 | Type | Password Input Field | wrong_password | Enter invalid password. |
| 4 | Click | Sign In Button | N/A | Submit the form. |
| 5 | **Validation** | Error Message Element | Assert Text = 'Invalid credentials' | **Confirm correct error message is displayed.** |

---


