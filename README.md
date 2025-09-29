# eGain Package Tracking Chatbot

A command-line chatbot that helps users track packages and resolve delivery issues.

## How to Run

1. Make sure you have Python 3 installed
2. Navigate to the project directory
3. Run the script:
   ```bash
   python3 chatbot.py
   ```
4. Follow the prompts to track your package
5. Type 'quit' or 'exit' to end the conversation



### Chatbot Flow
![System Diagram](images/diagram.png)

## My Approach

The chatbot operates using a state-driven conversation flow. A `conversation_state` variable tracks where the user is in the interaction, determining which functions are called and how responses are processed.

The bot is designed to handle flexible user input through keyword detection. For example, when asked "Do you have a tracking number?", users can respond in multiple ways:
- Direct answers: "yes", "no", "nope"
- Natural language: "unfortunately I lost my tracking number" (triggers "no" via "lost" keyword)
- Direct input: providing the tracking number immediately

The system also supports both menu-style interactions and natural language responses (in demo 2 for example). Users can either select numbered options (e.g., "1" for delayed package) or describe their issue using keywords (e.g., "my package is late" triggers the same delayed package flow).

Errors are handled through unexpected input validation. When unexpected input is entered, the conversation state remains unchanged, causing the bot to loop and re-ask the prompt, sometimes requesting a more specific type of response from the user.

At any point during the conversation, keywords like `person`, `staff`, `ticket`, `representative`, `staff`, or `human` indicate the customer wishes to speak to a representative. The bot will offer to create a ticket for their issue and connect them with customer service.


## Demo

### Chatbot Screenshots

#### Demo 1
![Demo 1](images/egain1.png)

#### Demo 2
![Demo 2](images/egain2.png)

#### Demo 3
![Demo 3](images/egain3.png)

![Demo 4](images/egain4.png)

#### Demo 4

![Demo 5](images/egain5.png)

#### Demo 5

![Demo 6](images/egain6.png)
