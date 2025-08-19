from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

class ActionListProducts(Action):
    def name(self): return "action_list_products"
    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text="We offer Communication, Security, and Cloud products.")
        return []

class ActionListServices(Action):
    def name(self): return "action_list_services"
    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text="We provide AI automation, Business Growth, and Telecom services.")
        return []

class ActionListPackages(Action):
    def name(self): return "action_list_packages"
    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text="We have Starter, Growth, and Pro packages.")
        return []

class ActionContactInfo(Action):
    def name(self): return "action_contact_info"
    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text="Email: info@techbliss.in | Phone: +91-9240255046")
        return []
