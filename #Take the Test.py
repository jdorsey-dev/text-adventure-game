# Developed by Josh Dorsey
# IT-140, SNHU

# The goal of the game is to go around the house completing tasks to prepare for the test
# If you compelete everyting and take the test, you WIN! If not, you LOSE!
# rooms, connetions, descriptions, and visited descriptions are stored in a dictionary
# functions move the player, validate input, and handles task compeletion
# the game is inside a big while loop, and if the game is over, the player is asked to play again.


#player movement function
# gets movement as input, checks if the connections match the dictionary
# validates movement in a while loop
# updates current room to the valid connection point
def player_movement(current_room, rooms):
    print("Where would you like to go? (North, South, East, West)")
    #validation loop
    while True:
        direction_input = input()
        direction_input = direction_input.title()

        if direction_input in rooms[current_room]["connections"]:
            return rooms[current_room]["connections"][direction_input]
        else:
            print("You can't go that way")

# function for printing the status of completed tasks when entering rooms
def print_task_status(rooms, completed_tasks):

    # calculate remaining tasks
    remaining_tasks = sum(1 for room in rooms.values() if room["task"] not in completed_tasks and room["task"] is not None)

    #Display the remaining and completed task status
    print("******")
    print(f"Tasks remaining: {remaining_tasks}")
    print("----")
    print("Tasks completed: " + str(len(completed_tasks)))
    print("******")


# visit room function
# checks if room is visited or not, add room to visited rooms list, and checks and if there is task
# the description for incompleted tasks, the second_description is for completed tasks
# special case for bedroom since bedroom doesn't have a task
# asks user if they want to do task, if y, update completed tasks. n, exits loop.
# validate loop for input
def visit_room(current_room, rooms, visited_rooms, completed_tasks):
    if current_room not in visited_rooms:
        print(rooms[current_room]["description"])
        visited_rooms.append(current_room)
    else:
        if "task" in rooms[current_room] and rooms[current_room]["task"] in completed_tasks:

            print_task_status(rooms, completed_tasks)
            print(rooms[current_room]["second_description"])
            print("There is nothing more to do here.")
        elif "task" in rooms[current_room] and rooms[current_room]["task"] is None and current_room == "Bedroom": # special bedroom case
            print(rooms[current_room]["second_description"])
            print_task_status(rooms, completed_tasks)   
        else:
            print(rooms[current_room]["description"])

    #task completion block
    # if tasks exist

    if rooms[current_room]["task"] != None:
        if rooms[current_room]["task"] not in completed_tasks:
            #validation loop
            while True:
                print_task_status(rooms, completed_tasks)
                print("Do you want to complete the task? (Y/N) \nTask: " + rooms[current_room]["task"])
                user_input = input().lower()

                if user_input == "y":
                    completed_tasks.append(rooms[current_room]["task"])
                    print("Task Complete!")
                    remaining_tasks = sum(1 for room in rooms.values() if room["task"] not in completed_tasks and room["task"] is not None)
                    print(f"Tasks remaining: {remaining_tasks}")
                    return
                elif user_input == "n":
                    print("You chose not to do the task.")
                    return
                else:
                    print("Invalid input. Enter Y or N.")

# Main function for running/restarting the game
def main():

    # Dictionary with keys containing every room, description, secondary description, connections as another dictionary, and tasks.
    # the connections dictionary in each room has a "Direction: Room" key pair that stores the location of the adjacent rooms
    # the outside and the bedroom do not have tasks
    rooms = {
    "Bedroom": {
       "description": (
            "You wake up in bed. It’s a fresh new day.\n"
            "The sun is shining. It's TEST DAY!\n"
            "You scramble out of bed, quickly making it. You take a big stretch!\n"
            "You look around the room in a daze.\n"
            "Your stomach is growling, you're in your sleep clothes, your face is crusty....\n"
            "You can't go out to take the test like this!\n"
            "Time to get ready!"
        ),
        "second_description": (
            "The sun is shinining through the bedroom.\n" 
            "You see your freshly made bed.\n" 
            "The bedroom looks inviting, but you need to take your test!"
        ),
        "connections": {"East": "Closet", "North": "Living Room"},
        "task": None 
    },

    "Closet": {
        "description": "You look around the closet, full of your clothes.\n"
        "You see the outfit for the day neatly laid out, and a mirror standing up at the far end of the closet.",
        "second_description": "You look in the standing mirror at yourself and are pleased with your outfit.",
        "connections": {"West": "Bedroom"},
        "task": "Get Dressed"  
    },

    "Living Room": {
    "description": ("You look around the living room. \nYou see your phone on the table, "
    "and remember you wanted to call a friend for encouragement."),
    "second_description": "You remember your phone call, and a wave of encouragement washes over you.",
    "connections": {"North": "Patio", "South": "Bedroom", "East": "Kitchen", "West": "Bathroom"},
    "task": "Call Friend for Encouragement"
    },

    "Bathroom": {
        "description": "You see your towels neatly laid out. A shower, and morning routine sounds refreshing and will help invigorate you.",
        "second_description": "The mirror is fogged from your shower. Not much else to do here.",
        "connections": {"East": "Living Room"},
        "task": "Morning Routine"
    },

    "Kitchen": {
        "description": "The kitchen smells of a warm, delicious breakfast. Someone must have wanted you to do well today!",
        "second_description": "The dishes are in the sink and your belly is full. That breakfast sure was tasty!",
        "connections": {"West": "Living Room", "North": "Study Room"},
        "task": "Eat Breakfast"
    },

    "Study Room": {
        "description": "Your books and study materials are laid out. A quick study session will surely help you.",
        "second_description": "The books and materials are neatly put up. You instantly remember the material and feel at ease.",
        "connections": {"South": "Kitchen"},
        "task": "Study"
    },

    "Patio": {
        "description": "The front patio beams as the morning sun shines on your face. A fresh breath of air while the sun hits your face will help calm your nerves.",
        "second_description": "The sun is shining, and the breeze is nice. You see your car outside.",
        "connections": {"South": "Living Room", "East": "Outside"},
        "task": "Fresh Air"
    },

    "Outside": {
        "description": "You stand outside, in front of your car. The test is waiting for you. Take the test? (y/n)",
        "connections": {"West": "Patio"},
        "task": None
    }
}

    while True:
        #initialize room to bedroom, set variables to default values
        current_room = "Bedroom"
        completed_tasks = []
        visited_rooms = []
        game_over = False

        #introduction

        print("Welcome to the game! Your goal is to complete all tasks before heading outside for the test.\n"
            "Explore the house and get prepared!\n"
            "Can you earn the title of Test Conqueror?")
        print()
        print()
        print()
        print(rooms[current_room]["description"])

        visited_rooms.append(current_room) #adds bedroom to visited rooms at start of the game
        # CORE GAMEPLAY LOOP
        while True:    
            #call player movement function
            current_room = player_movement(current_room, rooms)
            
            print("-------------")
            print("You entered: " + current_room)
            print("-------------")
            #dungeon check after player movement
            if current_room == "Outside":

                # DUNGEON LOOP
                # if player has all the items, the player wins
                # if the player is missing any items they fail the test and lose
                # if the player decides to not go outside they are reverted back to the patio
                # after the game is over, the game over flag is checked, and the loop is broken
                print(rooms[current_room]["description"])
                #validation loop
                while True: 
                    user_input = input().lower()

                    if user_input == "y":

                        #check task completion and finishes the game with a win or loss depending on length of completed tasks
                        if len(completed_tasks) == 6:
                            print("You step confidently into your car and drive to the test. Your preparation has paid off!")
                            print("You destroy the test with ease, impressing the examiners with your readiness and skill!")
                            print("You've earned the title of 'Test Conqueror'!")
                            print("******************************************")
                            print("YOU WIN!")
                            print("******************************************")
                            print("Thank you for playing!")
                            game_over = True
                            break
                        else:
                            print("You drive to the test, unprepared. Frantic, you try to remember the material.")
                            print("In a panic, you take the test, but it’s no use. You fail miserably, feeling the weight of your lack of preparation.")
                            print("Maybe next time you’ll be prepared...")
                            print("******************************************")
                            print("GAME OVER!")
                            print("******************************************")
                            print("Thank you for playing!")
                            game_over = True
                            break
                    elif user_input == "n":
                        current_room = "Patio"
                        print("You decide to turn around and enter the patio. Is there anything left to do?")
                        break
                    else:
                        print("Invalid input. Please enter Y or N")

            #game over check
            if game_over == True:
                break

            #call visit_room function after dungeon check if the room isn't a dungeon
            visit_room(current_room, rooms, visited_rooms, completed_tasks)
        
        # end game loop
        # asks if player wants to restart.
        # validates input
        while True:
            print("Would you like to play again? (Y/N)")
            replay_input = input().lower()

            if replay_input == "y":
                current_room = "Bedroom"
                completed_tasks = []
                visited_rooms = []
                game_over = False
                break
            elif replay_input == "n":
                print("Thank you so much for playing!")
                exit()
            else:
                print("Invalid input. Please enter Y or N.")

# Program starts here
if __name__ == "__main__":
    main()