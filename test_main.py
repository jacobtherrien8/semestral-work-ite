"""Run all the tests of the project with a single command."""


import unittest

if __name__ == "__main__":
    suite = unittest.defaultTestLoader.discover("tests")
    unittest.TextTestRunner(verbosity=2).run(suite)

    