# Code Quest Missions - Kid-Friendly Python Learning
# Each world has 5 missions with fun themes

MISSIONS = {
    # ===== WORLD 1: CANDY KINGDOM (Print & Variables) =====
    "candy_1": {
        "id": "candy_1",
        "world": "Candy Kingdom",
        "world_number": 1,
        "level": 1,
        "title": "Welcome to Candy Kingdom!",
        "story": "🍭 You've arrived at the magical Candy Kingdom! The Candy Queen needs your help. Use Python magic to say hello!",
        "description": "Learn to use print() to display messages on the screen.",
        "instructions": "Print the message: Hello, Candy Kingdom!",
        "starter_code": "# Welcome, young coder!\n# Use print() to say hello\n\n",
        "solution_hint": "Use print() with your message inside quotes",
        "test_cases": [
            {"input": "", "expected_output": "Hello, Candy Kingdom!", "description": "Print the welcome message"}
        ],
        "xp_reward": 50,
        "coins": 10,
        "difficulty": "easy"
    },
    "candy_2": {
        "id": "candy_2",
        "world": "Candy Kingdom",
        "world_number": 1,
        "level": 2,
        "title": "The Candy Counter",
        "story": "🍬 The Candy Queen wants to know how many candies she has! Store the number in a special box called a 'variable'.",
        "description": "Learn to create variables to store information.",
        "instructions": "Create a variable called 'candies' and set it to 25, then print it.",
        "starter_code": "# Create a variable to store candy count\n# candies = ?\n\n",
        "solution_hint": "Variables store values. Use: candies = 25",
        "test_cases": [
            {"input": "", "expected_output": "25", "description": "Print the number of candies"}
        ],
        "xp_reward": 50,
        "coins": 10,
        "difficulty": "easy"
    },
    "candy_3": {
        "id": "candy_3",
        "world": "Candy Kingdom",
        "world_number": 1,
        "level": 3,
        "title": "Sweet Messages",
        "story": "🎂 It's someone's birthday! Create a special birthday message using their name.",
        "description": "Learn to combine text (strings) with variables.",
        "instructions": "Create a variable 'name' with value 'Alex' and print: Happy Birthday, Alex!",
        "starter_code": "# Store a name in a variable\n# Then print a birthday message\n\n",
        "solution_hint": "You can combine text using: print('Happy Birthday, ' + name + '!')",
        "test_cases": [
            {"input": "", "expected_output": "Happy Birthday, Alex!", "description": "Print the birthday message"}
        ],
        "xp_reward": 75,
        "coins": 15,
        "difficulty": "easy"
    },
    "candy_4": {
        "id": "candy_4",
        "world": "Candy Kingdom",
        "world_number": 1,
        "level": 4,
        "title": "Multiple Flavors",
        "story": "🌈 The candy shop has many flavors! Print them all on separate lines.",
        "description": "Use multiple print statements to display different messages.",
        "instructions": "Print three candy flavors on separate lines: Strawberry, Chocolate, Vanilla",
        "starter_code": "# Print each flavor on its own line\n\n",
        "solution_hint": "Use three print() statements, one for each flavor",
        "test_cases": [
            {"input": "", "expected_output": "Strawberry\nChocolate\nVanilla", "description": "Print all three flavors"}
        ],
        "xp_reward": 75,
        "coins": 15,
        "difficulty": "easy"
    },
    "candy_5": {
        "id": "candy_5",
        "world": "Candy Kingdom",
        "world_number": 1,
        "level": 5,
        "title": "Candy Kingdom Champion!",
        "story": "👑 You've mastered the basics! Now create your own candy shop sign.",
        "description": "Combine everything you've learned: variables, print, and text.",
        "instructions": "Create variables for shop_name='Sweet Dreams' and owner='You', then print: Welcome to Sweet Dreams owned by You",
        "starter_code": "# Create your candy shop!\n\n",
        "solution_hint": "Create two variables and combine them in print()",
        "test_cases": [
            {"input": "", "expected_output": "Welcome to Sweet Dreams owned by You", "description": "Print the shop sign"}
        ],
        "xp_reward": 100,
        "coins": 25,
        "difficulty": "medium"
    },

    # ===== WORLD 2: DINO ISLAND (Math & Numbers) =====
    "dino_1": {
        "id": "dino_1",
        "world": "Dino Island",
        "world_number": 2,
        "level": 6,
        "title": "Counting Dinosaurs",
        "story": "🦕 Welcome to Dino Island! A paleontologist needs help counting dinosaur eggs.",
        "description": "Learn to do simple addition with numbers.",
        "instructions": "Calculate and print the total: 5 eggs + 3 eggs",
        "starter_code": "# Count the dinosaur eggs!\n# eggs = 5 + 3\n\n",
        "solution_hint": "Use the + operator to add numbers",
        "test_cases": [
            {"input": "", "expected_output": "8", "description": "Print the total number of eggs"}
        ],
        "xp_reward": 75,
        "coins": 15,
        "difficulty": "easy"
    },
    "dino_2": {
        "id": "dino_2",
        "world": "Dino Island",
        "world_number": 2,
        "level": 7,
        "title": "Dino Dinner Time",
        "story": "🍃 A T-Rex ate some leaves, but more grew back! Figure out how many are left.",
        "description": "Learn subtraction in Python.",
        "instructions": "There were 20 leaves, the T-Rex ate 7. Calculate and print how many remain.",
        "starter_code": "# Calculate remaining leaves\n\n",
        "solution_hint": "Use the - operator: 20 - 7",
        "test_cases": [
            {"input": "", "expected_output": "13", "description": "Print remaining leaves"}
        ],
        "xp_reward": 75,
        "coins": 15,
        "difficulty": "easy"
    },
    "dino_3": {
        "id": "dino_3",
        "world": "Dino Island",
        "world_number": 2,
        "level": 8,
        "title": "Multiplying Footprints",
        "story": "👣 Each dinosaur leaves 4 footprints. How many total footprints do 6 dinosaurs leave?",
        "description": "Learn multiplication in Python.",
        "instructions": "Calculate and print: 4 * 6",
        "starter_code": "# Calculate total footprints\n\n",
        "solution_hint": "Use the * operator for multiplication",
        "test_cases": [
            {"input": "", "expected_output": "24", "description": "Print total footprints"}
        ],
        "xp_reward": 100,
        "coins": 20,
        "difficulty": "easy"
    },
    "dino_4": {
        "id": "dino_4",
        "world": "Dino Island",
        "world_number": 2,
        "level": 9,
        "title": "Sharing Dino Treats",
        "story": "🦴 You have 15 dino treats to share equally among 3 dinosaurs. How many does each get?",
        "description": "Learn division in Python.",
        "instructions": "Calculate and print: 15 divided by 3",
        "starter_code": "# Divide treats equally\n\n",
        "solution_hint": "Use the / operator. For whole numbers, use // instead",
        "test_cases": [
            {"input": "", "expected_output": "5", "description": "Print treats per dinosaur"}
        ],
        "xp_reward": 100,
        "coins": 20,
        "difficulty": "medium"
    },
    "dino_5": {
        "id": "dino_5",
        "world": "Dino Island",
        "world_number": 2,
        "level": 10,
        "title": "Dino Island Master!",
        "story": "🏆 Final challenge! A baby dino is born every day for 7 days, and each brings 3 eggs. Calculate total eggs!",
        "description": "Combine multiple math operations.",
        "instructions": "Calculate and print the result of: 7 * 3",
        "starter_code": "# Calculate total eggs from all baby dinos\n\n",
        "solution_hint": "Multiply days by eggs per day",
        "test_cases": [
            {"input": "", "expected_output": "21", "description": "Print total eggs"}
        ],
        "xp_reward": 150,
        "coins": 30,
        "difficulty": "medium"
    },

    # ===== WORLD 3: SPACE STATION (Lists & Loops) =====
    "space_1": {
        "id": "space_1",
        "world": "Space Station",
        "world_number": 3,
        "level": 11,
        "title": "Mission to the Stars",
        "story": "🚀 Welcome to the Space Station! Astronauts need a list of planets to visit.",
        "description": "Learn to create lists to store multiple items.",
        "instructions": "Create a list called 'planets' with: Mars, Venus, Jupiter. Then print the list.",
        "starter_code": "# Create a list of planets\n# planets = []\n\n",
        "solution_hint": "Lists use square brackets: ['Mars', 'Venus', 'Jupiter']",
        "test_cases": [
            {"input": "", "expected_output": "['Mars', 'Venus', 'Jupiter']", "description": "Print the planet list"}
        ],
        "xp_reward": 100,
        "coins": 20,
        "difficulty": "medium"
    },
    "space_2": {
        "id": "space_2",
        "world": "Space Station",
        "world_number": 3,
        "level": 12,
        "title": "First Planet",
        "story": "🪐 The captain wants to know which planet is first on your list!",
        "description": "Learn to access items in a list by position.",
        "instructions": "Create the list ['Mars', 'Venus', 'Jupiter'] and print the first planet (Mars).",
        "starter_code": "# Access the first item in a list\n# Lists start counting at 0!\n\n",
        "solution_hint": "Use planets[0] to get the first item",
        "test_cases": [
            {"input": "", "expected_output": "Mars", "description": "Print the first planet"}
        ],
        "xp_reward": 100,
        "coins": 20,
        "difficulty": "medium"
    },
    "space_3": {
        "id": "space_3",
        "world": "Space Station",
        "world_number": 3,
        "level": 13,
        "title": "Countdown Sequence",
        "story": "⏰ Time to launch! Count down from 3 to 1 using a for loop.",
        "description": "Learn to repeat actions using for loops.",
        "instructions": "Use a for loop to print numbers from 3 to 1, then print Blastoff!",
        "starter_code": "# Create a countdown!\n# for num in [3, 2, 1]:\n#     print(num)\n\n",
        "solution_hint": "Loop through the list [3, 2, 1] and print each number",
        "test_cases": [
            {"input": "", "expected_output": "3\n2\n1\nBlastoff!", "description": "Print countdown"}
        ],
        "xp_reward": 150,
        "coins": 25,
        "difficulty": "medium"
    },
    "space_4": {
        "id": "space_4",
        "world": "Space Station",
        "world_number": 3,
        "level": 14,
        "title": "Planet Roll Call",
        "story": "📝 The computer needs to announce each planet on the mission list!",
        "description": "Use loops to go through all items in a list.",
        "instructions": "Create list ['Mercury', 'Venus', 'Earth'] and use a for loop to print each planet.",
        "starter_code": "# Print each planet using a loop\n\n",
        "solution_hint": "for planet in planets: print(planet)",
        "test_cases": [
            {"input": "", "expected_output": "Mercury\nVenus\nEarth", "description": "Print all planets"}
        ],
        "xp_reward": 150,
        "coins": 25,
        "difficulty": "hard"
    },
    "space_5": {
        "id": "space_5",
        "world": "Space Station",
        "world_number": 3,
        "level": 15,
        "title": "Space Commander!",
        "story": "⭐ You're now a Space Commander! Count how many planets are in your list.",
        "description": "Use len() function to count items in a list.",
        "instructions": "Create list ['Mars', 'Venus', 'Jupiter', 'Saturn'] and print how many planets (use len()).",
        "starter_code": "# Count the planets!\n\n",
        "solution_hint": "Use len(planets) to count items",
        "test_cases": [
            {"input": "", "expected_output": "4", "description": "Print number of planets"}
        ],
        "xp_reward": 200,
        "coins": 35,
        "difficulty": "hard"
    },

    # ===== WORLD 4: MAGIC CASTLE (Functions & Logic) =====
    "magic_1": {
        "id": "magic_1",
        "world": "Magic Castle",
        "world_number": 4,
        "level": 16,
        "title": "The Gate Guardian",
        "story": "🏰 The Magic Castle has a guardian at the gate! It only opens if you know the secret number.",
        "description": "Learn to use if statements to make decisions.",
        "instructions": "Set secret_number = 7. If secret_number equals 7, print 'Gate Opens!', otherwise print 'Gate Closed'.",
        "starter_code": "# Use if statement to check the secret number\n# secret_number = 7\n# if secret_number == 7:\n#     print('Gate Opens!')\n\n",
        "solution_hint": "Use == to compare. Don't forget the colon and indentation!",
        "test_cases": [
            {"input": "", "expected_output": "Gate Opens!", "description": "Print the correct message"}
        ],
        "xp_reward": 150,
        "coins": 30,
        "difficulty": "medium"
    },
    "magic_2": {
        "id": "magic_2",
        "world": "Magic Castle",
        "world_number": 4,
        "level": 17,
        "title": "The Wizard's Choice",
        "story": "🧙‍♂️ The wizard offers you two paths: left or right. Choose wisely!",
        "description": "Learn to use if-else for two different outcomes.",
        "instructions": "Set path = 'left'. If path is 'left', print 'Treasure!', else print 'Dragon!'.",
        "starter_code": "# Choose your path\n\n",
        "solution_hint": "Use if-else to handle both cases",
        "test_cases": [
            {"input": "", "expected_output": "Treasure!", "description": "Print the correct outcome"}
        ],
        "xp_reward": 150,
        "coins": 30,
        "difficulty": "medium"
    },
    "magic_3": {
        "id": "magic_3",
        "world": "Magic Castle",
        "world_number": 4,
        "level": 18,
        "title": "Greater Than Magic",
        "story": "✨ The magic door only opens if you have more than 10 gold coins!",
        "description": "Learn to use comparison operators.",
        "instructions": "Set coins = 15. If coins > 10, print 'Door Opens!', else print 'Need more coins'.",
        "starter_code": "# Check if you have enough coins\n\n",
        "solution_hint": "Use the > operator to compare numbers",
        "test_cases": [
            {"input": "", "expected_output": "Door Opens!", "description": "Print the correct message"}
        ],
        "xp_reward": 175,
        "coins": 35,
        "difficulty": "hard"
    },
    "magic_4": {
        "id": "magic_4",
        "world": "Magic Castle",
        "world_number": 4,
        "level": 19,
        "title": "The Spell Function",
        "story": "📜 Time to learn real magic! Create a function that casts a spell.",
        "description": "Learn to create functions to reuse code.",
        "instructions": "Create a function called 'cast_spell' that prints 'Abracadabra!'. Then call the function.",
        "starter_code": "# Define and call your function\n# def cast_spell():\n#     print('Abracadabra!')\n\n",
        "solution_hint": "Define with def, don't forget to call it at the end",
        "test_cases": [
            {"input": "", "expected_output": "Abracadabra!", "description": "Print the spell"}
        ],
        "xp_reward": 200,
        "coins": 40,
        "difficulty": "hard"
    },
    "magic_5": {
        "id": "magic_5",
        "world": "Magic Castle",
        "world_number": 4,
        "level": 20,
        "title": "Supreme Wizard!",
        "story": "🏆 Final test! Create a function that takes a name and greets them as a wizard.",
        "description": "Learn to create functions with parameters.",
        "instructions": "Create function 'greet_wizard' that takes parameter 'name' and prints 'Welcome, Wizard [name]!'. Call it with 'Merlin'.",
        "starter_code": "# Create a function with a parameter\n# def greet_wizard(name):\n#     print('Welcome, Wizard ' + name + '!')\n\n",
        "solution_hint": "Functions can take inputs (parameters) to use inside",
        "test_cases": [
            {"input": "", "expected_output": "Welcome, Wizard Merlin!", "description": "Print the greeting"}
        ],
        "xp_reward": 250,
        "coins": 50,
        "difficulty": "hard"
    }
}


def get_all_missions():
    """Return all missions as a list"""
    return list(MISSIONS.values())


def get_mission_by_id(mission_id: str):
    """Get a specific mission by ID"""
    return MISSIONS.get(mission_id)


def get_missions_by_world(world_number: int):
    """Get all missions for a specific world"""
    return [m for m in MISSIONS.values() if m["world_number"] == world_number]
