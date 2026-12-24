import unittest
import agentfence


class TestLab(unittest.TestCase):
    def test_permissions(self):
        log = []
        for role, action, expected in [('reader','view',True), ('editor','draft',True),
                                       ('reader','draft',False), ('guest','view',False),
                                       ('editor','send',False), ([], None,False)]:
            self.assertEqual(agentfence.decide(dict(role=role, action=action), log), expected)
        self.assertEqual(len(log), 6)
