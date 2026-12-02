
import unittest
import app


class ScholarshipSortingTests(unittest.TestCase):

    def test_all_ten_applicants_are_ranked(self):
        ranked, steps = app.rank_applicants(app.ORIGINAL_APPLICANTS)

        self.assertEqual(len(ranked), 10)

    def test_scores_are_in_descending_order(self):
        ranked, steps = app.rank_applicants(app.ORIGINAL_APPLICANTS)

        scores = [person["final_score"] for person in ranked]

        # sorted() is used only to verify our own algorithm.
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_top_three_are_correct(self):
        ranked, steps = app.rank_applicants(app.ORIGINAL_APPLICANTS)

        top_three = [person["name"] for person in ranked[:3]]

        self.assertEqual(
            top_three,
            ["Maya Singh", "Isabella Martin", "Amelia Chen"]
        )

    def test_equal_scores_preserve_original_order(self):
        applicants = [
            {"name": "Applicant A", "final_score": 90},
            {"name": "Applicant B", "final_score": 90},
            {"name": "Applicant C", "final_score": 95}
        ]

        ranked, steps = app.merge_sort(applicants)

        names = [person["name"] for person in ranked]

        self.assertEqual(
            names,
            ["Applicant C", "Applicant A", "Applicant B"]
        )

    def test_empty_list(self):
        ranked, steps = app.merge_sort([])

        self.assertEqual(ranked, [])

    def test_single_applicant(self):
        applicant = [{"name": "Applicant A", "final_score": 85}]

        ranked, steps = app.merge_sort(applicant)

        self.assertEqual(ranked, applicant)

    def test_volunteer_hours_are_capped_at_100(self):
        applicant_100 = {
            "gpa": 4.0,
            "volunteer_hours": 100,
            "essay_score": 100
        }

        applicant_150 = {
            "gpa": 4.0,
            "volunteer_hours": 150,
            "essay_score": 100
        }

        self.assertEqual(
            app.calculate_score(applicant_100),
            app.calculate_score(applicant_150)
        )

    def test_invalid_gpa_is_rejected(self):
        applicant = {
            "gpa": 4.5,
            "volunteer_hours": 50,
            "essay_score": 80
        }

        with self.assertRaises(ValueError):
            app.calculate_score(applicant)


if __name__ == "__main__":
    unittest.main()