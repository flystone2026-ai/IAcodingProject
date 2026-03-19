#!/usr/bin/env python
# -*- coding: utf-8 -*-

import unittest
from iacodingproject.core import hello_world

class TestCore(unittest.TestCase):
    """测试核心功能"""
    
    def test_hello_world(self):
        """测试hello_world函数"""
        self.assertEqual(hello_world(), "Hello, IA Coding Project!")

if __name__ == "__main__":
    unittest.main()