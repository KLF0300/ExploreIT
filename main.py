import os
import tkinter as tk


class Mission:
    def __init__(self, explore: str = "", with_res: str = "", toDiscover: str = ""):
        self.explore = explore
        self.with_res = with_res
        self.toDiscover = toDiscover

    def get_mission(self):
        return Mission(self.explore, self.with_res, self.toDiscover)


class Test:
    def __init__(self, idea: str = "", notes: str = "", new_ideas: str = ""):
        self.idea = idea
        self.notes = notes
        self.new_ideas = new_ideas

    def get_test(self):
        return Test(self.idea, self.notes, self.new_ideas)


class System_under_test:
    def __init__(self, name: str = "", build: str = ""):
        self.name = name
        self.build = build

    def get_systemundertest(self):
        return System_under_test(self.name, self.build)


class Testsession:
    system_under_test: System_under_test
    mission: Mission
    tests: list[Test] = []


system_under_test = input("System under test: ")
mission = "Explore: "+input("Explore (target): ") + "\nwith: " + input("with (resources): ")

