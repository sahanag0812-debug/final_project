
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
# 6. GRADIO INTERFACE
# --------------------------------------------------

# Generate the initial algorithm trace.
initial_ranking, initial_steps = rank_applicants(
    ORIGINAL_APPLICANTS
)

initial_explanation, initial_status = render_step(
    0, initial_steps
)

with gr.Blocks(title="Scholarship Shortlist") as demo:

    gr.Markdown(
        """
        # Scholarship Shortlist
        ### Understanding Merge Sort

        Follow how scholarship applicants are organized
        from the highest final score to the lowest.

        **How it works:** The algorithm divides the applicant
        pool into smaller groups, compares scores, and merges
        the groups back together in ranked order.
        """
    )

    steps_state = gr.State(initial_steps)

    step_slider = gr.Slider(
        minimum=0,
        maximum=len(initial_steps) - 1,
        value=0,
        step=1,
        label="Explore the algorithm's steps"
    )

    timer = gr.Timer(1.5, active=False)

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
        ---
        **Understanding the highlights**

        - 🔵 Divide: Split the applicant list into smaller groups.
        - 🟠 Compare: Compare two applicants' final scores.
        - 🟢 Select: Choose the applicant with the higher score.
        - 🟣 Merge: Combine groups into sorted order.
        """
    )

    # Move backward through the algorithm.
    previous_button.click(
        fn=lambda current, steps: move_step(current, steps, -1),
        inputs=[step_slider, steps_state],
        outputs=[step_slider, explanation, status]
    )

    # Move forward through the algorithm.
    next_button.click(
        fn=lambda current, steps: move_step(current, steps, 1),
        inputs=[step_slider, steps_state],
        outputs=[step_slider, explanation, status]
    )

    # Allow the user to jump to any step.
    step_slider.change(
        fn=render_step,
        inputs=[step_slider, steps_state],
        outputs=[explanation, status]
    )

    # Start automatic playback.
    play_button.click(
        fn=lambda: gr.Timer(active=True),
        outputs=timer
    )

    # Pause automatic playback.
    pause_button.click(
        fn=lambda: gr.Timer(active=False),
        outputs=timer
    )

    # Reset the visualization to the first event.
    reset_button.click(
        fn=reset_visualization,
        inputs=steps_state,
        outputs=[step_slider, explanation, status, timer]
    )

    # Automatically advance through the algorithm.
    timer.tick(
        fn=autoplay_step,
        inputs=[step_slider, steps_state],
        outputs=[step_slider, explanation, status, timer]
    )


# --------------------------------------------------
# 7. RUN APPLICATION
# --------------------------------------------------

if __name__ == "__main__":
    demo.launch()
