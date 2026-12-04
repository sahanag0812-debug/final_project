# final_project
# Scholarship Shortlist

### CISC 121 — Final Project

**A Python application that uses Merge Sort to rank scholarship applicants through an interactive, step-by-step simulation.**

## Project Overview

Scholarship Shortlist is an interactive application designed to help organize and rank scholarship applicants based on their academic performance, volunteer experience, and essay scores.

The application calculates a weighted final score for each applicant, then uses a manually implemented Merge Sort algorithm to rank applicants from highest to lowest score. Users can manage the applicant pool, follow the sorting process through an interactive simulation, and view the complete ranking alongside a customizable Top N shortlist.

The project uses Python for the scoring and sorting logic and Gradio to create the graphical user interface.

## Chosen Problem: Scholarship Shortlist

The problem selected for this project is the Scholarship Shortlist scenario from the CISC 121 Project Guidelines.

The application works with a list of scholarship applicants. Each applicant has the following information:

| Attribute       | Data type | Description                          |
| --------------- | --------- | ------------------------------------ |
| Applicant ID    | Integer   | Unique identifier for each applicant |
| Name            | String    | Applicant's full name                |
| GPA             | Float     | Academic average on a 4.0 scale      |
| Volunteer Hours | Integer   | Total volunteer hours completed      |
| Essay Score     | Number    | Essay evaluation score out of 100    |
| Final Score     | Float     | Calculated weighted score out of 100 |

The application begins with a sample dataset of ten applicants. However, users can edit existing records, add new applicants, or reset the dataset to its original values.

### Weighted scoring formula

Before sorting, the application calculates a final score for every applicant. The formula assigns different weights to the three evaluation criteria:

- **GPA: 40%**
- **Volunteer Hours: 20%**
- **Essay Score: 40%**

The final score is calculated using:
<p align="center">
  <strong>Final Score</strong> =
  (GPA / 4.0 × 40) +
  (min(Volunteer Hours, 100) / 100 × 20) +
  (Essay Score / 100 × 40)
</p>
The result is rounded to two decimal places and expressed out of 100.

Volunteer hours are capped at 100 for scoring purposes. This means an applicant with 120 volunteer hours receives the same volunteer component score as an applicant with 100 hours. This assumption prevents volunteer hours from contributing more than their assigned 20% of the total score.

The weighting system assumes that academic achievement and the quality of an applicant's essay are equally important, while volunteer experience contributes a smaller portion of the overall evaluation.

**Example:** An applicant with a GPA of 3.80, 80 volunteer hours, and an essay score of 90 would receive:

[
(3.80/4.0 \times 40)+(80/100 \times 20)+(90/100 \times 40)
\= 90
]

Their final score would therefore be **90.00/100**.

### Why Merge Sort was chosen

Merge Sort is appropriate for this problem because the application needs to rank a collection of applicants according to their calculated final scores.

The applicant pool can contain multiple records, and the order of the original records does not determine their final ranking. Merge Sort does not require the input list to be ordered beforehand. Instead, it repeatedly divides the list into smaller groups, sorts those groups, and combines them into a fully ordered list.

There are several reasons this algorithm fits the problem:

1. **Efficiency:** Merge Sort has a time complexity of (O(n\log n)), making it efficient for ranking larger applicant pools compared with simpler algorithms such as Bubble Sort.
2. **Divide-and-conquer structure:** Its repeated division and merging operations make it particularly suitable for a visual simulation. Users can follow how an unsorted applicant pool gradually becomes an ordered ranking.
3. **Consistent results:** Merge Sort produces a complete ranking based on the calculated scores, allowing the application to display both the full ranking and the highest-scoring applicants.
4. **Stability:** The implementation preserves the original relative order of applicants with equal final scores. This avoids arbitrarily changing the order of applicants whose calculated scores are tied.

The algorithm is implemented manually in Python. The sorting process does not rely on Python's built-in `sorted()` function, `list.sort()`, or another library sorting implementation.

## Preconditions and Input Validation

Merge Sort does not require the applicant list to be sorted before the algorithm begins. It can process an unsorted list directly.

However, the application relies on several conditions to ensure that the input is valid and that the scoring formula can be applied correctly.

| Preconditions                                           | How the application handles them                                                   |
| ------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| The applicant pool must contain at least one applicant. | Empty applicant pools are rejected.                                                |
| Every applicant must have a name.                       | Names are checked to ensure they are not empty.                                    |
| GPA must be between 0 and 4.0.                          | Values outside this range are rejected.                                            |
| Volunteer hours cannot be negative.                     | Negative values are rejected. The interface requires whole-number volunteer hours. |
| Essay scores must be between 0 and 100.                 | Values outside this range are rejected.                                            |
| Applicant IDs must be positive whole numbers.           | Invalid IDs are rejected.                                                          |
| Applicant IDs must be unique.                           | Duplicate IDs are detected and rejected.                                           |
| Applicant scores must be numeric.                       | Non-numeric values are rejected before scoring.                                    |

These checks are performed when users add applicants, save table changes, or submit the applicant pool for ranking.

If an entry is invalid, the application displays an error message and asks the user to correct the information. The sorting process only proceeds once the applicant information has passed validation.

**Important:** The input list does not need to be in ascending or descending order. Merge Sort handles the ordering internally.

## Problem Breakdown and Computational Thinking

The application was planned using the four pillars of computational thinking: decomposition, pattern recognition, abstraction, and algorithm design.

### a. Decomposition

The overall problem of ranking scholarship applicants can be divided into smaller tasks:

1. **Collect applicant information:** Store each applicant's ID, name, GPA, volunteer hours, and essay score.
2. **Validate the input:** Check that all applicant records contain valid information.
3. **Calculate final scores:** Apply the weighted scoring formula to each applicant.
4. **Divide the applicant list:** Recursively split the list into smaller halves until each group contains one applicant or no applicants.
5. **Compare applicants:** Compare the first remaining applicant in each sorted half using their final scores.
6. **Select applicants:** Move the applicant with the higher score into the merged list.
7. **Merge the groups:** Continue comparing and selecting until all applicants have been combined into one sorted list.
8. **Display the results:** Show the complete ranking and allow users to select how many top applicants they want to shortlist.

Breaking the problem into these smaller tasks makes the program easier to implement, understand, and test.

### b. Pattern Recognition

Merge Sort repeatedly follows the same divide-and-conquer pattern.

- The applicant list is repeatedly divided into two smaller halves.
- Once the smaller groups are created, the algorithm compares the first remaining applicant in each half.
- The applicant with the higher final score is selected first.
- This comparison and selection process repeats until one half has no remaining applicants.
- The remaining applicants are then added to the merged group.

The same operations are applied recursively to different sections of the list. Recognizing this repeated pattern allows the algorithm to use the same merging procedure at multiple levels rather than requiring a separate solution for every group.

The algorithm also follows a consistent rule when scores are equal: it selects the applicant from the left half first. This preserves the original relative order of tied applicants.

### c. Abstraction

The application contains more information than a user needs to understand the sorting algorithm. Abstraction allows the interface to focus on the most important operations while keeping the underlying implementation details in the Python code.

**Information shown to the user:**

- The names and scores of applicants being compared.
- The two groups created during a divide operation.
- The applicant selected during each comparison.
- The contents of a group after it has been merged.
- The current simulation step and overall progress.
- The final ranking and recommended Top N applicants.

**Information hidden from the user:**

- Internal variable assignments and index updates.
- Recursive function calls and the full call stack.
- Temporary list-copying operations.
- The detailed implementation of the scoring and validation functions.

These details are necessary for the program to work but are not required to understand the main logic of Merge Sort. Instead, the interface translates the algorithm's operations into short explanations that a non-expert can follow.

### d. Algorithm Design

The application follows an input → processing → output structure.

**Input:**

- Users enter applicant information through the Gradio interface.
- Existing applicant records can be edited in the table.
- New applicants can be added through the input fields.
- The application validates the information before processing.

**Processing:**

- The application calculates each applicant's weighted final score.
- The manually implemented Merge Sort algorithm divides and merges the applicant records.
- Each major algorithm operation is recorded in a list of simulation events.
- The final applicant list is ranked from highest to lowest score.

**Output:**

- Users can follow the sorting process through the interactive visualization.
- The complete ranking is displayed in a results table.
- Users can adjust the Top N slider to display their preferred number of recommended applicants.

### Flowchart

The following flowchart summarizes the application's overall process:

```mermaid
flowchart TD
    A([Start]) --> B[Open Scholarship Shortlist]
    B --> C[Enter or Edit Applicant Information]
    C --> D{Is Input Valid?}
    D -- No --> E[Display Error Message]
    E --> C
    D -- Yes --> F[Calculate Weighted Final Scores]
    F --> G[Begin Merge Sort]
    G --> H{Does List Contain 0 or 1 Item?}
    H -- No --> I[Divide List into Two Halves]
    I --> J[Recursively Sort Each Half]
    J --> K[Compare First Remaining Applicants]
    K --> L[Select Higher Scoring Applicant]
    L --> M{Are Both Halves Empty?}
    M -- No --> K
    M -- Yes --> N[Merge Sorted Groups]
    N --> O{Is the Entire List Sorted?}
    O -- No --> N
    O -- Yes --> P[Display Full Ranking]
    H -- Yes --> P
    P --> Q[Display Top N Shortlist]
    Q --> R([End])
```

## Algorithm Implementation

The application is written in Python and uses a manually implemented, recursive Merge Sort algorithm.

### a. Scoring applicants

The `calculate_score(applicant)` function calculates an applicant's final score using the weighted formula described above.

The `add_scores(applicants)` function creates a new list containing copies of the applicant records and adds a `final_score` value to each record. This keeps the original applicant records unchanged.

### b. Merge Sort

The main sorting function is `merge_sort(applicants)`.

It uses a recursive helper function called `divide_and_merge()` and a merging function called `merge()`.

The algorithm works as follows:

**Step 1 — Base case**

If a list contains zero or one applicant, it is already sorted. The function returns a copy of that list.

**Step 2 — Divide**

The list is divided into two halves using its midpoint:

```python
middle = len(records) // 2

left_half = records[:middle]
right_half = records[middle:]
```

**Step 3 — Recursive sorting**

Each half is passed back into `divide_and_merge()` until all groups contain at most one applicant.

**Step 4 — Compare and merge**

The `merge()` function compares the first remaining applicant in the left and right groups. It selects the applicant with the higher final score and adds that applicant to the merged list.

The comparison is performed using:

```python
if left_score >= right_score:
    chosen = left_applicant
    left_index += 1
else:
    chosen = right_applicant
    right_index += 1
```

The use of `>=` is important because it preserves the original relative order of applicants when their scores are equal.

**Step 5 — Complete the merge**

Once one group has no remaining applicants, all remaining applicants from the other group are added to the merged list.

The merged group is now sorted from highest to lowest score.

This process repeats until all groups have been combined into one fully ranked applicant list.

### c. Algorithm complexity

For an applicant pool containing (n) records:

| Complexity        | Explanation                    |
| ----------------- | ------------------------------ |
| Best-case time    | (O(n\log n))                   |
| Average-case time | (O(n\log n))                   |
| Worst-case time   | (O(n\log n))                   |
| Auxiliary space   | (O(n)) for the merging process |
| Recursion depth   | (O(\log n))                    |

Merge Sort consistently divides the list into approximately equal halves, then processes each applicant during the merging stages. This gives it a time complexity of (O(n\log n)) regardless of the original ordering of the applicant pool.

The application also stores a trace of the algorithm's operations for the visualization. This trace requires additional memory proportional to the number of recorded events.

## Graphical User Interface and Simulation

The application uses **Gradio** to create an interactive graphical user interface. It is divided into three main screens.

### a. Applicant Management

The first screen allows users to manage the applicant pool before sorting begins.

Users can:

- View the current applicant dataset.
- Edit applicant information directly in the table.
- Save table changes.
- Add a new applicant using the input fields.
- Reset the dataset to the original ten applicants.
- Submit the applicant pool to begin the ranking process.

The interface validates user input and displays helpful error messages when information is invalid.

### b. Merge Sort Visualization

The second screen allows users to explore the sorting algorithm one event at a time.

Each operation is recorded during the execution of Merge Sort and displayed as a short explanation. The simulation includes four types of events:

| Highlight      | Meaning                                                                                 |
| -------------- | --------------------------------------------------------------------------------------- |
| 🔵 **Divide**  | The applicant list is split into two smaller groups.                                    |
| 🟠 **Compare** | Two applicants' final scores are compared to determine their relative order.            |
| 🟢 **Select**  | The applicant with the higher remaining score is selected and added to the merged list. |
| 🟣 **Merge**   | Smaller sorted groups are combined into a larger sorted group.                          |

During a comparison event, the interface displays both applicants' names and final scores in a comparison table. During a selection event, it identifies the chosen applicant and their score. During a merge event, it displays the newly combined group in sorted order.

The interface also includes several controls:

- **Previous:** Returns to the previous simulation event.
- **Next:** Advances to the next event.
- **Play:** Automatically advances through the simulation.
- **Pause:** Stops automatic playback.
- **Reset:** Returns the simulation to its first event.
- **Step Slider:** Allows users to move directly to a particular event.

A progress indicator shows the current event number relative to the total number of recorded events.

### c. Scholarship Results

The final screen displays the results of the sorting process.

It includes:

- A complete ranking of all applicants, ordered from highest to lowest final score.
- Each applicant's GPA, volunteer hours, essay score, and final score.
- A Top N slider that allows users to choose how many applicants to recommend.
- A dynamically updated shortlist based on the selected number of applicants.

This allows the application to solve the original problem by presenting both the complete ranking and a customizable shortlist of the highest-scoring candidates.

## Testing and Verification

Testing is important to ensure that the scoring formula, input validation, and Merge Sort implementation produce correct results.

The following tests should be run before submission. Record the actual output and include screenshots of the application where possible.

**Note:** The expected results below describe what should happen. Fill in the actual results and status after running each test; do not mark a test as passed until it has been verified.

| Test                       | Input or scenario                                            | Expected result                                                                         | Actual result / status |
| -------------------------- | ------------------------------------------------------------ | --------------------------------------------------------------------------------------- | ---------------------- |
| 1. Original dataset        | Submit the original ten applicants.                          | All applicants receive calculated scores and are ranked from highest to lowest.         | To be completed        |
| 2. Unsorted input          | Enter applicants in a deliberately mixed order.              | Merge Sort produces the correct descending ranking regardless of input order.           | To be completed        |
| 3. Add applicant           | Add an applicant with valid information.                     | The applicant is added with a new unique ID and appears in the applicant pool.          | To be completed        |
| 4. Edit applicant          | Change an existing applicant's GPA or essay score and save.  | The updated information is used when the applicant pool is submitted.                   | To be completed        |
| 5. Invalid GPA             | Enter a GPA greater than 4.0 or below 0.                     | The application rejects the input and displays an error message.                        | To be completed        |
| 6. Invalid volunteer hours | Enter negative or non-whole-number volunteer hours.          | The application rejects the input.                                                      | To be completed        |
| 7. Invalid essay score     | Enter an essay score outside the range of 0–100.             | The application rejects the input.                                                      | To be completed        |
| 8. Duplicate IDs           | Enter two applicants with the same ID.                       | The application rejects the applicant pool.                                             | To be completed        |
| 9. Empty applicant pool    | Remove all applicant rows and submit.                        | The application displays an error rather than attempting to rank an empty pool.         | To be completed        |
| 10. Equal final scores     | Enter two applicants with identical final scores.            | Both applicants receive the same score, and their original relative order is preserved. | To be completed        |
| 11. Volunteer-hour cap     | Enter applicants with 100 and more than 100 volunteer hours. | Both receive the maximum volunteer component of 20 points.                              | To be completed        |
| 12. Simulation controls    | Use Previous, Next, Play, Pause, Reset, and the step slider. | The displayed explanation and progress update to match the selected event.              | To be completed        |
| 13. Top N shortlist        | Change the Top N slider.                                     | The shortlist updates to display the selected number of highest-scoring applicants.     | To be completed        |

### Evidence of testing

Include screenshots of at least a few actual runs. Recommended examples:

1. **Applicant Management:** Show the editable applicant table and the process of adding or changing an applicant.
2. **Merge Sort Simulation:** Show a comparison event with two applicants and their scores.
3. **Merge Sort Simulation:** Show a merge event displaying the combined sorted group.
4. **Scholarship Results:** Show the completed ranking and Top N shortlist.
5. **Input Validation:** Show an example of an invalid entry and the resulting error message.

Add your screenshots to the repository and embed them below. Replace the example filenames with the actual filenames you upload.

```markdown
![Applicant Management](screenshots/management.png)

![Merge Sort Comparison](screenshots/merge_steps_png)

![Merge Sort Output](screenshots/merge_final.png)

![Scolarship Results](screenshots/results_one.png)

![Input Validation](screenshots/input_testing.png)

```

## 8. Installation and Instructions to Run

### Requirements

The application requires Python and Gradio.

Dependencies are listed in `requirements.txt`:

```text
gradio>=5.0,<7.0
```

### Run locally

1. Clone the GitHub repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate into the project folder:

```bash
cd YOUR_PROJECT_FOLDER
```

3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Start the application:

```bash
python app.py
```

5. Open the local Gradio URL displayed in the terminal to interact with Scholarship Shortlist.

### Project structure

```text
Scholarship-Shortlist/
│
├── app.py
├── requirements.txt
├── README.md
│
└── screenshots/
    ├── applicant-management.png
    ├── merge-sort-comparison.png
    ├── merge-sort-merge.png
    ├── scholarship-results.png
    └── input-validation.png
```

The screenshots folder is included for demonstration and documentation purposes. The applicant dataset is generated directly in `app.py`, so an external data file is not required.

## 9. Deployment

**GitHub Repository:** [Insert GitHub repository link]

**Hugging Face Application:** [Insert deployed Hugging Face Space link]

The GitHub repository contains the source code, dependencies, and project documentation. The Hugging Face Space provides access to the deployed interactive application.

## 10. Author and Acknowledgements

**Author:** [Your Name]
**Course:** CISC 121
**Project:** Scholarship Shortlist

### AI Assistance

AI tools were used as part of the development process in accordance with the project's permitted AI assistance level. Assistance included support with Python implementation, debugging, Gradio interface development, algorithm explanations, and project documentation.

The Merge Sort algorithm used by the application is implemented directly in the project's Python code rather than being delegated to a built-in sorting function.

### Technologies

- **Python:** Applicant data management, score calculation, validation, and Merge Sort implementation.
- **Gradio:** Interactive graphical user interface and simulation controls.
- **GitHub:** Source-code management and project repository.
- **Hugging Face Spaces:** Application deployment.

---

*Scholarship Shortlist demonstrates how a sorting algorithm can be applied to a practical decision-making problem while making its underlying computational process understandable through an interactive simulation.*
