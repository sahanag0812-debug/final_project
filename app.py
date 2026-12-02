
import gradio as gr
"""
Scholarship Shortlist
CISC 121 Final Project

This version contains:
1. A sample dataset of scholarship applicants.
2. A weighted scoring function.
3. A manually implemented, stable Merge Sort.
4. A trace of the algorithm's steps for later visualization.
"""

# --------------------------------------------------
# 1. ORIGINAL APPLICANT DATASET
# --------------------------------------------------

# GPA is measured on a 4.0 scale.
# Essay scores are measured out of 100.
# Volunteer hours are total hours completed.

ORIGINAL_APPLICANTS = [
    {
        "id": 1,
        "name": "Amelia Chen",
        "gpa": 3.92,
        "volunteer_hours": 85,
        "essay_score": 94
    },
    {
        "id": 2,
        "name": "Noah Williams",
        "gpa": 3.75,
        "volunteer_hours": 120,
        "essay_score": 88
    },
    {
        "id": 3,
        "name": "Sofia Patel",
        "gpa": 3.98,
        "volunteer_hours": 65,
        "essay_score": 96
    },
    {
        "id": 4,
        "name": "Liam Thompson",
        "gpa": 3.60,
        "volunteer_hours": 100,
        "essay_score": 82
    },
    {
        "id": 5,
        "name": "Isabella Martin",
        "gpa": 3.85,
        "volunteer_hours": 150,
        "essay_score": 91
    },
    {
        "id": 6,
        "name": "Ethan Brown",
        "gpa": 3.70,
        "volunteer_hours": 45,
        "essay_score": 89
    },
    {
        "id": 7,
        "name": "Maya Singh",
        "gpa": 3.95,
        "volunteer_hours": 110,
        "essay_score": 97
    },
    {
        "id": 8,
        "name": "Lucas Garcia",
        "gpa": 3.55,
        "volunteer_hours": 90,
        "essay_score": 78
    },
    {
        "id": 9,
        "name": "Chloe Anderson",
        "gpa": 3.88,
        "volunteer_hours": 75,
        "essay_score": 93
    },
    {
        "id": 10,
        "name": "Oliver Wilson",
        "gpa": 3.80,
        "volunteer_hours": 130,
        "essay_score": 85
    }
]


# --------------------------------------------------
# 2. APPLICANT SCORE CALCULATION
# --------------------------------------------------

def calculate_score(applicant):
    """
    Calculates an applicant's final score out of 100.

    GPA: 40% of the final score.
    Volunteer hours: 20% of the final score.
    Essay: 40% of the final score.

    Volunteer hours are capped at 100 for scoring.
    """

    gpa = applicant["gpa"]
    hours = applicant["volunteer_hours"]
    essay = applicant["essay_score"]

    # Validate the applicant's information.
    if not isinstance(gpa, (int, float)) or isinstance(gpa, bool):
        raise ValueError("GPA must be a number.")

    if not isinstance(hours, (int, float)) or isinstance(hours, bool):
        raise ValueError("Volunteer hours must be a number.")

    if not isinstance(essay, (int, float)) or isinstance(essay, bool):
        raise ValueError("Essay score must be a number.")

    if gpa < 0 or gpa > 4.0:
        raise ValueError("GPA must be between 0 and 4.0.")

    if hours < 0:
        raise ValueError("Volunteer hours cannot be negative.")

    if essay < 0 or essay > 100:
        raise ValueError("Essay score must be between 0 and 100.")

    # Apply the weighted scoring formula.
    gpa_points = (gpa / 4.0) * 40
    volunteer_points = (min(hours, 100) / 100) * 20
    essay_points = (essay / 100) * 40

    final_score = gpa_points + volunteer_points + essay_points

    return round(final_score, 2)


def add_scores(applicants):
    """
    Creates a new list of applicants with calculated scores.
    The original applicant records are not modified.
    """

    scored_applicants = []

    for applicant in applicants:
        new_applicant = applicant.copy()
        new_applicant["final_score"] = calculate_score(applicant)
        scored_applicants.append(new_applicant)

    return scored_applicants


# --------------------------------------------------
# 3. MERGE SORT ALGORITHM
# --------------------------------------------------

def merge_sort(applicants):
    """
    Sorts applicants from highest to lowest final score.

    This is a stable Merge Sort:
    applicants with equal scores keep their original
    relative order.

    Returns:
        sorted_applicants: the sorted list.
        steps: a record of the algorithm's operations.
    """

    steps = []

    def divide_and_merge(records, depth=0):
        # A list containing zero or one item is already sorted.
        if len(records) <= 1:
            return records.copy()

        # Divide the list into two smaller halves.
        middle = len(records) // 2

        left_half = records[:middle]
        right_half = records[middle:]

        steps.append({
            "type": "divide",
            "depth": depth,
            "left": [item["name"] for item in left_half],
            "right": [item["name"] for item in right_half]
        })

        # Recursively sort each half.
        sorted_left = divide_and_merge(left_half, depth + 1)
        sorted_right = divide_and_merge(right_half, depth + 1)

        # Merge the two sorted halves.
        merged = merge(sorted_left, sorted_right, depth)

        return merged

    def merge(left, right, depth):
        merged = []

        left_index = 0
        right_index = 0

        # Compare the first remaining item in each half.
        while left_index < len(left) and right_index < len(right):

            left_applicant = left[left_index]
            right_applicant = right[right_index]

            left_score = left_applicant["final_score"]
            right_score = right_applicant["final_score"]

            steps.append({
                "type": "compare",
                "depth": depth,
                "left_name": left_applicant["name"],
                "right_name": right_applicant["name"],
                "left_score": left_score,
                "right_score": right_score
            })

            # Select the higher score first.
            # Using >= preserves the original order when scores tie.
            if left_score >= right_score:
                chosen = left_applicant
                left_index += 1
            else:
                chosen = right_applicant
                right_index += 1

            merged.append(chosen)

            steps.append({
                "type": "select",
                "depth": depth,
                "selected": chosen["name"],
                "selected_score": chosen["final_score"]
            })

        # Add any remaining applicants from the left half.
        while left_index < len(left):
            merged.append(left[left_index])
            left_index += 1

        # Add any remaining applicants from the right half.
        while right_index < len(right):
            merged.append(right[right_index])
            right_index += 1

        steps.append({
            "type": "merge",
            "depth": depth,
            "result": [
                item["name"] for item in merged
            ],
            "scores": [
                item["final_score"] for item in merged
            ]
        })

        return merged

    sorted_applicants = divide_and_merge(applicants)

    return sorted_applicants, steps


# --------------------------------------------------
# 4. COMPLETE SCHOLARSHIP RANKING
# --------------------------------------------------

def rank_applicants(applicants):
    """
    Calculates scores and ranks the applicant pool.

    Returns:
        ranked_applicants: applicants in descending order.
        steps: the Merge Sort visualization trace.
    """

    scored_applicants = add_scores(applicants)

    ranked_applicants, steps = merge_sort(scored_applicants)

    return ranked_applicants, steps


# --------------------------------------------------
# 4B. APPLICANT MANAGEMENT
# --------------------------------------------------

def validate_applicant(name, gpa, volunteer_hours, essay_score):
    """
    Checks applicant information and creates a valid record.
    """

    name = str(name).strip()

    if not name:
        raise ValueError("Applicant name cannot be empty.")

    try:
        gpa = float(gpa)
        volunteer_hours = float(volunteer_hours)
        essay_score = float(essay_score)
    except (TypeError, ValueError):
        raise ValueError("All scores and hours must be numbers.")

    if not 0 <= gpa <= 4.0:
        raise ValueError("GPA must be between 0 and 4.0.")

    if volunteer_hours < 0 or not volunteer_hours.is_integer():
        raise ValueError("Volunteer hours must be a non-negative whole number.")

    if not 0 <= essay_score <= 100:
        raise ValueError("Essay score must be between 0 and 100.")

    return {
        "name": name,
        "gpa": gpa,
        "volunteer_hours": int(volunteer_hours),
        "essay_score": essay_score
    }


def applicants_to_rows(applicants):
    """
    Converts applicant records into rows for a Gradio table.
    """

    return [
        [
            applicant["id"],
            applicant["name"],
            applicant["gpa"],
            applicant["volunteer_hours"],
            applicant["essay_score"]
        ]
        for applicant in applicants
    ]


def rows_to_applicants(rows):
    """
    Converts edited Gradio table rows back into applicant records.
    """

    applicants = []

    for row_number, row in enumerate(rows, start=1):

        if row is None or all(
            value is None or str(value).strip() == ""
            for value in row
        ):
            continue

        if len(row) != 5:
            raise ValueError(
                f"Row {row_number} must contain all five columns."
            )

        try:
            applicant_id = int(float(row[0]))
        except (TypeError, ValueError):
            raise ValueError(
                f"Row {row_number}: applicant ID must be a number."
            )

        applicant = validate_applicant(
            row[1],
            row[2],
            row[3],
            row[4]
        )

        applicant["id"] = applicant_id
        applicants.append(applicant)

    if not applicants:
        raise ValueError("The applicant pool cannot be empty.")

    return applicants


def add_applicant_to_pool(applicants, name, gpa, hours, essay):
    """
    Validates and adds a new applicant to the current pool.
    """

    new_applicant = validate_applicant(
        name, gpa, hours, essay
    )

    next_id = 1

    for applicant in applicants:
        if applicant["id"] >= next_id:
            next_id = applicant["id"] + 1

    new_applicant["id"] = next_id

    updated_pool = [applicant.copy() for applicant in applicants]
    updated_pool.append(new_applicant)

    return updated_pool

# --------------------------------------------------
# 5. MERGE SORT VISUALIZATION
# --------------------------------------------------

def render_step(step_number, steps):
    """
    Converts one recorded algorithm event into a
    beginner-friendly explanation for the interface.
    """

    total_steps = len(steps)

    if total_steps == 0:
        return "No sorting steps to display.", "No steps available."

    # Keep the requested step within the valid range.
    step_number = max(0, min(int(step_number), total_steps - 1))

    event = steps[step_number]
    event_type = event["type"]

    heading = f"### Step {step_number + 1} of {total_steps}"

    if event_type == "divide":
        left = ", ".join(event["left"]) or "Empty"
        right = ", ".join(event["right"]) or "Empty"

        explanation = (
            f"{heading}\n\n"
            f"**<span style='color:#3B82F6'>DIVIDE</span> — "
            f"The applicant list is split into two smaller groups.**\n\n"
            f"**Left group:** {left}\n\n"
            f"**Right group:** {right}\n\n"
            "Merge Sort repeatedly divides the list until each group "
            "contains only one applicant."
        )

    elif event_type == "compare":
        left_name = event["left_name"]
        right_name = event["right_name"]
        left_score = event["left_score"]
        right_score = event["right_score"]

        explanation = (
            f"{heading}\n\n"
            f"**<span style='color:#D97706'>COMPARE</span> — "
            f"Two applicants are compared.**\n\n"
            f"| Left applicant | Score |\n"
            f"|---|---:|\n"
            f"| {left_name} | {left_score:.2f} |\n"
            f"| {right_name} | {right_score:.2f} |\n\n"
            "The algorithm compares their scores to determine "
            "which applicant should appear first."
        )

    elif event_type == "select":
        explanation = (
            f"{heading}\n\n"
            f"**<span style='color:#16A34A'>SELECT</span> — "
            f"An applicant is selected for the merged list.**\n\n"
            f"**Selected applicant:** {event['selected']}\n\n"
            f"**Final score:** {event['selected_score']:.2f}\n\n"
            "This applicant is placed next in the sorted group "
            "because they have the higher remaining score."
        )

    elif event_type == "merge":
        names = event["result"]
        scores = event["scores"]

        rows = "\n".join(
            f"| {i + 1} | {name} | {score:.2f} |"
            for i, (name, score) in enumerate(zip(names, scores))
        )

        explanation = (
            f"{heading}\n\n"
            f"**<span style='color:#7C3AED'>MERGE</span> — "
            f"The smaller groups are combined into sorted order.**\n\n"
            "| Position | Applicant | Score |\n"
            "|---:|---|---:|\n"
            f"{rows}\n\n"
            "This merged group is now ordered from highest "
            "to lowest score."
        )

    else:
        explanation = f"{heading}\n\nUnknown algorithm event."

    status = (
        f"**Progress:** {step_number + 1} / {total_steps} events"
    )

    return explanation, status


def move_step(current_step, steps, direction):
    """Moves one event forward or backward."""

    new_step = max(
        0,
        min(int(current_step) + direction, len(steps) - 1)
    )

    explanation, status = render_step(new_step, steps)

    return new_step, explanation, status

def autoplay_step(current_step, steps):
    """Advances the simulation automatically."""

    new_step = min(
        int(current_step) + 1,
        len(steps) - 1
    )

    explanation, status = render_step(new_step, steps)

    # Stop automatically when the final event is reached.
    timer_update = gr.Timer(
        active=(new_step < len(steps) - 1)
    )

    return new_step, explanation, status, timer_update


def reset_visualization(steps):
    """Returns the simulation to its first event."""

    explanation, status = render_step(0, steps)

    return 0, explanation, status, gr.Timer(active=False)



# --------------------------------------------------
# 6. APPLICANT MANAGEMENT + GRADIO INTERFACE
# --------------------------------------------------

# Initial applicant pool and sorting trace.
initial_pool = [person.copy() for person in ORIGINAL_APPLICANTS]
initial_ranking, initial_steps = rank_applicants(initial_pool)

initial_explanation, initial_status = render_step(0, initial_steps)


def add_applicant_interface(pool, name, gpa, hours, essay):
    """Adds an applicant through the interface."""

    try:
        updated_pool = add_applicant_to_pool(
            pool, name, gpa, hours, essay
        )

        return (
            updated_pool,
            applicants_to_rows(updated_pool),
            f"Successfully added {name.strip()}."
        )

    except (ValueError, TypeError, AttributeError) as error:
        return (
            pool,
            applicants_to_rows(pool),
            f"Error: {error}"
        )


def save_applicant_table(rows):
    """Validates and saves changes made in the applicant table."""

    try:
        updated_pool = rows_to_applicants(rows)

        # Check that applicant IDs are unique.
        ids = [person["id"] for person in updated_pool]

        if len(ids) != len(set(ids)):
            raise ValueError("Applicant IDs must be unique.")

        return (
            updated_pool,
            applicants_to_rows(updated_pool),
            "Applicant table updated successfully."
        )

    except (ValueError, TypeError, AttributeError) as error:
        return (
            gr.update(),
            gr.update(),
            f"Error: {error}"
        )


def reset_applicant_pool():
    """Restores the original ten applicants."""

    pool = [person.copy() for person in ORIGINAL_APPLICANTS]

    return (
        pool,
        applicants_to_rows(pool),
        "Applicant pool restored to the original dataset."
    )


def submit_applicant_pool(pool):
    """Sorts the current applicant pool and opens the visualizer."""

    try:
        ranked, steps = rank_applicants(pool)

        explanation, status = render_step(0, steps)

        return (
            steps,
            gr.update(maximum=len(steps) - 1, value=0),
            explanation,
            status,
            gr.update(visible=False),
            gr.update(visible=True)
        )

    except (ValueError, TypeError, KeyError) as error:
        return (
            gr.update(),
            gr.update(),
            f"Error: {error}",
            "Please correct the applicant information.",
            gr.update(visible=True),
            gr.update(visible=False)
        )


# --------------------------------------------------
# 7. BUILD THE APPLICATION
# --------------------------------------------------

with gr.Blocks(title="Scholarship Shortlist") as demo:

    # Shared application data.
    applicant_pool = gr.State(initial_pool)
    steps_state = gr.State(initial_steps)

    gr.Markdown(
        """
        # Scholarship Shortlist
        ### A scholarship applicant ranking and decision-support tool

        Manage applicants, explore the Merge Sort algorithm,
        and identify the highest-scoring candidates.
        """
    )

    # ==================================================
    # SCREEN 1: APPLICANT MANAGEMENT
    # ==================================================

    with gr.Column(visible=True) as management_screen:

        gr.Markdown(
            """
            ## 1. Applicant Management

            Review your applicant pool, edit existing records,
            or add new scholarship applicants.
            """
        )

        applicant_table = gr.Dataframe(
            value=applicants_to_rows(initial_pool),
            headers=[
                "Applicant ID",
                "Name",
                "GPA (4.0)",
                "Volunteer Hours",
                "Essay Score (100)"
            ],
            datatype=["number", "str", "number", "number", "number"],
            interactive=True,
            label="Current Applicant Pool"
        )

        table_status = gr.Markdown(
            "You can edit applicant information directly in the table."
        )

        with gr.Row():
            save_table_button = gr.Button(
                "Save Table Changes",
                variant="secondary"
            )

            reset_pool_button = gr.Button(
                "Reset Original Dataset"
            )

        gr.Markdown("### Add a New Applicant")

        with gr.Row():
            new_name = gr.Textbox(
                label="Applicant Name",
                placeholder="Enter full name"
            )

            new_gpa = gr.Number(
                label="GPA (0–4.0)",
                value=3.8
            )

        with gr.Row():
            new_hours = gr.Number(
                label="Volunteer Hours",
                value=100
            )

            new_essay = gr.Number(
                label="Essay Score (0–100)",
                value=90
            )

        add_button = gr.Button(
            "＋ Add Applicant",
            variant="secondary"
        )

        add_status = gr.Markdown()

        gr.Markdown(
            """
            ---
            **Ready to rank your applicants?**

            Save any table edits before submitting your applicant pool.
            """
        )

        submit_button = gr.Button(
            "Submit Applicant Pool →",
            variant="primary"
        )

    # ==================================================
    # SCREEN 2: MERGE SORT VISUALIZATION
    # ==================================================

    with gr.Column(visible=False) as visualization_screen:

        gr.Markdown(
            """
            ## 2. Merge Sort Visualization

            Follow the algorithm as it divides, compares,
            selects, and merges scholarship applicants.
            """
        )

        timer = gr.Timer(1.5, active=False)

        step_slider = gr.Slider(
            minimum=0,
            maximum=len(initial_steps) - 1,
            value=0,
            step=1,
            label="Explore the algorithm's steps"
        )

        explanation = gr.Markdown(initial_explanation)

        status = gr.Markdown(initial_status)

        with gr.Row():
            previous_button = gr.Button("← Previous")
            play_button = gr.Button("▶ Play", variant="primary")
            pause_button = gr.Button("⏸ Pause")
            reset_button = gr.Button("↺ Reset")
            next_button = gr.Button("Next →")

        gr.Markdown(
            """
            **Understanding the highlights**

            - 🔵 Divide: Split the applicant list into smaller groups.
            - 🟠 Compare: Compare two applicants' final scores.
            - 🟢 Select: Choose the applicant with the higher score.
            - 🟣 Merge: Combine groups into sorted order.
            """
        )

        back_button = gr.Button("← Back to Applicant Management")

    # ==================================================
    # APPLICANT MANAGEMENT BUTTONS
    # ==================================================

    add_button.click(
        fn=add_applicant_interface,
        inputs=[
            applicant_pool,
            new_name,
            new_gpa,
            new_hours,
            new_essay
        ],
        outputs=[
            applicant_pool,
            applicant_table,
            add_status
        ]
    )

    save_table_button.click(
        fn=save_applicant_table,
        inputs=applicant_table,
        outputs=[
            applicant_pool,
            applicant_table,
            table_status
        ]
    )

    reset_pool_button.click(
        fn=reset_applicant_pool,
        outputs=[
            applicant_pool,
            applicant_table,
            table_status
        ]
    )

    submit_button.click(
        fn=submit_applicant_pool,
        inputs=applicant_pool,
        outputs=[
            steps_state,
            step_slider,
            explanation,
            status,
            management_screen,
            visualization_screen
        ]
    )

    # ==================================================
    # VISUALIZATION BUTTONS
    # ==================================================

    previous_button.click(
        fn=lambda current, steps: move_step(current, steps, -1),
        inputs=[step_slider, steps_state],
        outputs=[step_slider, explanation, status]
    )

    next_button.click(
        fn=lambda current, steps: move_step(current, steps, 1),
        inputs=[step_slider, steps_state],
        outputs=[step_slider, explanation, status]
    )

    step_slider.change(
        fn=render_step,
        inputs=[step_slider, steps_state],
        outputs=[explanation, status]
    )

    play_button.click(
        fn=lambda: gr.Timer(active=True),
        outputs=timer
    )

    pause_button.click(
        fn=lambda: gr.Timer(active=False),
        outputs=timer
    )

    reset_button.click(
        fn=reset_visualization,
        inputs=steps_state,
        outputs=[step_slider, explanation, status, timer]
    )

    timer.tick(
        fn=autoplay_step,
        inputs=[step_slider, steps_state],
        outputs=[step_slider, explanation, status, timer]
    )

    # Return to applicant management.
    back_button.click(
        fn=lambda: (
            gr.update(visible=True),
            gr.update(visible=False)
        ),
        outputs=[management_screen, visualization_screen]
    )


# --------------------------------------------------
# 8. LAUNCH APPLICATION
# --------------------------------------------------

if __name__ == "__main__":
    demo.launch()

