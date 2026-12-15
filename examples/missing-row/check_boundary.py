"""Run the regression test against the sample exporter with python3 check_boundary.py."""

import csv
from io import StringIO
import unittest

from export import export_rows


class ExportTest(unittest.TestCase):
    def test_export_keeps_last_row(self):
        row_ids = range(1, 10_002)
        output = StringIO()
        export_rows(row_ids, output)
        output.seek(0)
        exported_ids = [int(row["id"]) for row in csv.DictReader(output)]
        self.assertEqual(exported_ids[-1], row_ids[-1])


if __name__ == "__main__":
    unittest.main()
