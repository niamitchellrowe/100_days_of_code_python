# day 6 reeborgs world

# Hurdle 1
# link:https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Hurdle%201&url=worlds%2Ftutorial_en%2Fhurdle1.json
# def turn_right():
#     turn_left()
#     turn_left()
#     turn_left()
#
#
# def jump():
#     move()
#     turn_left()
#     move()
#     turn_right()
#     move()
#     turn_right()
#     move()
#     turn_left()
#
#
# jump()
# jump()
# jump()
# jump()
# jump()
# jump()

# Hurdle 2
# link: https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Hurdle%202&url=worlds%2Ftutorial_en%2Fhurdle2.json
# def turn_right():
#     turn_left()
#     turn_left()
#     turn_left()
#
#
# def jump():
#     move()
#     turn_left()
#     move()
#     turn_right()
#     move()
#     turn_right()
#     move()
#     turn_left()
#
#
# while not at_goal():
#     jump()
# else:
#     done()



# Hurdle 3

# link: https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Hurdle%203&url=worlds%2Ftutorial_en%2Fhurdle3.json
#
# def turn_right():
#     turn_left()
#     turn_left()
#     turn_left()
#
#
# def jump():
#     turn_left()
#     move()
#     turn_right()
#     move()
#     turn_right()
#     move()
#     turn_left()
#
#
# while not at_goal():
#     if front_is_clear():
#         move()
#     elif wall_in_front():
#         jump()
#     else:
#         done()


# # brainstorming hurdle 4
# while not at_goal():
#     if wall_in_front() and not right_is_clear():
#         turn_left()
#         move()
#     elif wall_in_front and not right_is_clear() and front_is_clear():
#         move()
#     elif right_is_clear() and is_facing_north():
#         turn_right()
#         move()
#     elif wall_on_right():
#         move()
#     elif front_is_clear():
#         turn_right()
#         move()
#     else:
#         done()
