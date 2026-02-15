from unittest import TestCase

from main import Mission, Test, System_under_test


class TestMission(TestCase):
    def test_opret_mission(self):
        mission = Mission("Explore", "with", "to discover")
        assert (mission.explore == "Explore")
        assert (mission.with_res == "with")
        assert (mission.toDiscover == "to discover")

    def test_hent_mission(self):
        mission = Mission("5433455345345345354543", "46545645645645656", "87889789778879897")
        assert (mission.get_mission().explore == "5433455345345345354543")
        assert (mission.get_mission().with_res == "46545645645645656")
        assert (mission.get_mission().toDiscover == "87889789778879897")


class TestTest(TestCase):
    def test_opret_test(self):
        test = Test("Ide", "Noter", "Ny ide")
        assert (test.idea == "Ide")
        assert (test.notes == "Noter")
        assert (test.new_ideas == "Ny ide")

    def test_hent_test(self):
        test = Test("Ide", "Noter", "Ny ide")
        assert (test.get_test().idea == "Ide")
        assert (test.get_test().notes == "Noter")
        assert (test.get_test().new_ideas == "Ny ide")


class TestSystem_under_test(TestCase):
    def test_set_systemundertest(self):
        system = System_under_test("System 4", "1122.2.333")
        assert (system.name == "System 4")
        assert (system.build == "1122.2.333")

    def test_hent_systemundertest(self):
        system = System_under_test("System 4", "1122.2.333")
        assert (system.get_systemundertest().name == "System 4")
        assert (system.get_systemundertest().build == "1122.2.333")
