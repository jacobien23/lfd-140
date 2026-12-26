import unittest
from src.network_tool import is_valid_ipv4, usable_host_count

class TestNetworkTool(unittest.TestCase):

    def test_valid_ipv4(self):
        self.assertTrue(is_valid_ipv4("192.168.1.10"))

    def test_invalid_ipv4(self):
        self.assertFalse(is_valid_ipv4("300.1.1.1"))

    def test_host_count_24(self):
        self.assertEqual(usable_host_count(24), 254)

    def test_invalid_prefix(self):
        with self.assertRaises(ValueError):
            usable_host_count(33)

if __name__ == "__main__":
    unittest.main()
