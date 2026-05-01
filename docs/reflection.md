# Reflection

This project helped me understand how AI can support an engineering workflow without replacing the engineer's judgment. AI was useful for quickly creating a project structure, suggesting test cases, and helping me write documentation. However, I still had to decide what problem to solve, whether the algorithm was appropriate, and whether the code was simple enough to defend during a review.

One challenge was choosing the right level of complexity. A machine learning model might look more impressive, but it would also make the project harder to explain and harder to test. I chose a rolling z-score method because it is transparent: the system compares each new sensor reading against recent history and flags large changes. This makes the result easier to validate.

An ethical issue is that anomaly detection can create false alarms or miss real problems. If this were used in a real system, the output should not be treated as an automatic final decision. A human engineer should review the report, and the system should be tested against real operating data.

Overall, AI helped me move faster, but the important engineering decisions still required human review.
