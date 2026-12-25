"""plugins/explore/bin/outline.py on the fixtures in tests/fixtures/outline."""
import unittest

from helpers import FIXTURES, ScriptCase

SRC = FIXTURES / "outline"


class OutlineTest(ScriptCase):
    script = "plugins/explore/bin/outline.py"

    def outline(self, *args: str) -> list[str]:
        return self.ok(*args, cwd=SRC).splitlines()

    def test_python_file_lists_symbols_with_line_ranges(self):
        self.assertEqual(self.outline("sample.py"), [
            "sample.py  (5 symbols)",
            "  function greet  (L5-6)  def greet(name):",
            "  class    Basket  (L9-15)  class Basket:",
            "  method   Basket.__init__  (L10-11)  def __init__(self):",
            "  method   Basket.total  (L13-15)  def total(self):",
            "  function fetch_all  (L18-19)  async def fetch_all():",
        ])

    def test_typescript_file_is_parsed_by_patterns(self):
        self.assertEqual(self.outline("sample.ts"), [
            "sample.ts  (6 symbols)",
            "  function addItem  (L2-5)  export function addItem(cart: string[], item: string) {",
            "  function double  (L7)  const double = (n: number) => n * 2;",
            "  class    Cart  (L9-17)  class Cart {",
            "  method   Cart.constructor  (L10-12)  constructor() {",
            "  method   Cart.total  (L14-16)  total() {",
            "  type     Price  (L19-21)  interface Price {",
        ])

    def test_folder_lists_symbol_counts_per_file(self):
        self.assertEqual(self.outline("."), [
            ".  (2 code files)",
            "  sample.py  (5 symbols)",
            "  sample.ts  (6 symbols)",
        ])

    def test_search_ranks_symbols_across_the_folder(self):
        self.assertEqual(self.outline(".", "--search", "total"), [
            "-- matching symbols for 'total' (2 found, showing 2) --",
            "  method   Basket.total  (sample.py:13-15)",
            "  method   Cart.total  (sample.ts:14-16)",
            "-- files --",
            "  sample.py  (1 matching)",
            "  sample.ts  (1 matching)",
        ])

    def test_search_needs_every_word_to_match(self):
        self.assertEqual(self.outline(".", "--search", "cart total"), [
            "-- matching symbols for 'cart total' (1 found, showing 1) --",
            "  method   Cart.total  (sample.ts:14-16)",
            "-- files --",
            "  sample.ts  (1 matching)",
        ])

    def test_unfold_prints_the_source_of_a_python_method(self):
        self.assertEqual(self.outline("sample.py", "--unfold", "total"), [
            "# sample.py:13-15  method Basket.total",
            "    13      @functools.lru_cache",
            "    14      def total(self):",
            "    15          return len(self.items)",
        ])

    def test_unfold_prints_the_source_of_a_typescript_class(self):
        out = self.outline("sample.ts", "--unfold", "Cart")
        self.assertEqual(out[0], "# sample.ts:9-17  class Cart")
        self.assertEqual(out[1], "     9  class Cart {")
        self.assertEqual(out[-1], "    17  }")
        self.assertEqual(len(out), 10)

    def test_unfold_of_an_unknown_symbol_fails_and_names_the_symbols(self):
        proc = self.run_script("sample.py", "--unfold", "nope", cwd=SRC)
        self.assertEqual(proc.returncode, 1)
        self.assertEqual(proc.stderr.strip(), "outline: no symbol 'nope' in sample.py. "
                         "Symbols: greet, Basket, Basket.__init__, Basket.total, fetch_all")

    def test_missing_path_fails(self):
        proc = self.run_script("no-such-file.py", cwd=SRC)
        self.assertEqual(proc.returncode, 1)
        self.assertEqual(proc.stderr.strip(), "outline: no such path: no-such-file.py")


if __name__ == "__main__":
    unittest.main()
