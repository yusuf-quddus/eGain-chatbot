#!/usr/bin/env python3
"""
eGain Package Tracking Chatbot CLI
A simple command-line interface for package tracking assistance
"""
import time
import random
from datetime import datetime

class ChatbotCLI:
    def __init__(self):
        self.running = True                     # is the chatbot live?
        self.conversation_state = "greeting"    # for tracking conversation state
        self.tracking_number = None             # store users order tracking number
        self.current_order = None               # store users order information
        self.issue_type = None                  # package issue if identified

        # small database of orders for testing #
        self.orders_database = {
            "1Z999AA1234567890": {
                "status": "In Transit",
                "last_update": "2 days ago",
                "location": "Dallas, TX",
                "estimated_delivery": "Tomorrow by 8:00 PM",
                "carrier": "UPS",
                "email": "john.doe@email.com",
                "delivery_address": "123 Main St, Dallas, TX 75201"
            },
            "TBA123456789012": {
                "status": "Out for Delivery",
                "last_update": "Today at 8:30 AM",
                "location": "Local Facility - Your City",
                "estimated_delivery": "Today by 6:00 PM",
                "carrier": "Amazon",
                "email": "sarah.smith@gmail.com",
                "delivery_address": "456 Oak Ave, Austin, TX 78701"
            },
            "9400110200793456789012": {
                "status": "Delivered",
                "last_update": "Yesterday at 2:15 PM",
                "location": "Front Door",
                "estimated_delivery": "Delivered",
                "carrier": "USPS",
                "email": "mike.johnson@yahoo.com",
                "delivery_address": "789 Pine St, Houston, TX 77001"
            },
            "1234567890": {
                "status": "Processing",
                "last_update": "3 days ago",
                "location": "Fulfillment Center",
                "estimated_delivery": "3-5 business days",
                "carrier": "FedEx",
                "email": "lisa.brown@outlook.com",
                "delivery_address": "321 Elm Dr, San Antonio, TX 78201"
            },
            "ABC123XYZ789": {
                "status": "Delayed",
                "last_update": "1 day ago",
                "location": "Memphis, TN",
                "estimated_delivery": "Delayed - New date pending",
                "carrier": "FedEx",
                "email": "alex.wilson@email.com",
                "delivery_address": "654 Maple Ln, Fort Worth, TX 76101"
            }
        }

    def print_header(self):
        """ Header when bot starts a conversation """
        print('\n')
        print("=" * 60)
        print("eGain Package Tracking Assistant")
        print("=" * 60)
        print("Type 'quit' or 'exit' to end the conversation")
        print("-" * 60)
        print("\n")

    def print_bot_message(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] Bot: {message}")

    def get_user_input(self):
        try:
            return input("\n> ").strip()
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            return "quit"

    def process_message(self, user_message):
        """Process user message based on conversation state"""
        if self.conversation_state == "greeting":
            return self.handle_greeting()
        elif self.conversation_state == "asking_tracking_number":
            return self.handle_tracking_number_response(user_message)
        elif self.conversation_state == "has_tracking_number":
            return self.handle_with_tracking_number(user_message)
        elif self.conversation_state == "no_tracking_number":
            return self.handle_without_tracking_number(user_message)
        elif self.conversation_state == "order_found":
            return self.order_found(user_message)
        elif self.conversation_state == "asking_issue_type":
            return self.handle_issue_type(user_message)
        elif self.conversation_state == "asking_location":
            return self.handle_location_verification(user_message)
        elif self.conversation_state == "asking_email":
            return self.handle_email_lookup(user_message)
        elif self.conversation_state == "raise_ticket":
            return self.raise_ticket(user_message)
        else:
            return "I'm not sure how to help with that. Can you tell me more about your package issue?"

    def handle_greeting(self):
        """Handle initial user message"""
        self.conversation_state = "asking_tracking_number"
        return "Hello! I'm here to help you track your lost package. Do you have your package tracking number?"

    def handle_tracking_number_response(self, user_message):
        """Handle user's when asked if they have a tracking number """
        user_lower = user_message.lower()

        # will accept yes keywords, no keywords, or the tracking number directly
        if any(phrase in user_lower for phrase in ['yes', 'yeah', 'yep', 'i have', 'got it']):
            self.conversation_state = "has_tracking_number"
            return "Great! Please provide your tracking number and I'll look it up for you."
        elif any(phrase in user_lower for phrase in ['no', 'nope', "don't have", "dont have", "lost", "don't", "dont", "forgot"]):
            self.conversation_state = "no_tracking_number"
            return "No worries! Can you provide the email address you placed an order with?"
        elif self.is_tracking_number(user_message):
            self.tracking_number = user_message
            self.conversation_state = "has_tracking_number"
            return self.handle_with_tracking_number(user_message)
        else:
            return "I didn't quite understand. Do you have your tracking number? Please answer with 'yes' or 'no' or provide tracking num."
            

    def handle_with_tracking_number(self, user_message):
        """Handle conversation when user submits a tracking number"""
        if self.is_tracking_number(user_message):
            order = self.find_tracking_number(user_message)
            if order:
                self.current_order = order
                self.tracking_number = user_message
                self.conversation_state = "order_found"
                return f"Thank you! I found tracking number {user_message}.\n\nStatus: {order['status']}\nLast update: {order['last_update']}\nLocation: {order['location']}\nEstimated delivery: {order['estimated_delivery']}\nCarrier: {order['carrier']}\n\nIs there still an issue? Please respond yes or no. "
            else:
                return f"I couldn't find any package with tracking number {user_message}. Please double-check the number or contact the sender for assistance."
        else:
            return "Sorry, that is not the correct format. Please provide a valid tracking number, (usually 10-20 characters with letters and numbers)."

    def handle_without_tracking_number(self, user_message):
        """Handle conversation when user doesn't have tracking number"""
        user_lower = user_message.lower()
        self.conversation_state = "asking_email"
        return self.handle_email_lookup(user_lower)

    def order_found(self, user_message):
        """Handle when order is found and asking if there are issues"""
        user_lower = user_message.lower()

        # user answers if there is an issue iwth the order
        if any(phrase in user_lower for phrase in ['yes', 'yeah', 'yep']):
            self.conversation_state = "asking_issue_type"
            return "I'm sorry to hear there's still an issue. Can you tell me what the problem is?\n\n1. Package is late/delayed\n2. Package is missing/not delivered\n3. Wrong item was delivered\n4. Other issue\n\nPlease describe your issue or choose a number."
        elif any(phrase in user_lower for phrase in ['no', 'nope']):
            self.print_bot_message("Great! Glad I could help. Have a nice day!")
            self.running = False
            return "quit"
        else:
            return "Please enter yes or no - is there still an issue with your order?"

    def handle_issue_type(self, user_message):
        """Handle different types of package issues"""
        user_lower = user_message.lower()

        self.conversation_state = "asking_location"
        if any(phrase in user_lower for phrase in ['late', 'delayed', 'slow', '1']):
            # use keywords or menu option to determine is backage is late.
            self.issue_type = "late"
            return "I'm sorry your package is late. To help verify, can you please tell me what address the package was supposed to be delivered to?"
        elif any(phrase in user_lower for phrase in ['missing', 'not delivered', 'never arrived', 'lost', '2']):
            # use keywords or menu opton to determine if package is lost. 
            self.issue_type = "missing"
            return "I'm sorry your package is missing. To help verify, can you please tell me what address the package was supposed to be delivered to?"
        elif any(phrase in user_lower for phrase in ['wrong', 'incorrect', 'different', 'not what i ordered', '3']):
            # user keywords or menu option to determine is package content is wrong. Suggests raise ticket
            self.conversation_state = "raise_ticket"
            return "I'm sorry you recieved the wrong package. Would you like to discuss your issue with a representative?"
        elif any(phrase in user_lower for phrase in ['other', 'different', 'something else', '4']):
            # user keywords or menu option to determine if other issue. Suggests raise ticket
            self.conversation_state = "raise_ticket"
            return "Would you like to discuss your issue with a representative?"
        else:
            return "I didn't understand the issue. Please choose:\n1. Package is late/delayed\n2. Package is missing\n3. Wrong item delivered\n4. Other issue"

    def handle_location_verification(self, user_message):
        """Handle location verification for missing/wrong item issues"""
        user_address = user_message.strip()
        delivery_address = self.current_order['delivery_address']
        self.conversation_state = "raise_ticket"
        user_lower = user_address.lower()
        delivery_lower = delivery_address.lower()
        status = self.current_order["status"]

        # engage with customer and see if the issue is wrong address issue. 
        # Regardless, issue likely needs to be escalated at this point
        if delivery_lower == user_lower:
            if status == 'Delivered':
                return f"Thank you for confirming the address. I can see this matches our delivery address: {delivery_address} \nOn our end your package status is 'Delivered'. If this is not accurate would you like to connect with a representative?"
            elif status == 'Delayed':
                return f"Thank you for confirming the address. I can see this matches our delivery address: {delivery_address} \nYour status has been delayed due to unforseen circumstances, would you like to speak to a representative?"
            else:
                return f"Thank you for confirming the address. I can see this matches our delivery address: {delivery_address} \nYour package has not yet been delivered but it's status is '{status}'. If you still have an issue would you like to speak to a representative?"
        else:
            return f"I notice the address you provided doesn't match our delivery address on file: \n\nThis might explain the issue. Could you:\n1. Double-check the shipping address on your original order\n2. Verify if the package was sent to a different address\n3. Contact the sender to confirm the correct delivery address\n\nWould you like to raise a ticket?"

    def handle_email_lookup(self, user_message):
        """Handle email lookup for orders without tracking numbers"""
        email = user_message.strip().lower()

        # email validation
        if "@" not in email or "." not in email:
            return "That doesn't look like a valid email address. Please enter your email address (example: john@email.com)"

        # Search for orders with matching email
        found_orders = []
        for tracking_num, order_data in self.orders_database.items():
            if order_data['email'].lower() == email:
                found_orders.append((tracking_num, order_data))
        if found_orders:
            # order is found
            if len(found_orders) == 1:
                tracking_num, order_data = found_orders[0]
                self.tracking_number = tracking_num
                self.current_order = order_data
                self.conversation_state = "order_found"
                return f"Great! I found your order with email {email}.\n\nTracking Number: {tracking_num}\nStatus: {order_data['status']}\nLast update: {order_data['last_update']}\nLocation: {order_data['location']}\nEstimated delivery: {order_data['estimated_delivery']}\nCarrier: {order_data['carrier']}\n\nIs there still an issue? Please respond yes or no."
            else:
                # if multiple orders have the same email, request customer select one order by tracking number
                order_list = ""
                for i, (tracking_num, order_data) in enumerate(found_orders, 1):
                    order_list += f"{i}. {tracking_num} - {order_data['status']} ({order_data['carrier']})\n"

                return f"I found {len(found_orders)} orders with email {email}:\n\n{order_list}\nPlease tell me which tracking number you need help with."
        else:
            # No orders found or invalid input
            self.get_user_input("")
            return f"I couldn't find any orders with email address {email}. Please double-check the email address or try a different one.\nYou can also contact customer service if you continue having trouble."

    def raise_ticket(self, user_message):
        """Handle ticket creation response"""
        user_lower = user_message.lower()
        if any(phrase in user_lower for phrase in ['yes', 'yeah', 'yep']):
            # generate ticket number
            ticket_number = random.randint(100000, 99999999)
            self.print_bot_message(f"Perfect! I've created ticket #{ticket_number} for you. A representative will contact you within 24 hours regarding your package issue.")
            self.print_bot_message("Thank you for using eGain Package Tracking Assistant. Have a great day!")
            self.running = False
            return "quit"
        elif any(phrase in user_lower for phrase in ['no', 'nope']):
            self.print_bot_message("No problem! If you need any further assistance, feel free to contact us again.")
            self.print_bot_message("Thank you for using eGain Package Tracking Assistant. Have a great day!")
            self.running = False
            return "quit"
        else:
            return "Please answer yes or no - would you like me to create a ticket for you?"

    def is_tracking_number(self, text):
        """Simple check if text looks like a tracking number"""
        clean_text = text.replace(" ", "")
        return len(clean_text) >= 8 and len(clean_text) <= 25 and clean_text.isalnum()

    def find_tracking_number(self, text):
        """Searches database for order given tracking number"""
        clean_text = text.replace(" ", "")
        if clean_text in self.orders_database:
            return self.orders_database[clean_text]
        return None

    def run(self):
        """Main chatbot loop"""
        self.print_header()

        self.print_bot_message(self.process_message(""))

        while self.running:
            user_input = self.get_user_input()

            if user_input.lower() in ['quit', 'exit', 'bye']:
                self.print_bot_message("Thank you for using eGain Package Tracking Assistant. Have a great day!")
                self.running = False
                break

            if any(phrase in user_input for phrase in ['ticket', 'representative', 'staff', 'human']):
                self.conversation_state = "raise_ticket"
                user_input = ""
                print("\nBot is typing...")
                time.sleep(1)
                self.print_bot_message("Yes we can have a representative speak with you, would you like to raise a ticket?")
                continue

            if user_input:
                print("\nBot is typing...")
                time.sleep(1)
                bot_response = self.process_message(user_input)
                self.print_bot_message(bot_response)
            else:
                print("Please enter a message or type 'quit' to exit.")


chatbot = ChatbotCLI()
chatbot.run()