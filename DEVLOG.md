# Development log

One entry per work session, written by me at the end of the session, in my own words.

```
## Session N - YYYY-MM-DD (duration)
**Goal:**
**What I did:**
**What went wrong / what I learned:**
**Tests passing:** xx / 47
**Next time:**
```

---

## Session 1 - 2026-11-28

**Goal:** install the tools, run the project for the first time.

**What I did:** I installed the github for desktop and created a github account, I installed the c compiler from the powershell and i installed VS code.

**What went wrong / what I learned:** When i was using the command  pip install -r requirements.txt, the .\build.bat and python -m pytest, the first command did not work. I realised i needed to use py -m before writing the pip install -r requirements.txt.

**Tests passing:** 5 / 47

**Next time:** I will be working on the crew.py code to manage the crew.

## Session 2 - 2026-11-28 to 2026 - 12 - 1

## Session 2.1 - 2026-11-28

**Goal:** Create the function Load_crew , so it can create the crew

**What I did:** I created the function so that it can read through crew.csv , skips the header and empty lines, and return a list of dictionaries giving information on each member.

**What went wrong / what I learned:** the starting code i built returned a single dictionary and not a list. A value error was also encountered  becuase i wanted to convert a string to a float. I had to change crew = {} to crew= [] in the marsbase/crew.py line 34. I also learnt the function of  fields = line.strip().split(",") , which cleaned all spaces in the string and splited it into a list and each element ends where there was a "," in the string due to split.

**Tests passing:** 6 / 47, (1 / 10 for Session 2)

**Next time:** I will be working on the crew.py code to find a crew member and his role.

## Session 2.2 - 2026-11-29

**Goal:** Create the function find_member , so it can create the find a particular member of the crew.

**What I did:** I created the function so that it can find if some one is in the crew with his / her name and if yes it will give his role else it returns None.

**What went wrong / what I learned:**  The starting code for the function could not match the names clearly. This was becuase i ommited the .lower() in marsbase/crew.py line 50 and 52. I learnt the use of a new built-in string method .lower() to make all letters in a string small. I also encountered and error becuase i returned a string instead of returning the whole dictionary in marsbase/crew.py line 53. 

**Tests passing:** 7 / 47, (2 / 10 for Session 2)

**Next time:** I will be working on the crew.py code to add a new crew member to the crew at the end of the list.

## Session 2.3 - 2026 - 11 - 30

**Goal:** Create the function add_member , so that it can add an astronaut at the end of the crew.

**What I did:** I created the function so that it can add an astronaut to the end of the crew and display it and if you dont add a name, it will raise an error.

**What went wrong / what I learned:** The starting code i  built for the function did not return the crew becuase i forgot the return statement. Also the code returned the whole crew list instead of the newly appended astronaut which caused an error during the testing. Also the code did not remove the spaces when appending the new member name. I learned that python is really sensitive when it comes to strings and that even a space can cuase an error in the code.

**Tests passing:** 11 / 47, (6 / 10 for Session 2)

**Next time:** I will be working on the crew.py code to remove a member for the crew and raise an error if his name is not there.

## Session 2.4 - 2026 - 12 - 01

**Goal:** Create the function remove_member , so that you can remove an astronaut from the crew.

**What I did:** I created the function so that it can remove an astronuat from the crew using his or her name and raise an error if his name is not there.

**What went wrong / what I learned:** The function could not delete the astronaut becuase it did not take the right range in the remove_member function. Also i noticed i used the return out of the for loop making the loop to repeat with a shorter list that before. Also i returned the whole crew instead of returning the removed astronuat. I learnt that before starting an exercise i should read and try to focus well on what is required. I also learnt to focus well on loops as they easily give errors when you mess up with range(). My mentor also helped me during the debuging process.

**Tests passing:** 12 / 47, (7 / 10 for Session 2)

**Next time:** I will be working on the crew.py code to control the consumption of resources per day.

## Session 2.5 - 2026 - 12 - 01

**Goal:** Create the function crew_daily_needs to manage the crews consumption of resources per day

**What I did:** I created the function so that it can take the sum for each astronaut consumption and give a global consumption of each resource for the whole day.

**What went wrong / what I learned:** The function i wrote is supposes to use a formula that for a given resource, total consumption = sum over ( astronaut consumption * rateof consumption of resource per day per person). As expected the code didn't portray any error. I learnt the efficiency of loops and that dictionaries are very important for a programer.

**Tests passing:** 15 / 47, (10 / 10 for Session 2)

**Next time:** I will be working on a completely different part of the code marsbase\inventory.py.

# Session 3 2026 - 12 - 13 to 

# Session 3.1 - 2026 - 12 - 13
**Goal:** Create a function Load_inventory to create a dictionary with the resources avialable.

**What I did:** I created the function so that it will read through the inventory.cvs file, it will ignore the header and it will convert each row in an entry for a dictionary called, inventory.

**What I learnt:** 

**Tests passing:** 11 / 47, (1 / 7 for Session 3)

**Next time:** I will be working on inventory.py to create a function which will save the dictionary about the crew in a CVS file.

# Session 3.2 - 2026 - 12 - 13
**Goal:** Create a function save_inventory to save the dictionary we created in a CVS file.

**What I did:** I created the function a function which take the dictionary created and converts the entries to lines in a CVS file.

**What I learnt:** I learnt that each time i complete a session idea i clear the raise error added by my mentor or i use the return keyword to return anything required at the end of each function so it would not load an error.

**Tests passing:** 12 / 47, (2 / 7 for Session 3)

**Next time:** I will be working on inventory.py to create a function which will save the dictionary about the crew in a CVS file.