import unittest

from guardrails.sql_guardrails import assess_query, classify_sql, has_partition_filter


class SqlGuardrailsTest(unittest.TestCase):
    def test_classifies_safe_select(self) -> None:
        self.assertEqual(classify_sql("SELECT id FROM demo.table"), "SAFE_READ")

    def test_blocks_mutation(self) -> None:
        assessment = assess_query("DELETE FROM demo.table WHERE id = 1")
        self.assertFalse(assessment.allowed)
        self.assertEqual(assessment.classification, "WRITE_OR_MUTATION")

    def test_detects_partition_filter(self) -> None:
        sql = "SELECT id FROM demo.table WHERE event_date >= '2026-01-01'"
        self.assertTrue(has_partition_filter(sql))

    def test_requires_partition_filter(self) -> None:
        assessment = assess_query("SELECT id FROM demo.table")
        self.assertFalse(assessment.allowed)
        self.assertIn("missing_partition_filter", assessment.reasons)

    def test_allows_bounded_read(self) -> None:
        assessment = assess_query("SELECT id FROM demo.table WHERE event_date >= '2026-01-01'")
        self.assertTrue(assessment.allowed)
        self.assertEqual(assessment.classification, "SAFE_READ")


if __name__ == "__main__":
    unittest.main()

