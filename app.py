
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
    """Checks applicant information and creates a valid record."""

    if name is None:
        raise ValueError("Applicant name cannot be empty.")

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
    """Converts edited Gradio table rows into applicant records."""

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
            raw_id = float(row[0])

            if not raw_id.is_integer() or raw_id <= 0:
                raise ValueError

            applicant_id = int(raw_id)

        except (TypeError, ValueError):
            raise ValueError(
                f"Row {row_number}: applicant ID must be a positive whole number."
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

    ids = [person["id"] for person in applicants]

    if len(ids) != len(set(ids)):
        raise ValueError("Applicant IDs must be unique.")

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

    if not steps:
        return 0, "No sorting steps available.", "No steps available.", gr.update(active=False)

    new_step = min(
        int(current_step) + 1,
        len(steps) - 1
    )

    explanation, status = render_step(new_step, steps)

    # Stop automatically when the final event is reached.
    timer_update = gr.update(
        active=(new_step < len(steps) - 1)
    )

    return new_step, explanation, status, timer_update


def reset_visualization(steps):
    """Returns the simulation to its first event."""

    explanation, status = render_step(0, steps)

    return (
        0,
        explanation,
        status,
        gr.update(active=False)
    )


def reset_visualization(steps):
    """Returns the simulation to its first event."""

    explanation, status = render_step(0, steps)

    return 0, explanation, status, gr.Timer(active=False)



# --------------------------------------------------
# 6. APPLICANT MANAGEMENT + RESULTS FUNCTIONS
# --------------------------------------------------
def add_applicant_interface(pool, name, gpa, hours, essay):
    """Adds an applicant through the interface."""

    try:
        updated_pool = add_applicant_to_pool(
            pool, name, gpa, hours, essay
        )

        return (
            updated_pool,
            applicants_to_rows(updated_pool),
            f"Successfully added {name.strip()}.",
            gr.update(value="")
        )

    except (ValueError, TypeError, AttributeError) as error:
        return (
            pool,
            applicants_to_rows(pool),
            f"Error: {error}",
            gr.update()
        )

def submit_applicant_pool(pool, rows):
    """
    Reads the latest editable table, validates it,
    updates the shared applicant pool, and runs Merge Sort.
    """

    try:
        # Always read the current table instead of relying
        # on potentially outdated applicant_pool state.
        updated_pool = rows_to_applicants(rows)

        # Ensure every applicant has a unique ID.
        ids = [person["id"] for person in updated_pool]

        if len(ids) != len(set(ids)):
            raise ValueError("Applicant IDs must be unique.")

        # Run the algorithm using the newly edited records.
        ranked, steps = rank_applicants(updated_pool)

        explanation, status = render_step(0, steps)

        return (
            updated_pool,
            applicants_to_rows(updated_pool),
            steps,
            gr.update(maximum=len(steps) - 1, value=0),
            explanation,
            status,
            gr.update(visible=False),
            gr.update(visible=True),
            gr.update(visible=False),
            ranked,
            ranking_to_rows(ranked),
            gr.update(
                maximum=len(ranked),
                value=min(3, len(ranked))
            ),
            render_shortlist(min(3, len(ranked)), ranked)
        )

    except (ValueError, TypeError, KeyError) as error:
        return (
            gr.update(),
            gr.update(),
            gr.update(),
            gr.update(),
            f"Error: {error}",
            "Please correct the applicant information.",
            gr.update(visible=True),
            gr.update(visible=False),
            gr.update(visible=False),
            gr.update(),
            gr.update(),
            gr.update(),
            ""
        )


# --------------------------------------------------
# 7. RESULTS DASHBOARD FUNCTIONS
# --------------------------------------------------

def ranking_to_rows(ranked_applicants):
    """Converts the final ranking into displayable table rows."""

    rows = []

    for position, applicant in enumerate(ranked_applicants, start=1):
        rows.append([
            position,
            applicant["name"],
            applicant["gpa"],
            applicant["volunteer_hours"],
            applicant["essay_score"],
            applicant["final_score"]
        ])

    return rows


def render_shortlist(top_n, ranked_applicants):
    """Displays the top N applicants from the final ranking."""

    if not ranked_applicants:
        return "No applicants are available."

    top_n = max(1, min(int(top_n), len(ranked_applicants)))

    output = [
        f"### Top {top_n} Recommended Applicant"
        + ("s" if top_n != 1 else ""),
        ""
    ]

    for position, applicant in enumerate(
        ranked_applicants[:top_n], start=1
    ):
        output.append(
            f"**{position}. {applicant['name']}** "
            f"— {applicant['final_score']:.2f}/100"
        )

    output.append(
        "\n*Recommendations are based on the weighted scoring formula.*"
    )

    return "\n".join(output)


def update_shortlist(top_n, ranked_applicants):
    """Updates the recommendations when Top N changes."""

    return render_shortlist(top_n, ranked_applicants)
def save_applicant_table(rows):
    try:
        updated_pool = rows_to_applicants(rows)

        ids = [person["id"] for person in updated_pool]
        if len(ids) != len(set(ids)):
            raise ValueError("Applicant IDs must be unique.")

        return (
            updated_pool,
            applicants_to_rows(updated_pool),
            "Applicant table changes saved successfully."
        )

    except (ValueError, TypeError, KeyError) as error:
        return (
            gr.update(),
            gr.update(),
            f"Error saving applicant table: {error}"
        )


def reset_applicant_pool():
    reset_pool = [person.copy() for person in ORIGINAL_APPLICANTS]

    return (
        reset_pool,
        applicants_to_rows(reset_pool),
        "Applicant list has been reset to the original 10 applicants."
    )
# --------------------------------------------------
# INITIAL APPLICATION DATA
# --------------------------------------------------

initial_pool = [
    person.copy() for person in ORIGINAL_APPLICANTS
]

initial_ranking, initial_steps = rank_applicants(initial_pool)

initial_explanation, initial_status = render_step(
    0, initial_steps
)

# --------------------------------------------------
# CUSTOM VISUAL THEME
# --------------------------------------------------

CUSTOM_CSS = """
/* Soft pink buttons */
#scholarship-app button.primary {
    background: #E8B8C4 !important;
    border: 1px solid #E8B8C4 !important;
    color: #663344 !important;
    border-radius: 9px !important;
}

#scholarship-app button.primary:hover {
    background: #DDA3B3 !important;
    border-color: #DDA3B3 !important;
}

/* Secondary buttons */
#scholarship-app button.secondary {
    background: #F7E5E9 !important;
    border: 1px solid #E8C5CE !important;
    color: #784454 !important;
    border-radius: 9px !important;
}

#scholarship-app button.secondary:hover {
    background: #EFD2DA !important;
}
"""

# --------------------------------------------------
# 8. BUILD THE APPLICATION
# --------------------------------------------------

with gr.Blocks(
    title="Scholarship Shortlist",
    css=CUSTOM_CSS,
    elem_id="scholarship-app"
) as demo:

    # Shared application data.
    applicant_pool = gr.State(initial_pool)
    steps_state = gr.State(initial_steps)
    ranked_state = gr.State(initial_ranking)

    gr.Markdown(
    """
    # Scholarship Shortlist 

    * A scholarship applicant ranking and decision-support tool *

    Manage your applicant pool, explore the Merge Sort algorithm,
    and discover your highest-scoring scholarship candidates.

    ---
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
            type="array",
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

        with gr.Row():
            back_button = gr.Button(
                "← Back to Applicant Management"
            )

            results_button = gr.Button(
                "View Scholarship Results →",
                variant="primary"
            )

    # ==================================================
    # SCREEN 3: RESULTS DASHBOARD
    # ==================================================

    with gr.Column(visible=False) as results_screen:

        gr.Markdown(
            """
            ## 3. Scholarship Results

            Your applicant pool has been successfully ranked
            from highest to lowest final score.
            """
        )

        gr.Markdown("### Recommended Applicants")

        top_n_slider = gr.Slider(
            minimum=1,
            maximum=len(initial_ranking),
            value=min(3, len(initial_ranking)),
            step=1,
            label="Number of applicants to shortlist",
            info="Choose how many of the highest-scoring applicants to recommend."
        )

        shortlist_display = gr.Markdown(
            render_shortlist(3, initial_ranking)
        )

        gr.Markdown("---")

        gr.Markdown("### Complete Applicant Ranking")

        gr.Markdown(
            """
            Every applicant is shown below, ranked by their final score.
            Higher scores indicate stronger overall applications.
            """
        )

        ranking_table = gr.Dataframe(
            value=ranking_to_rows(initial_ranking),
            headers=[
                "Rank",
                "Applicant Name",
                "GPA",
                "Volunteer Hours",
                "Essay Score",
                "Final Score / 100"
            ],
            datatype=[
                "number", "str", "number",
                "number", "number", "number"
             ],
            type="array",
            interactive=False,
            label="Final Scholarship Ranking"
        )   

        gr.Markdown(
            """
            ### How are the results calculated?

            Each applicant receives a score out of 100 using:

            - **GPA:** 40% of the final score.
            - **Volunteer hours:** 20% of the final score.
            - **Essay score:** 40% of the final score.

            Volunteer hours are capped at 100 for scoring.
            The applicants are then ranked using the manually
            implemented Merge Sort algorithm.
            """
        )

        with gr.Row():
            results_to_visualizer_button = gr.Button(
                "← Back to Merge Sort"
            )

            results_to_management_button = gr.Button(
                "← Edit Applicants"
            )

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
        add_status,
        new_name
    ]
)

    save_table_button.click(
        fn=save_applicant_table,
        inputs=[applicant_table],
        outputs=[
            applicant_pool,
            applicant_table,
            table_status
        ]
    )

    reset_pool_button.click(
        fn=reset_applicant_pool,
        inputs=[],
        outputs=[
            applicant_pool,
            applicant_table,
            table_status
        ]
    )   

    submit_button.click(
        fn=submit_applicant_pool,
        inputs=[
            applicant_pool,
            applicant_table
        ],
        outputs=[
            applicant_pool,
            applicant_table,
            steps_state,
            step_slider,
            explanation,
            status,
            management_screen,
            visualization_screen,
            results_screen,
            ranked_state,
            ranking_table,
            top_n_slider,
            shortlist_display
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
        fn=lambda: gr.update(active=True),
        outputs=timer
    )

    pause_button.click(
        fn=lambda: gr.update(active=False),
        outputs=timer
    )

    reset_button.click(
        fn=reset_visualization,
        inputs=steps_state,
        outputs=[
            step_slider,
            explanation,
            status,
            timer
        ]
    )

    timer.tick(
        fn=autoplay_step,
        inputs=[step_slider, steps_state],
        outputs=[
            step_slider,
            explanation,
            status,
            timer
        ]
    )

    # Navigate from visualization to results.
    results_button.click(
        fn=lambda: (
            gr.update(visible=False),
            gr.update(visible=True)
        ),
        outputs=[
            visualization_screen,
            results_screen
        ]
    )

    # Navigate from results back to visualization.
    results_to_visualizer_button.click(
        fn=lambda: (
            gr.update(visible=True),
            gr.update(visible=False)
        ),
        outputs=[
            visualization_screen,
            results_screen
        ]
    )

    # Navigate from visualization back to management.
    back_button.click(
        fn=lambda: (
            gr.update(visible=True),
            gr.update(visible=False)
        ),
        outputs=[
            management_screen,
            visualization_screen
        ]
    )

    # Navigate from results back to management.
    results_to_management_button.click(
        fn=lambda: (
            gr.update(visible=True),
            gr.update(visible=False)
        ),
        outputs=[
            management_screen,
            results_screen
        ]
    )

    # Update the Top N recommendations dynamically.
    top_n_slider.change(
        fn=update_shortlist,
        inputs=[
            top_n_slider,
            ranked_state
        ],
        outputs=shortlist_display
    )


# --------------------------------------------------
# 9. LAUNCH APPLICATION
# --------------------------------------------------

import os

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 10000))
    )